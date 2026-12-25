"""NSE's calendar: a holiday or an unfinished session is not a missed day; the list's updater."""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest

import data.holidays as H
from pipeline.shell import build_freshness, refresh_freshness

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import update_holidays as U  # noqa: E402


def test_the_list_is_well_formed():
    d = pd.to_datetime(pd.read_csv(H.HOLIDAYS_CSV)["date"])
    assert d.is_monotonic_increasing and d.is_unique and (d.dt.weekday < 5).all()
    assert (d.dt.year.value_counts().loc[2019:2027] >= 8).all()


@pytest.mark.parametrize("as_of, today, label", [
    ("2026-12-24", "2026-12-25", "CURRENT"),         # Christmas
    ("2026-12-24", "2026-12-27", "CURRENT"),         # … and its weekend
    ("2026-12-24", "2026-12-28", "1D BEHIND"),
    ("2026-10-19", "2026-10-21", "1D BEHIND"),       # a holiday inside the gap
    ("2026-12-21", "2026-12-24", "STALE")])
def test_holidays_are_not_missed_days(as_of, today, label):
    assert build_freshness(as_of, today)["label"] == label


@pytest.mark.parametrize("now, behind", [
    ("2026-12-28 09:30", 0), ("2026-12-28 15:59", 0), ("2026-12-28 16:00", 1), ("2026-12-29 08:00", 1)])
def test_a_session_counts_once_it_is_over(monkeypatch, now, behind):
    day = H.last_closed_day(now)
    assert H.last_closed_day(pd.Timestamp(now, tz="Asia/Kolkata").tz_convert("UTC")) == day    # any host's clock
    monkeypatch.setattr("pipeline.shell.last_closed_day", lambda: day)
    f = build_freshness("2026-12-24")
    assert f["behind"] == behind and refresh_freshness(f, []) == (f, [])


def test_a_missing_list_counts_weekdays(monkeypatch, tmp_path):
    monkeypatch.setattr(H, "HOLIDAYS_CSV", tmp_path / "none.csv")
    H.nse_holidays.cache_clear()
    try:
        assert H.sessions_between("2026-12-24", "2026-12-25") == 1
    finally:
        H.nse_holidays.cache_clear()


CIRCULAR = "NSE/CMTR/78111 Date: December 22, 2026 Sr. No Date Day\n" + "\n".join(
    f"{i} {d} x" for i, d in enumerate(["January 26,2027", "March 10, 2027", "26-Mar-2027", "14 April 2027", "April 15,2027",
                                        "May 17,2027", "June 16,2027", "August 15, 2027", "October 29,2027"], 1)
) + "\nFor and on behalf of NSE January 1, 2027"


def test_circular_dates_read_the_table_only():
    d = U.circular_dates(CIRCULAR, 2027)
    assert len(d) == 9 and d[0] == pd.Timestamp("2027-01-26") and pd.Timestamp("2027-01-01") not in d


@pytest.fixture
def updater(monkeypatch, tmp_path):
    f = tmp_path / "h.csv"
    f.write_text("date,source\n2026-11-24,x\n2026-12-25,NSE circular x\n")
    monkeypatch.setattr(U, "HOLIDAYS_CSV", f)
    monkeypatch.setattr(U, "find_circular", lambda y: (CIRCULAR, "u"))
    return f, lambda closed: monkeypatch.setattr(U.N, "_get", lambda urls, **k: None if any(
        pd.Timestamp(c).strftime("%Y%m%d") in u for c in closed for u in urls) else b"x")


def test_updater_takes_the_files_word_for_past_days(updater):
    f, closed = updater
    closed(["2026-12-10", "2026-12-14"])             # the 10th: no file, later days have one; the 14th: today's is not out yet
    assert U.main("2026-12-15") == 0
    d = pd.read_csv(f)["date"].tolist()
    assert "2026-12-10" in d and "2026-12-14" not in d
    assert "2026-11-24" not in d                     # listed, but NSE has a file: it traded
    assert "2027-01-26" in d and "2027-08-15" not in d     # next year read; the Sunday left out


def test_updater_leaves_the_list_alone_when_nse_is_down(updater, monkeypatch):
    f, _ = updater
    text = f.read_text()
    def down(*a, **k):
        raise U.N.ArchiveUnavailable("503")
    monkeypatch.setattr(U.N, "_get", down)
    monkeypatch.setattr(U, "find_circular", lambda y: down())
    assert U.main("2026-12-15") == 1 and f.read_text() == text
