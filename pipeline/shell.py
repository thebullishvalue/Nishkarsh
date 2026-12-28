"""The page shell's data — built ONCE per run, outside the UI (the UI formats only).

    tape       the Nifty 50 constituents' last close and session change (the bottom-up
               world, as Tattva's tape is its macro world); the sheet's macro series when
               there is no constituent data; else empty.
    freshness  ONE reading of how current the run's newest session is, in NSE trading days
               (Mon–Fri) between it and today — shared by the command-bar chip and the
               notices so the two can never disagree.
    notices    every disclosure the page shell shows under the command bar, as
               ``{kind: info|warning, title, body}`` rows: synthetic data, levels mode,
               single-system, freshness, and the run's own data notes (date anomalies, the
               late-predictor note, missing / stale / fallback sources). Links are hidden —
               a sheet URL is a secret and must never reach the page.

Pure functions of the run's frames; nothing here estimates anything.
"""

from __future__ import annotations

import re
from datetime import date

import pandas as pd

import core.config as C
from data.holidays import last_closed_day, sessions_between

__all__ = ["build_tape", "build_quote", "build_freshness", "build_notices", "refresh_freshness", "redact", "SOURCE_NAMES"]

SOURCE_NAMES = {"sheet": "Your sheet", "constituents": "Constituents", "ohlcv": "Stock prices",
                "index": "Index", "macro": "Market macro"}
_URL = re.compile(r"(https?://|docs\.google\.com/|/?spreadsheets/)\S+", re.I)


def redact(text) -> str:
    """Hide any link in a note (a sheet URL is a secret and must never reach the page)."""
    return _URL.sub("[link hidden]", str(text))


def _sym(s: str) -> str:
    s = str(s)
    for suf in (".NS", ".BO"):
        if s.upper().endswith(suf):
            return s[: -len(suf)]
    return s.lstrip("^")


def _last_two(series: pd.Series) -> tuple[float, float] | None:
    s = pd.to_numeric(series, errors="coerce").dropna()
    s = s[s > 0]
    if len(s) < 2:
        return None
    return float(s.iloc[-1]), float(s.iloc[-2])


def build_tape(ohlcv: dict | None, macro_panel: pd.DataFrame | None = None,
               macro_columns=None, limit: int = 60) -> list[dict]:
    """``[{sym, last, chg_pct}]`` — change in PERCENT POINTS (-0.42 == -0.42%)."""
    out: list[dict] = []
    for sym, df in (ohlcv or {}).items():
        if df is None or not len(df) or "Close" not in getattr(df, "columns", ()):
            continue
        lt = _last_two(df["Close"])
        if lt is None:
            continue
        last, prev = lt
        out.append({"sym": _sym(sym), "last": last, "chg_pct": (last / prev - 1.0) * 100.0})
    if out:
        return out[:limit]
    if macro_panel is not None and len(macro_panel):
        cols = list(macro_columns or macro_panel.columns)
        for c in cols:
            if c not in macro_panel.columns:
                continue
            lt = _last_two(macro_panel[c])
            if lt is None:
                continue
            last, prev = lt
            out.append({"sym": str(c).upper()[:12], "last": last, "chg_pct": (last / prev - 1.0) * 100.0})
    return out[:limit]


def build_quote(levels: pd.Series | None, name: str = "NIFTY 50") -> dict:
    """The command bar's instrument quote: the index's last level and its session change in
    PERCENT POINTS, from the run's resolved return-label levels. Empty values when absent."""
    out = {"name": name, "last": None, "chg_pct": None, "as_of": None}
    if levels is None or not len(levels):
        return out
    s = pd.to_numeric(pd.Series(levels), errors="coerce").dropna()
    s = s[~s.index.duplicated(keep="last")].sort_index()
    s = s[s > 0]
    if not len(s):
        return out
    out["last"] = float(s.iloc[-1])
    out["as_of"] = str(pd.Timestamp(s.index[-1]).date())
    if len(s) >= 2:
        out["chg_pct"] = (float(s.iloc[-1]) / float(s.iloc[-2]) - 1.0) * 100.0
    return out


def _today(today) -> date:
    """An explicit ``today`` counts whole; by the clock, a day counts once its session is over."""
    return last_closed_day() if today is None else pd.Timestamp(today).date()


def build_freshness(as_of, today=None, stale_days: int | None = None) -> dict:
    """NSE sessions after ``as_of`` that are over (weekends and holidays are none): 0 → CURRENT
    ("current", not "live" — this is end-of-day data), 1..stale−1 → "nD BEHIND",
    ≥ stale → STALE. Friday data read on a Sunday is current."""
    stale = int(C.STALENESS_DAYS if stale_days is None else stale_days)
    t = _today(today)
    try:
        a = pd.Timestamp(as_of).date() if as_of is not None and not pd.isna(pd.Timestamp(as_of)) else None
    except (TypeError, ValueError):
        a = None
    if a is None:
        return {"as_of": None, "today": str(t), "behind": None, "label": "", "tone": "neutral"}
    behind = sessions_between(a, t)
    if behind >= stale:
        label, tone = "STALE", "danger"
    elif behind >= 1:
        label, tone = f"{behind}D BEHIND", "warning"
    else:
        label, tone = "CURRENT", "success"
    return {"as_of": str(a), "today": str(t), "behind": behind, "label": label, "tone": tone}


_FRESH_TITLES = ("Latest data unavailable", "Data freshness")


def freshness_notice(freshness: dict | None) -> dict | None:
    """The one row that says how far behind the newest session is (None when current)."""
    f = freshness or {}
    if not (f.get("behind") and f.get("as_of")):
        return None
    ds = pd.Timestamp(f["as_of"]).strftime("%d %b %Y")
    b = int(f["behind"])
    if f.get("label") == "STALE":
        return {"kind": "warning", "title": _FRESH_TITLES[0],
                "body": f"The newest data is of {ds}, {b} sessions behind. Every reading reflects {ds}, "
                        "not today. Use Refresh data in the rail once the source has newer data."}
    return {"kind": "info", "title": _FRESH_TITLES[1],
            "body": f"Readings are as of {ds} ({b} session{'s' if b > 1 else ''} behind; "
                    "the newest one may not be published yet)."}


def refresh_freshness(freshness: dict, notices: list, today=None) -> tuple[dict, list]:
    """Freshness is a fact about NOW, a run's report is not: a tab left open overnight kept
    yesterday's CURRENT. Re-read against today; the freshness notice follows."""
    f = freshness if isinstance(freshness, dict) else {}
    if not f.get("as_of") or f.get("today") == str(_today(today)):
        return f, list(notices or [])
    new = build_freshness(f["as_of"], today)
    row = freshness_notice(new)
    rest = [n for n in notices or [] if n.get("title") not in _FRESH_TITLES]
    return new, ([row] if row else []) + rest


#: What a source that did not answer fresh was served from: (title word, sentence).
_SOURCE_STATE = {"stale": ("an older copy", "The source did not answer, so the last copy that was saved is used."),
                 "fallback": ("the reserve source", "The first source did not answer, so the reserve one is used."),
                 "empty": ("no data", "No source answered.")}


def _plain(w: str) -> str:
    """One run warning as the page says it: the log keeps the program's own words."""
    m = re.match(r"^(\w+): provenance (\w+)(?: \(as of ([^)]+)\))?", w)
    if m and m.group(1) in SOURCE_NAMES and m.group(2).lower() in _SOURCE_STATE:
        out = _SOURCE_STATE[m.group(2).lower()][1]
        if m.group(3):
            day = pd.to_datetime(m.group(3), errors="coerce")
            out += f" It runs to {day:%d %b %Y}." if not pd.isna(day) else ""
        return out + " The System page has the details, under Data Sources."
    m = re.match(r"^(\w+): (\d+) missing \((.*)\)", w)
    if m and m.group(1) in SOURCE_NAMES:
        one = m.group(2) == "1"
        return f"{m.group(2)} series {'was' if one else 'were'} not received: {m.group(3)}."
    m = re.match(r"^(.+?) failed: ", w)
    if m:
        return f"{m.group(1)} could not be worked out on this run. The error is in the app's log; the rest of the read stands."
    return w


def _note_title(w: str) -> tuple[str, str]:
    """(kind, title) for one run warning."""
    m = re.match(r"^(\w+): (provenance (\w+)|(\d+) missing)", w)
    if m and m.group(1) in SOURCE_NAMES:
        name = SOURCE_NAMES[m.group(1)]
        if m.group(3):
            word = m.group(3).lower()
            return ("warning" if word in _SOURCE_STATE else "info"), f"{name}: {_SOURCE_STATE.get(word, (word,))[0]}"
        return "warning", f"{name} incomplete"
    lw = w.lower()
    if lw.startswith("date column"):
        return "info", "Sheet dates"
    if lw.startswith("predictor ") and "shortens" in lw:
        return "info", "Shorter history"
    if lw.startswith("predictors"):
        return "info", "Series left out"
    if lw.startswith("stale sheet"):
        return "warning", "Sheet is stale"
    if lw.startswith("future rows") or lw.startswith("unfinished rows"):
        return "info", "Sheet rows skipped"
    if lw.startswith("unreadable cells"):
        return "warning", "Unreadable cells"
    if lw.startswith("nirnay"):
        return "warning", "Nirnay coverage"
    if lw.startswith("label timestamp"):
        return "warning", "Index dates do not line up"
    if "unavailable" in lw:
        return "info", "Index from your sheet"
    if "failed" in lw:
        return "warning", "Part of the run is missing"
    return "info", "Data note"


def build_notices(*, warnings, synthetic: bool, forward_mode: bool, nko: dict | None,
                  freshness: dict) -> list[dict]:
    """The notice rail's rows, in severity-then-reading order."""
    out: list[dict] = []
    if synthetic:
        out.append({"kind": "warning", "title": "Synthetic demo data",
                    "body": "Not the market: a simulated one. No reading here is about the real Nifty."})
    if not forward_mode:
        out.append({"kind": "info", "title": "Valuation context",
                    "body": "Aarambh reads the level of the valuation, which was tested as a forecaster and failed; "
                            "the read is not a forecast."})
    k = nko if isinstance(nko, dict) else {}
    if k.get("value") is not None and k.get("two_system") is not True:
        d = k.get("as_of")
        ds = pd.Timestamp(d).strftime("%d %b %Y") if d else "this date"
        out.append({"kind": "warning", "title": "Top-down only",
                    "body": f"Nirnay has no stock data for {ds}. The read is Aarambh's alone, "
                            "and such dates are left out of its measurement."})
    fresh = freshness_notice(freshness)
    if fresh:
        out.append(fresh)
    for w in warnings or []:
        w = str(w).strip()
        # The synthetic banner has its own row above; "Stale sheet" is the sheet's own reading
        # of the same fact the ONE freshness reading states in trading days.
        if not w or w.upper().startswith("SYNTHETIC") or w.lower().startswith("stale sheet"):
            continue
        kind, title = _note_title(w)
        out.append({"kind": kind, "title": title, "body": redact(_plain(w))})
    return out
