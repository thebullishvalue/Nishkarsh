"""
The single number parser for every sheet column that crosses the IO boundary.

A sheet shows numbers the way people read them: ``24,500.10``, ``1,23,456``, ``₹ 512.4``,
``1.25%``, ``(3.2)``. ``pd.to_numeric`` turns each of those into a missing value, and a column
of them into no column at all. :func:`to_number` reads them; what it cannot read stays missing
and is counted (:func:`unreadable`), never guessed: a decimal comma ("1,25") is not a number
here, because it could as well be a typo for 125 or 1.25.

A percentage keeps its printed figure (``1.25%`` → 1.25). Pure: no IO, no state.
"""

from __future__ import annotations

import re

import pandas as pd

__all__ = ["to_number", "unreadable"]

#: Digits grouped the western (1,234,567) or the Indian way (12,34,567).
_GROUPED = re.compile(r"^[+-]?\d{1,3}(?:,\d{2,3})*,\d{3}(?:\.\d*)?$")
_BLANKS = {"", "-", "–", "—", "nan", "none", "null", "n/a", "na", "nat"}


def _clean(v):
    if not isinstance(v, str):
        return v
    t = v.replace("\u00a0", " ").replace("\u2212", "-").strip()
    neg = t.startswith("(") and t.endswith(")")
    if neg:
        t = t[1:-1].strip()
    t = re.sub(r"^([+-]?)\s*(?:₹|\$|Rs\.?|INR)\s*", r"\1", t, flags=re.I)
    t = t.removesuffix("%").strip()
    if _GROUPED.match(t):
        t = t.replace(",", "")
    return "-" + t if neg and t and t[0] not in "+-" else t


def to_number(series: pd.Series) -> pd.Series:
    """``series`` as floats; anything unreadable is NaN."""
    if pd.api.types.is_numeric_dtype(series.dtype):
        return pd.to_numeric(series, errors="coerce")
    if pd.api.types.is_datetime64_any_dtype(series.dtype):
        return pd.Series(float("nan"), index=series.index, name=series.name)   # a date is not a number
    return pd.to_numeric(series.map(_clean), errors="coerce")


def unreadable(series: pd.Series) -> int:
    """Cells that hold something, but not a number (``#N/A``, text)."""
    if pd.api.types.is_numeric_dtype(series.dtype):
        return 0
    text = series.dropna().astype(str).str.strip().str.lower()
    held = text[~text.isin(_BLANKS)]
    return int(to_number(series).reindex(held.index).isna().sum()) if series.index.is_unique else 0
