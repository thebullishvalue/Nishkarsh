"""The time in India. The hosted server runs on UTC, whose date is yesterday's until 05:30 IST."""
from __future__ import annotations

import pandas as pd


def now_ist() -> pd.Timestamp:
    """Now in India, as a naive time: what the exchange's dates are compared with."""
    return pd.Timestamp.now(tz="Asia/Kolkata").tz_localize(None)
