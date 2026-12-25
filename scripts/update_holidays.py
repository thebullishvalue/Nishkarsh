"""
Keep ``data/nse_holidays.csv`` current from NSE's public archive (Vaaydo's panchang, for Nishkarsh).

    python scripts/update_holidays.py

1. Days past: a recent weekday with no NSE file, while a later day has one, was a holiday (this
   catches one declared at short notice). A listed holiday that has a file was a session. The
   files are the authority.
2. Days ahead: from October, the next year's list is read from NSE's circular "Trading holidays
   for the calendar year ...". The same is done for the current year if it has none.

Prints what it did. Exit code 1 when something needed could not be read; the list is then left as
it was for that part. Needs ``pypdf`` for step 2 only.
"""

from __future__ import annotations

import io
import re
import sys
import time
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from data import nse_archive as N  # noqa: E402
from data.holidays import HOLIDAYS_CSV  # noqa: E402

LOOKBACK = 15            # weekdays checked against NSE's files on each run
SCAN = 300               # circular numbers walked back per run (NSE issues about 50 a working day)
MIN_DATES = 8            # NSE lists 10–20 dates a year: a shorter read is a parse failure
MONTHS = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def circular_dates(text: str, year: int) -> list[pd.Timestamp]:
    """The holiday table's dates for ``year``: "January 26,2027", "26-Jan-2027", "26 January 2027"."""
    low = text.lower()
    body = text[low.find("sr. no"):] if "sr. no" in low else text
    body = body.split("For and on behalf")[0]
    found = [(m, d, y) for m, d, y in re.findall(r"\b([A-Za-z]{3,9})\s+(\d{1,2}),?\s*(\d{4})\b", body)]
    found += [(m, d, y) for d, m, y in re.findall(r"\b(\d{1,2})[-\s/]([A-Za-z]{3,9})[-\s/,]+(\d{4})\b", body)]
    out = set()
    for m, d, y in found:
        month = MONTHS.get(m[:3].lower())
        try:
            if month and int(y) == year:
                out.add(pd.Timestamp(year, month, int(d)))
        except ValueError:
            pass
    return sorted(out)


def _pdf_text(url: str) -> str | None:
    raw = N._get([url])
    time.sleep(0.25)
    if raw is None or not raw.startswith(b"%PDF"):
        return None
    from pypdf import PdfReader
    return "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(raw)).pages)


def find_circular(year: int) -> tuple[str, str] | None:
    """(text, url) of the capital-market circular for ``year``: the feed first, then recent numbers."""
    want = f"trading holidays for the calendar year {year}"
    base = N._HOSTS[0] + "/content"
    feed = (N._get([f"{base}/RSS/Circulars.xml"]) or b"").decode("utf-8", "replace")
    links = re.findall(r"<link>\s*(\S+?/circulars/([A-Z]+)(\d+)\.pdf)\s*</link>", feed)
    top = max((int(n) for _, _, n in links), default=0)
    urls = [u for u, dept, _ in links if dept == "CMTR"]
    urls += [f"{base}/circulars/CMTR{n}.pdf" for n in range(top, max(top - SCAN, 0), -1)]
    for u in dict.fromkeys(urls):
        text = _pdf_text(u)
        if text and want in " ".join(text.split()).lower():
            return text, u
    return None


def from_files(hol: dict, today: pd.Timestamp) -> list[str]:
    """Correct ``hol`` ({day: source}) from the recent daily files; returns what changed."""
    days = list(pd.bdate_range(end=today - pd.Timedelta(days=1), periods=LOOKBACK))
    has_file = {d: N._get(N.bhavcopy_urls(d)) is not None for d in days}
    newest = max((d for d, ok in has_file.items() if ok), default=None)
    out = []
    for d, ok in has_file.items():
        if ok and d in hol:
            del hol[d]
            out.append(f"removed {d.date()}: NSE has a file for it")
        elif not ok and newest is not None and d < newest and d not in hol:
            hol[d] = "no NSE file for the day"
            out.append(f"added {d.date()}: no NSE file")
    return out


def from_circular(hol: dict, year: int) -> tuple[bool, str]:
    got = find_circular(year)
    if got is None:
        return False, f"{year}: circular not found yet"
    text, url = got
    dates = circular_dates(text, year)
    if len(dates) < MIN_DATES:
        return False, f"{year}: only {len(dates)} date(s) read from {url}; nothing changed"
    ref = re.search(r"NSE/CMTR/\d+", text)
    source = f"NSE circular {ref.group(0) if ref else url.rsplit('/', 1)[-1]}"
    week = [d for d in dates if d.weekday() < 5]
    for d in week:
        hol.setdefault(d, source)
    return True, f"{year}: {len(week)} weekday holidays from {source}"


def main(today=None) -> int:
    today = pd.Timestamp(today) if today is not None else pd.Timestamp.now(tz="Asia/Kolkata").tz_localize(None).normalize()
    t = pd.read_csv(HOLIDAYS_CSV)
    before = dict(zip(pd.to_datetime(t["date"]), t["source"].astype(str)))
    hol, bad = dict(before), 0
    try:
        for line in from_files(hol, today) or ["recent days agree with NSE's files"]:
            print(line)
    except N.ArchiveUnavailable as e:
        hol, bad = dict(before), 1
        print(f"recent days not checked: {e}")
    for y in [today.year] + ([today.year + 1] if today.month >= 10 else []):
        if any("circular" in s for d, s in hol.items() if d.year == y):
            continue
        try:
            ok, line = from_circular(hol, y)
        except Exception as e:  # noqa: BLE001 — reported; the next run tries again
            ok, line = False, f"{y}: circular not read ({type(e).__name__}: {e})"
        # next year's circular appears in December; its absence is a fault only once the year began
        bad |= int(not ok and (y == today.year or "not found" not in line))
        print(line)
    if hol != before:
        out = pd.DataFrame(sorted(hol.items()), columns=["date", "source"])
        out.assign(date=out["date"].dt.strftime("%Y-%m-%d")).to_csv(HOLIDAYS_CSV, index=False, lineterminator="\n")
    print("list updated" if hol != before else "list unchanged")
    return bad


if __name__ == "__main__":
    sys.exit(main())
