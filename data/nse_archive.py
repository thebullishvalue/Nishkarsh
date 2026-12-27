"""
NSE archive source — official end-of-day data straight from the exchange's public
archives (no API key, no third-party aggregator).

* **Constituents** — ``ind_nifty50list.csv`` (symbol + ISIN).
* **Constituent OHLCV** — the daily equity *bhavcopy* (``cmDDMONYYYYbhav.csv.zip``
  until mid-2024, ``BhavCopy_NSE_CM_0_0_0_YYYYMMDD_F_0000.csv.zip`` after). Stocks are
  tracked by **ISIN**, so a symbol rename (e.g. ZOMATO → ETERNAL) keeps one history, and
  across an ISIN change by symbol (a face-value split issues a new ISIN), so a split does not
  cut it. Bhavcopy prices are unadjusted and so is their ``PREVCLOSE``: on Tata Steel's 1:10
  ex-date the file reads 959.40 → 100.35. Splits and bonuses are back-adjusted with the ratio
  NSE itself announces in the day's corporate-action file (``Bc`` in ``PRDDMMYY.zip``), a
  demerger with the exchange's own price discovery (open / previous close). Dividends are not
  adjusted.
* **Index levels** — ``ind_close_all_DDMMYYYY.csv`` (close + P/E, P/B, dividend yield).

Every downloaded day is cached as a small parquet file and never fetched twice; a day
with no file (an exchange holiday, HTTP 404) is remembered too; a network fault is not. Used by the app when Yahoo
Finance is unavailable, and by the measurement scripts. Network access happens only
in :func:`_get`; everything else is pure and unit-testable.
"""

from __future__ import annotations

import io
import json
import logging
import os
import re
import threading
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from core.clock import now_ist
from data.sources import FetchResult

__all__ = ["bhavcopy_urls", "parse_bhavcopy", "parse_actions", "action_terms", "adjusted_ohlcv", "NSEArchiveSources",
           "load_bhavcopies", "load_index_closes", "fetch_constituents_nse"]

_LOG = logging.getLogger("data.nse_archive")
_UA = {"User-Agent": "Mozilla/5.0 (Nishkarsh research; end-of-day archive reader)"}
_HOSTS = ("https://nsearchives.nseindia.com", "https://archives.nseindia.com")
_NEW_FORMAT_FROM = pd.Timestamp("2024-07-08")
CONSTITUENTS_PATH = "/content/indices/ind_nifty50list.csv"
# A stock opening this far from its previous close, over and above the whole market's own gap,
# has the day's corporate-action file read for it. Smaller gaps are ordinary news.
ACTION_GAP = 0.05
# Beyond this, a gap with no readable corporate-action file is still taken as an action: no index
# member opens a third lower on news.
UNVERIFIED_GAP = 0.35
# An ISIN change is linked by symbol only when the two histories meet (days between them).
_ISIN_LINK_DAYS = 15


class ArchiveUnavailable(OSError):
    """The archive did not answer (a network fault or a server error), as opposed to "no file"."""


def default_cache_dir() -> Path:
    from data.cache import default_cache_root
    return default_cache_root() / "nse_archive"


# ── URLs & parsing (pure) ────────────────────────────────────────────────────

def bhavcopy_urls(day: pd.Timestamp) -> list[str]:
    """Candidate archive URLs for one trading day, most likely first."""
    d = pd.Timestamp(day)
    old = f"/content/historical/EQUITIES/{d:%Y}/{d.strftime('%b').upper()}/cm{d:%d}{d.strftime('%b').upper()}{d:%Y}bhav.csv.zip"
    new = f"/content/cm/BhavCopy_NSE_CM_0_0_0_{d:%Y%m%d}_F_0000.csv.zip"
    paths = (new, old) if d >= _NEW_FORMAT_FROM else (old, new)
    return [h + p for p in paths for h in _HOSTS]


def actions_urls(day: pd.Timestamp) -> list[str]:
    return [h + f"/archives/equities/bhavcopy/pr/PR{pd.Timestamp(day):%d%m%y}.zip" for h in _HOSTS]


def index_close_urls(day: pd.Timestamp) -> list[str]:
    return [h + f"/content/indices/ind_close_all_{pd.Timestamp(day):%d%m%Y}.csv" for h in _HOSTS]


_OLD = {"SYMBOL": "symbol", "SERIES": "series", "OPEN": "open", "HIGH": "high", "LOW": "low",
        "CLOSE": "close", "PREVCLOSE": "prev_close", "TOTTRDQTY": "volume", "ISIN": "isin"}
_NEW = {"TckrSymb": "symbol", "SctySrs": "series", "OpnPric": "open", "HghPric": "high",
        "LwPric": "low", "ClsPric": "close", "PrvsClsgPric": "prev_close",
        "TtlTradgVol": "volume", "ISIN": "isin"}


def parse_bhavcopy(raw: bytes, day: pd.Timestamp) -> pd.DataFrame:
    """Equity (EQ/BE/BZ series) rows of one bhavcopy, in a normalized schema:
    date, isin, symbol, open, high, low, close, prev_close, volume."""
    data = raw
    if raw[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            data = z.read(z.namelist()[0])
    df = pd.read_csv(io.BytesIO(data), dtype=str)
    df.columns = [str(c).strip() for c in df.columns]
    m = _NEW if "TckrSymb" in df.columns else _OLD
    missing = [k for k in m if k not in df.columns]
    if missing:
        raise ValueError(f"bhavcopy {pd.Timestamp(day).date()}: unexpected schema (missing {missing})")
    df = df[list(m)].rename(columns=m)
    df["series"] = df["series"].str.strip()
    df = df[df["series"].isin(["EQ", "BE", "BZ"])].copy()
    for c in ("open", "high", "low", "close", "prev_close", "volume"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df["symbol"] = df["symbol"].str.strip()
    df["isin"] = df["isin"].str.strip()
    df.insert(0, "date", pd.Timestamp(day).normalize())
    cols = ["date", "isin", "symbol", "open", "high", "low", "close", "prev_close", "volume"]
    return df[cols].reset_index(drop=True)


_NUMBER = r"(\d+(?:\.\d+)?)"
_SPLIT = re.compile(rf"SPL\w*?\s*FR\w*?\s*R[SE]\.?\s*{_NUMBER}\s*TO\s*R[SE]\.?\s*{_NUMBER}")
_BONUS = re.compile(rf"BON(?:US)?\s*{_NUMBER}\s*:\s*{_NUMBER}")      # not "BONUS DEBT1:1" (debentures)
_DEMERGER = re.compile(r"DEMERG|SPIN\s*OFF|SCHEME OF ARR|\bARRANGEMENT\b")


def action_terms(purpose: str) -> list[tuple[str, float]]:
    """``[(kind, price factor)]`` announced in one corporate-action line: a split from Rs 10 to
    Re 1 → 0.1, a bonus of a:b → b / (a + b), a demerger → NaN (no ratio is announced)."""
    p = str(purpose).upper()
    out = []
    m = _SPLIT.search(p)
    if m and float(m.group(1)) > 0 and float(m.group(2)) > 0:
        out.append(("split", float(m.group(2)) / float(m.group(1))))
    m = _BONUS.search(p)
    if m and float(m.group(2)) > 0:
        out.append(("bonus", float(m.group(2)) / (float(m.group(1)) + float(m.group(2)))))
    if not out and _DEMERGER.search(p):
        out.append(("demerger", float("nan")))
    return out


def _bc_dates(s: pd.Series) -> pd.Series:
    """``28/07/2022`` until 2025, ``2026-01-14`` since."""
    t = s.fillna("").str.strip()
    return pd.to_datetime(t, format="%d/%m/%Y", errors="coerce").fillna(
        pd.to_datetime(t, format="%Y-%m-%d", errors="coerce"))


def parse_actions(raw: bytes) -> pd.DataFrame:
    """The day's ``Bc`` file: every announced split, bonus and demerger as symbol, ex_date, kind,
    factor. The file lists an action once per series (EQ, BE, …); it is one row here."""
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        name = next((n for n in z.namelist() if n.rsplit("/", 1)[-1].lower().startswith("bc")), None)
        if name is None:
            raise ValueError("no corporate-action (Bc) file in the archive")
        t = pd.read_csv(io.BytesIO(z.read(name)), dtype=str, encoding="latin1")
    t.columns = [str(c).strip() for c in t.columns]
    rows = [(str(sym).strip(), ex, kind, f)
            for sym, ex, purpose in zip(t["SYMBOL"], _bc_dates(t["EX_DT"]), t["PURPOSE"].fillna(""))
            for kind, f in action_terms(purpose) if pd.notna(ex)]
    return _action_frame(rows)


def _action_frame(rows) -> pd.DataFrame:
    t = pd.DataFrame(rows, columns=["symbol", "ex_date", "kind", "factor"])
    t["ex_date"] = pd.to_datetime(t["ex_date"])
    return t.astype({"factor": float}).drop_duplicates().reset_index(drop=True)


def linked_rows(long: pd.DataFrame, isin: str) -> pd.DataFrame:
    """All rows of one company, oldest first: its ISIN, then the ISINs it replaced (the same
    symbol trading under another ISIN up to the day this one first appears)."""
    parts, seen, cur = [], set(), isin
    before = None
    while cur and cur not in seen:
        seen.add(cur)
        g = long[long["isin"] == cur]
        if before is not None:
            g = g[g["date"] < before]
        if g.empty:
            break
        parts.append(g)
        before = g["date"].min()
        sym = g.loc[g["date"] == before, "symbol"].iloc[-1]
        prev = long[(long["symbol"] == sym) & (long["date"] < before)
                    & (long["date"] >= before - pd.Timedelta(days=_ISIN_LINK_DAYS)) & ~long["isin"].isin(seen)]
        cur = prev.sort_values("date")["isin"].iloc[-1] if len(prev) else None
    if not parts:
        return long.iloc[:0]
    return pd.concat(parts).sort_values("date").drop_duplicates("date", keep="last")


def market_gaps(long: pd.DataFrame) -> pd.Series:
    """The median stock's open against its previous close, per day (the market's own gap)."""
    r = long["open"] / long["prev_close"].where(long["prev_close"] > 0)
    return r.groupby(long["date"]).median()


def action_candidates(g: pd.DataFrame, gaps: pd.Series) -> pd.DataFrame:
    """Rows whose open stands ``ACTION_GAP`` or more from the previous close beyond the market's
    gap: date, symbol, ratio. Each row carries its own previous close, so a missing day is not one;
    neither is the first row, which on a listing day opens against the issue price."""
    r = g["open"] / g["prev_close"].where(g["prev_close"] > 0)
    rel = r / g["date"].map(gaps).to_numpy()
    hit = (r > 0) & ((rel - 1.0).abs() >= ACTION_GAP) & (g["date"] > g["date"].min())
    return pd.DataFrame({"date": g["date"], "symbol": g["symbol"], "ratio": r})[hit]


def resolve_factors(cand: pd.DataFrame, actions: dict) -> tuple[dict, list]:
    """``{ex-date: factor}`` for one company's candidate rows, and the dates NSE's files do not
    settle. ``actions`` maps a date to its announced actions (None when the files were unread).

    An unannounced gap is news and stays in the price, unless it is one no index member makes on
    news (:data:`UNVERIFIED_GAP`): then open / previous close is the factor, and the date is
    reported. (Shriram Finance's 1:5 split of 2025-01-10 is in none of that week's files.)"""
    out, unsettled = {}, []
    for d, sym, ratio in cand.itertuples(index=False):
        t = actions.get(d)
        f = t.loc[(t["symbol"] == sym) & (t["ex_date"] == d), "factor"] if t is not None else ()
        if len(f):
            # a demerger announces no ratio: the exchange's pre-open price discovery sets it
            out[d] = float(ratio) if f.isna().any() else float(f.prod())
        elif ratio <= 1.0 - UNVERIFIED_GAP:
            out[d] = float(ratio)
            unsettled.append(d)
        elif t is None:
            unsettled.append(d)
    return out, unsettled


def adjusted_ohlcv(long: pd.DataFrame, isin: str, factors: dict | None = None) -> pd.DataFrame:
    """Split / bonus / demerger-adjusted daily OHLCV of one company from long bhavcopy rows.

    ``factors`` is ``{ex-date: price factor}`` (:func:`resolve_factors`). Every price before an
    ex-date is multiplied by its factor, compounded backwards from the latest day; volume is
    scaled inversely. Returns Open/High/Low/Close/Volume on a DatetimeIndex."""
    g = linked_rows(long, isin)
    if g.empty:
        return pd.DataFrame(columns=["Open", "High", "Low", "Close", "Volume"])
    f = g["date"].map(factors or {}).astype(float).fillna(1.0).to_numpy()
    # price at row i is multiplied by the product of factors of all LATER rows
    cum = np.ones(len(g))
    cum[:-1] = np.cumprod(f[::-1])[::-1][1:]
    out = pd.DataFrame({
        "Open": g["open"].to_numpy(float) * cum, "High": g["high"].to_numpy(float) * cum,
        "Low": g["low"].to_numpy(float) * cum, "Close": g["close"].to_numpy(float) * cum,
        "Volume": g["volume"].to_numpy(float) / cum,
    }, index=pd.DatetimeIndex(g["date"].to_numpy(), name="Date"))
    out.attrs["corporate_actions"] = int((f != 1.0).sum())
    return out


# ── network + cache ──────────────────────────────────────────────────────────

def _get(urls: list[str], timeout: float = 20.0) -> bytes | None:
    """First successful body among ``urls``; None when every path answers 404 on some host (no
    file). Anything else raises :class:`ArchiveUnavailable`, so a fault is never remembered as a
    holiday."""
    import requests
    absent, last_err = set(), None
    paths = {u.split("/", 3)[-1] for u in urls}
    for u in urls:
        path = u.split("/", 3)[-1]
        if path in absent:
            continue
        for attempt in range(3):
            try:
                r = requests.get(u, headers=_UA, timeout=timeout)
                if r.status_code == 200 and r.content:
                    return r.content
                if r.status_code == 404:
                    absent.add(path)
                    break
                last_err = f"HTTP {r.status_code}"
            except Exception as e:  # noqa: BLE001 — network faults are retried
                last_err = type(e).__name__
            time.sleep(0.5 * (attempt + 1))
    if absent == paths:
        return None
    raise ArchiveUnavailable(f"NSE archive did not answer ({last_err})")


def _day_cached(kind: str, day: pd.Timestamp, cache_dir: Path, fetch) -> pd.DataFrame | None:
    d = cache_dir / kind
    d.mkdir(parents=True, exist_ok=True)
    f = d / f"{pd.Timestamp(day):%Y%m%d}.parquet"
    # ".nofile" is written only on a 404; the ".none" of earlier versions also marked failed downloads
    miss = d / f"{pd.Timestamp(day):%Y%m%d}.nofile"
    if f.exists():
        return pd.read_parquet(f)
    if miss.exists() and pd.Timestamp(day) < now_ist().normalize() - pd.Timedelta(days=3):
        return None
    raw = fetch(day)
    if raw is None:
        miss.touch()
        return None
    df = raw
    tmp = f.with_suffix(f".{os.getpid()}-{threading.get_ident()}.tmp")   # sessions may overlap
    df.to_parquet(tmp, index=False)
    tmp.replace(f)
    return df


def _weekdays(start, end) -> list[pd.Timestamp]:
    return list(pd.bdate_range(pd.Timestamp(start).normalize(), pd.Timestamp(end).normalize()))


def _missed_sessions(frames: dict) -> list[pd.Timestamp]:
    """Days between two loaded sessions that must have traded: most stocks' previous close is not
    the close last loaded. NSE holds sessions on some weekends (Budget day, Muhurat, drills)."""
    out, days = [], sorted(frames)
    for a, b in zip(days[:-1], days[1:]):
        if (b - a).days < 2:
            continue
        m = frames[a][["isin", "close"]].merge(frames[b][["isin", "prev_close"]], on="isin")
        if len(m) and ((m["prev_close"] - m["close"]).abs() > 0.011).mean() > 0.5:
            out += list(pd.date_range(a + pd.Timedelta(days=1), b - pd.Timedelta(days=1)))
    return out


def load_bhavcopies(start, end, *, cache_dir: Path | None = None, max_workers: int = 6,
                    progress=None) -> pd.DataFrame:
    """Long equity rows for every session in [start, end], special weekend sessions included
    (holidays have no file). Days that could not be read are in ``.attrs["unread_days"]``."""
    cache_dir = Path(cache_dir or default_cache_dir())
    unread: set = set()

    def one(day):
        def fetch(dd):
            raw = _get(bhavcopy_urls(dd))
            return None if raw is None else parse_bhavcopy(raw, dd)
        try:
            df = _day_cached("bhav", day, cache_dir, fetch)
            unread.discard(day)
            return df
        except Exception as e:  # noqa: BLE001 — a corrupt day must not abort the history
            unread.add(day)
            _LOG.warning("NSE bhavcopy %s skipped: %s", pd.Timestamp(day).date(), e)
            return None

    frames: dict = {}

    def load(days):
        with ThreadPoolExecutor(max_workers=max_workers) as ex:
            for i, (day, df) in enumerate(zip(days, ex.map(one, days))):
                if df is not None and len(df):
                    frames[day] = df
                if progress and (i % 50 == 0 or i == len(days) - 1):
                    progress(i + 1, len(days))

    load(_weekdays(start, end))
    extra = _missed_sessions(frames)
    if extra:
        load(extra)
    out = pd.concat([frames[d] for d in sorted(frames)], ignore_index=True) if frames else pd.DataFrame()
    out.attrs["unread_days"] = sorted(str(d.date()) for d in unread)
    return out


def load_actions(days, sessions=(), *, cache_dir: Path | None = None, max_workers: int = 6) -> dict:
    """``{day: announced splits, bonuses and demergers}``, read from the day's file and that of the
    session before it (an action can leave the list on its own ex-date). None: neither could be read."""
    cache_dir = Path(cache_dir or default_cache_dir())
    order = sorted(set(sessions))
    before = dict(zip(order[1:], order[:-1]))
    days = sorted(set(days))
    files = sorted(set(days) | {before[d] for d in days if d in before})

    def one(day):
        def fetch(dd):
            raw = _get(actions_urls(dd))
            return None if raw is None else parse_actions(raw)
        try:
            return _day_cached("actions", day, cache_dir, fetch)
        except Exception as e:  # noqa: BLE001
            _LOG.warning("NSE corporate actions %s unread: %s", pd.Timestamp(day).date(), e)
            return None

    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        read = dict(zip(files, ex.map(one, files)))
    out = {}
    for d in days:
        got = [t for t in (read.get(d), read.get(before.get(d))) if t is not None]
        out[d] = _action_frame([r for t in got for r in t.itertuples(index=False)]) if got else None
    return out


def load_index_closes(start, end, index_name: str = "Nifty 50", *, cache_dir: Path | None = None,
                      max_workers: int = 6) -> pd.DataFrame:
    """Daily close, P/E, P/B and dividend yield of one NSE index (official files).
    ``.attrs["unread_days"]`` lists the days whose file could not be read."""
    cache_dir = Path(cache_dir or default_cache_dir())
    unread: list[str] = []
    days = _weekdays(start, end)

    def one(day):
        def fetch(dd):
            raw = _get(index_close_urls(dd))
            if raw is None:
                return None
            t = pd.read_csv(io.BytesIO(raw), dtype=str)
            t.columns = [c.strip() for c in t.columns]
            return t
        try:
            t = _day_cached("index", day, cache_dir, fetch)
        except Exception as e:  # noqa: BLE001
            _LOG.warning("NSE index closes %s unread: %s", pd.Timestamp(day).date(), e)
            unread.append(str(pd.Timestamp(day).date()))
            return None
        if t is None or "Index Name" not in t.columns:
            return None
        row = t[t["Index Name"].str.strip().str.lower() == index_name.lower()]
        if row.empty:
            return None
        r = row.iloc[0]
        num = lambda k: pd.to_numeric(r.get(k), errors="coerce")  # noqa: E731
        return {"Date": pd.Timestamp(day), "Close": num("Closing Index Value"), "PE": num("P/E"),
                "PB": num("P/B"), "DY": num("Div Yield")}

    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        rows = [r for r in ex.map(one, days) if r]
    out = (pd.DataFrame(rows).set_index("Date").sort_index() if rows
           else pd.DataFrame(columns=["Close", "PE", "PB", "DY"]))
    out.attrs["unread_days"] = sorted(unread)
    return out


def fetch_constituents_nse(cache_dir: Path | None = None) -> tuple[list[tuple[str, str]], str]:
    """[(symbol, ISIN)] of the current Nifty 50 from NSE's archive, cached for a day."""
    cache_dir = Path(cache_dir or default_cache_dir())
    cache_dir.mkdir(parents=True, exist_ok=True)
    f = cache_dir / "nifty50_constituents.json"
    if f.exists() and time.time() - f.stat().st_mtime < 86400:
        d = json.loads(f.read_text())
        return [tuple(x) for x in d["rows"]], d["as_of"]
    try:
        raw = _get([h + CONSTITUENTS_PATH for h in _HOSTS])
    except ArchiveUnavailable as e:
        _LOG.warning("NSE constituents: %s", e)
        raw = None
    if raw is None:
        if f.exists():
            d = json.loads(f.read_text())
            return [tuple(x) for x in d["rows"]], d["as_of"] + " (stale)"
        return [], ""
    t = pd.read_csv(io.BytesIO(raw), dtype=str)
    t.columns = [c.strip() for c in t.columns]
    rows = [(s.strip(), i.strip()) for s, i in zip(t["Symbol"], t["ISIN Code"])]
    as_of = str(now_ist().date())
    f.write_text(json.dumps({"rows": rows, "as_of": as_of}))
    return rows, as_of


# ── DataSources implementation ───────────────────────────────────────────────

class NSEArchiveSources:
    """``DataSources`` backed by NSE's public archives (see module docstring).

    Constituents and their OHLCV come from the exchange; the index label is the
    official NIFTY 50 close. NSE publishes no global macro panel, so ``macro()`` is
    empty — the pipeline then uses the sheet's own rate columns for Nirnay's MMR."""

    def __init__(self, cache_dir: Path | None = None, max_workers: int = 6, progress=None,
                 index_from_archive: bool = False):
        # index_from_archive=False: the label comes from the sheet's own NIFTY column (the
        # pipeline's fallback); the archive needs one request per day of the sheet's span.
        self.index_from_archive = bool(index_from_archive)
        self.cache_dir = Path(cache_dir or default_cache_dir())
        self.max_workers = int(max_workers)
        self.progress = progress
        self._isin: dict[str, str] = {}

    def constituents(self) -> FetchResult:
        rows, as_of = fetch_constituents_nse(self.cache_dir)
        if not rows:
            return FetchResult([], "empty", note="NSE archive constituent list unavailable")
        self._isin = {f"{s}.NS": i for s, i in rows}
        return FetchResult([f"{s}.NS" for s, _ in rows], "stale" if "stale" in as_of else "live",
                           as_of=as_of.replace(" (stale)", ""), note="NSE archives (ind_nifty50list.csv)")

    def macro(self, start, end, force: bool = False) -> FetchResult:
        return FetchResult(pd.DataFrame(), "empty", note="NSE archives publish no global macro panel")

    def ohlcv(self, symbols, start, end, force: bool = False) -> FetchResult:
        if not self._isin:
            self.constituents()
        long = load_bhavcopies(start, end, cache_dir=self.cache_dir, max_workers=self.max_workers,
                               progress=self.progress)
        if long.empty:
            return FetchResult({}, "empty", note="no NSE bhavcopy available for the window")
        out, missing, n_actions = {}, [], 0
        isins: dict[str, str] = {}
        for sym in symbols:
            isin = self._isin.get(sym)
            if isin is None:
                hit = long.loc[long["symbol"] == sym.replace(".NS", ""), "isin"]
                isin = hit.iloc[-1] if len(hit) else None
            if isin:
                isins[sym] = isin
            else:
                missing.append(sym)
        gaps = market_gaps(long)
        cand = {sym: action_candidates(linked_rows(long, i), gaps) for sym, i in isins.items()}
        announced = load_actions({d for c in cand.values() for d in c["date"]}, long["date"].unique(), cache_dir=self.cache_dir,
                                 max_workers=self.max_workers)
        unverified = []
        for sym, isin in isins.items():
            factors, unread = resolve_factors(cand[sym], announced)
            unverified += [f"{sym.replace('.NS', '')} {d:%d %b %Y}" for d in unread]
            df = adjusted_ohlcv(long, isin, factors)
            if len(df):
                out[sym] = df
                n_actions += int(df.attrs.get("corporate_actions", 0))
            else:
                missing.append(sym)
        last = str(pd.Timestamp(long["date"].max()).date())
        note = f"NSE bhavcopy · {len(out)} linked histories · {n_actions} split, bonus or demerger adjustments"
        unread_days = long.attrs.get("unread_days") or []
        if unread_days:
            note += f"; {len(unread_days)} day{'' if len(unread_days) == 1 else 's'} could not be read"
        if unverified:
            note += f"; {len(unverified)} large gap{'' if len(unverified) == 1 else 's'} not settled by NSE's corporate-action files ({', '.join(unverified[:4])})"
        return FetchResult(out, "stale" if unread_days else "live", as_of=last, missing=missing,
                           note=note)

    def index_levels(self, symbol, start, end, force: bool = False) -> FetchResult:
        if not self.index_from_archive:
            return FetchResult(pd.Series(dtype="float64"), "empty",
                               note="index label from the sheet's NIFTY column (archive fetch disabled)")
        idx = load_index_closes(start, end, "Nifty 50", cache_dir=self.cache_dir, max_workers=self.max_workers)
        s = idx["Close"].dropna() if len(idx) else pd.Series(dtype="float64")
        if s.empty:
            return FetchResult(s, "empty", note="NSE index closes unavailable")
        return FetchResult(s, "live", as_of=str(s.index[-1].date()), note="NSE archives (ind_close_all) · NIFTY 50 close")


class AutoSources:
    """Yahoo Finance first, NSE's official archives when Yahoo is unavailable.

    Constituents and constituent OHLCV fall back to NSE (bhavcopies) when the primary
    returns nothing or misses more than half the symbols; the macro panel and the
    index label stay with the primary (the pipeline itself falls back to the sheet's
    own NIFTY column for the label). Every fallback is recorded in the provenance note."""

    def __init__(self, primary=None, fallback=None):
        if primary is None:
            from data.sources import LiveSources
            primary = LiveSources()
        self.primary = primary
        self.fallback = fallback or NSEArchiveSources()

    def constituents(self, force: bool = False) -> FetchResult:
        r = self.primary.constituents(force=force)
        if r.provenance in ("empty", "fallback") or not r.value:
            try:
                f = self.fallback.constituents()
                if f.value:
                    return FetchResult(f.value, f.provenance, f.as_of, f.missing,
                                       f"{f.note} — primary source {r.provenance}")
            except Exception as e:  # noqa: BLE001
                _LOG.warning("NSE constituent fallback failed: %s", e)
        return r

    def macro(self, start, end, force: bool = False) -> FetchResult:
        return self.primary.macro(start, end, force=force)

    def ohlcv(self, symbols, start, end, force: bool = False) -> FetchResult:
        r = self.primary.ohlcv(symbols, start, end, force=force)
        got = len(r.value or {})
        if got < 0.5 * max(len(symbols), 1):
            try:
                f = self.fallback.ohlcv(symbols, start, end)
                if len(f.value or {}) > got:
                    return FetchResult(f.value, f.provenance, f.as_of, f.missing,
                                       f"{f.note} — Yahoo returned {got}/{len(symbols)} symbols")
            except Exception as e:  # noqa: BLE001
                _LOG.warning("NSE OHLCV fallback failed: %s", e)
        return r

    def index_levels(self, symbol, start, end, force: bool = False) -> FetchResult:
        return self.primary.index_levels(symbol, start, end, force=force)

    def sheet(self, url: str, force: bool = False) -> FetchResult:
        return self.primary.sheet(url, force=force)
