"""The 2.5.44 audit: each test reproduces a defect found on real files or by injection."""
from __future__ import annotations

import io
import logging
import zipfile

import numpy as np
import pandas as pd
import pytest
import requests

import data.fetcher as F
import data.nse_archive as N
from data.numbers import to_number, unreadable
from data.synthetic import synthetic_sheet
from pipeline.config import PipelineConfig
from pipeline.inputs import InputError, prepare_sheet
from pipeline.run import _call, compute_precedent
from pipeline.shell import build_freshness, build_notices, redact, refresh_freshness

SHEET_ID = "SECRETsheetID0123456789abcdefghij"


class _Resp:
    def __init__(self, status, content=b""):
        self.status_code, self.content, self.headers = status, content, {}


# ── NSE archive ──────────────────────────────────────────────────────────────
def _rows(rows):
    df = pd.DataFrame(rows, columns=["date", "isin", "symbol", "open", "close", "prev_close"])
    df["date"] = pd.to_datetime(df["date"])
    return df.assign(high=df["close"], low=df["close"], volume=100.0)


#: Tata Steel's 1:10 split as NSE printed it: PREVCLOSE is NOT adjusted, and the ISIN changes a day later.
TATA = _rows([("2022-07-26", "INE081A01012", "TATASTEEL", 955.0, 949.50, 960.70),
              ("2022-07-27", "INE081A01012", "TATASTEEL", 950.0, 959.40, 949.50),
              ("2022-07-28", "INE081A01012", "TATASTEEL", 97.0, 100.35, 959.40),
              ("2022-07-29", "INE081A01020", "TATASTEEL", 101.0, 107.60, 100.35)])


def _bc(lines) -> bytes:
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        z.writestr("pr28072022.csv", "x")
        z.writestr("Bc280722.csv", "SERIES,SYMBOL,SECURITY,RECORD_DT,BC_STRT_DT,BC_END_DT,EX_DT,ND_STRT_DT,ND_END_DT,PURPOSE\n"
                   + "\n".join(lines))
    return b.getvalue()


@pytest.mark.parametrize("purpose, terms", [
    ("FVSPLT FRM RS 10 TO RE 1", [0.1]), ("FV SPLT FRM RS10TO RS2", [0.2]), ("FVSPLT FRMRS 100 TO RE 1", [0.01]),
    ("BONUS 1 : 1", [0.5]), ("BONUS 3:2 /DIV-RS 0.50", [0.4]), ("BONUS 1:3", [0.75]), ("BON1:1/FVSPLTFRMRS5TORS2", [0.4, 0.5]),
    ("SCH AGMT-BONUS DEBT1:1", []), ("RIGHTS 1:1", []), ("AGM/DIV-RS10.50 SPL-RS15", []), ("AGM/DIV-1.25SPLDV- 0.60", []),
    ("AMALGAMATION", []), ("DIV - RS 22 PER SH", [])])
def test_action_terms_read_nse_wording(purpose, terms):
    """Every wording here is NSE's own (surveyed over 2019–2026)."""
    assert [f for _, f in N.action_terms(purpose)] == pytest.approx(terms)
    assert N.action_terms("MERGER/DEMERGER")[0][0] == "demerger"


def test_both_date_forms_and_the_day_before(tmp_path, monkeypatch):
    new = N.parse_actions(_bc(["EQ,KOTAKBANK,x,2026-01-14,,,2026-01-14,,,FV SPLT FRM RS 5 TO RE 1"]))
    assert new["ex_date"].tolist() == [pd.Timestamp("2026-01-14")]
    # Power Grid's 1:3 bonus had left the list on its own ex-date
    files = {"PR110923": _bc(["EQ,POWERGRID,x,12/09/2023, , ,12/09/2023, , ,BONUS 1:3"]), "PR120923": _bc(["EQ,ABC,x, , , , , , ,AGM"])}
    monkeypatch.setattr(N, "_get", lambda urls, **k: next((v for n, v in files.items() if n in urls[0]), None))
    d0, d1 = pd.Timestamp("2023-09-11"), pd.Timestamp("2023-09-12")
    acts = N.load_actions([d1], [d0, d1], cache_dir=tmp_path)
    cand = pd.DataFrame({"date": [d1], "symbol": ["POWERGRID"], "ratio": [0.74]})
    assert N.resolve_factors(cand, acts) == ({d1: 0.75}, [])


def test_split_uses_the_announced_ratio_and_keeps_the_history_across_the_isin_change():
    g = N.linked_rows(TATA, "INE081A01020")
    assert len(g) == 4                                                # was 1: cut at the ISIN change
    gaps = pd.Series(1.0, index=sorted(set(TATA["date"])))
    cand = N.action_candidates(g, gaps)
    assert list(cand["date"]) == [pd.Timestamp("2022-07-28")]
    acts = N.parse_actions(_bc(["EQ,TATASTEEL,Tata Steel Limited,29/07/2022, , ,28/07/2022, , ,FVSPLT FRM RS 10 TO RE 1 ",
                                "BE,TATASTEEL,Tata Steel Limited,29/07/2022, , ,28/07/2022, , ,FVSPLT FRM RS 10 TO RE 1 "]))
    assert len(acts) == 1
    factors, unread = N.resolve_factors(cand, {pd.Timestamp("2022-07-28"): acts})
    adj = N.adjusted_ohlcv(TATA, "INE081A01020", factors)
    assert unread == [] and adj.attrs["corporate_actions"] == 1
    np.testing.assert_allclose(adj["Close"].to_numpy(), [94.95, 95.94, 100.35, 107.60])


def test_a_crash_is_not_an_action_and_a_split_with_a_bonus_multiplies():
    day = pd.Timestamp("2023-02-02")
    cand = pd.DataFrame({"date": [day], "symbol": ["ADANIENT"], "ratio": [0.80]})
    none = N._action_frame([])
    assert N.resolve_factors(cand, {day: none}) == ({}, [])
    two = N.parse_actions(_bc(["EQ,ADANIENT,x, , , ,02/02/2023, , ,FV SPLT FRM RS 2 TO RE 1", "EQ,ADANIENT,x, , , ,02/02/2023, , ,BONUS 4:1"]))
    assert N.resolve_factors(cand, {day: two})[0][day] == pytest.approx(0.1)
    assert N.resolve_factors(cand, {day: None}) == ({}, [day])       # unread: said, not guessed
    fifth = cand.assign(ratio=0.19)                                   # no index member opens there on news
    assert N.resolve_factors(fifth, {day: none}) == ({day: 0.19}, [day])


def test_a_listing_day_is_not_an_action():
    # Eternal (then Zomato) listed on 2021-07-23 at 116 against an issue price of 76
    g = _rows([("2021-07-23", "INE758T01015", "ZOMATO", 116.0, 126.0, 76.0), ("2021-07-26", "INE758T01015", "ZOMATO", 126.0, 140.0, 126.0)])
    assert N.action_candidates(g, pd.Series(1.0, index=g["date"])).empty


def test_a_network_fault_is_never_remembered_as_a_holiday(tmp_path, monkeypatch):
    monkeypatch.setattr(N.time, "sleep", lambda s: None)
    day = "2024-03-04"
    monkeypatch.setattr(requests, "get", lambda *a, **k: _Resp(503))
    out = N.load_bhavcopies(day, day, cache_dir=tmp_path)
    assert out.empty and out.attrs["unread_days"] == [day]
    assert not list(tmp_path.rglob("*.nofile"))
    calls = []
    monkeypatch.setattr(requests, "get", lambda *a, **k: (calls.append(1), _Resp(404))[1])
    N.load_bhavcopies(day, day, cache_dir=tmp_path)
    assert calls and list(tmp_path.rglob("*.nofile"))                 # it asked again; 404 is a holiday


def test_a_weekend_session_is_found_from_the_previous_closes():
    a, b = pd.Timestamp("2020-01-31"), pd.Timestamp("2020-02-03")
    fr = {a: pd.DataFrame({"isin": list("abc"), "close": [10.0, 20.0, 30.0]}),
          b: pd.DataFrame({"isin": list("abc"), "prev_close": [9.5, 19.0, 29.0]})}
    assert N._missed_sessions(fr) == [pd.Timestamp("2020-02-01"), pd.Timestamp("2020-02-02")]
    fr[b]["prev_close"] = fr[a]["close"]
    assert N._missed_sessions(fr) == []


def test_archive_cache_follows_the_cache_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("NISHKARSH_CACHE_DIR", str(tmp_path))
    assert N.default_cache_dir() == tmp_path / "nse_archive"


# ── the sheet's address is a secret ──────────────────────────────────────────
@pytest.mark.parametrize("fail", ["connection", "503"])
def test_a_failed_sheet_never_names_its_address(monkeypatch, caplog, fail):
    def get(url, **k):
        if fail == "503":
            return _Resp(503)
        raise requests.ConnectionError(f"Max retries exceeded with url: /spreadsheets/d/{SHEET_ID}/export")
    monkeypatch.setattr(requests, "get", get)
    monkeypatch.setattr("data.circuit_breaker.time.sleep", lambda s: None)
    with caplog.at_level(logging.DEBUG):
        r = F.fetch_sheet(f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit#gid=0", force=True)
    assert r.value is None and "Google Sheets" in r.note
    assert SHEET_ID not in r.note and SHEET_ID not in caplog.text
    assert SHEET_ID not in redact(f"url: /spreadsheets/d/{SHEET_ID}/export")


# ── today's unfinished bar ───────────────────────────────────────────────────
@pytest.mark.parametrize("clock, kept", [("11:00", 1), ("15:45", 1), ("16:05", 2)])
def test_todays_bar_waits_for_the_close(monkeypatch, clock, kept):
    monkeypatch.setattr(F, "_now_ist", lambda: pd.Timestamp(f"2026-12-24 {clock}"))
    df = pd.DataFrame({"Close": [1.0, 2.0]}, index=pd.to_datetime(["2026-12-23", "2026-12-24"]))
    out = F._drop_open_session({"TCS.NS": df, "^NSEI": df, "GLD": df})
    assert len(out["TCS.NS"]) == len(out["^NSEI"]) == kept and len(out["GLD"]) == 2


# ── the sheet's numbers and rows ─────────────────────────────────────────────
def test_numbers_as_sheets_print_them():
    s = pd.Series(["24,500.10", "1,23,456", "₹ 512.4", "1.25%", "(3.2)", "−7", "1,25", "#N/A", "", None, 5])
    got = to_number(s)
    np.testing.assert_allclose(got.iloc[[0, 1, 2, 3, 4, 5, 10]], [24500.10, 123456, 512.4, 1.25, -3.2, -7, 5])
    assert got.iloc[[6, 7, 8, 9]].isna().all() and unreadable(s) == 2


def _sheet():
    s = synthetic_sheet(7, 4000)
    return s, PipelineConfig.build(today=s["DATE"].iloc[-1]), pd.Timestamp(s["DATE"].iloc[-1])


def test_grouped_index_column_is_kept():
    s, cfg, last = _sheet()
    s["NIFTY"] = [f"{v:,.2f}" for v in np.linspace(9000, 26000, len(s))]
    p = prepare_sheet(s, cfg, last)
    assert p.sheet_panel["NIFTY"].iloc[-1] == 26000.0                 # was dropped without a word


def test_rows_prepared_ahead_are_not_readings():
    s, cfg, last = _sheet()
    ahead = pd.DataFrame({"DATE": pd.bdate_range(last + pd.Timedelta(days=1), periods=30).strftime("%Y-%m-%d")})
    both = pd.concat([s, ahead], ignore_index=True)
    base = prepare_sheet(s, cfg, last)
    for today, word in ((last, "Future rows"), (last + pd.Timedelta(days=90), "Unfinished rows")):
        p = prepare_sheet(both, cfg, today)
        assert p.dates[-1] == last and p.content_hash == base.content_hash
        assert any(w.startswith(word) for w in p.warnings)
    with pytest.raises(InputError):
        prepare_sheet(s, cfg, "2001-01-01")


# ── every number on the read's own date ──────────────────────────────────────
def test_precedent_is_silent_when_the_read_is_top_down_only():
    n = 900
    idx = pd.bdate_range("2020-01-01", periods=n)
    rng = np.random.default_rng(0)
    nko = pd.DataFrame({c: rng.normal(size=n) for c in ("P_top_down", "P_bottom_up", "P_agreement")}, index=idx)
    nko["NKO"] = 30 * nko.mean(axis=1)
    nko["two_system"] = True
    lv = pd.Series(np.exp(np.cumsum(rng.normal(0, 0.01, n))) * 1e4, index=idx)
    cfg = PipelineConfig.build(today=idx[-1])
    assert compute_precedent(nko, lv, cfg)["analogs"]
    nko.loc[idx[-3:], "two_system"] = False
    nko.loc[idx[-3:], ["P_bottom_up", "P_agreement"]] = np.nan
    assert compute_precedent(nko, lv, cfg) == {"analogs": [], "summary": {}, "hero": None}


def test_freshness_is_read_against_now():
    f = build_freshness("2026-12-23", "2026-12-23")
    notes = build_notices(warnings=["Predictors not in the sheet (ignored): X"], synthetic=False, forward_mode=True, nko=None, freshness=f)
    assert f["label"] == "CURRENT"
    f2, n2 = refresh_freshness(f, notes, "2026-12-29")
    assert f2["behind"] == 4 and n2[0]["title"] == "Latest data unavailable" and len(n2) == 2
    assert refresh_freshness(f2, n2, "2026-12-29") == (f2, n2)


def test_a_type_error_inside_a_source_is_not_swallowed():
    def broken(a, force=False):
        raise TypeError("inside")
    with pytest.raises(TypeError, match="inside"):
        _call(broken, 1, force=True)
    assert _call(lambda a: a, 3, force=True) == 3
