"""Normalize StatCan REF_DATE strings to [period_start, period_end] date ranges.

StatCan CSVs encode the reference period in a handful of string shapes; which
calendar span a value covers depends on the table frequency:

    "2024"        calendar year (annual, every-N-years, occasional)
    "2024/2025"   fiscal / split year, starting `fiscal_start_month` of the first year
    "2024-01"     month-anchored period; span = months per period for the frequency
                  (monthly 1, bimonthly 2, quarterly 3, semi-annual 6, annual 12)
    "2024-01-06"  a single date; daily = that day, weekly/biweekly = the 7/14-day
                  window ending (or starting, see `week_anchor`) on that date

Everything is computed from the string + frequency alone, so new periods added
to a table parse identically to old ones.
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass

# WDS frequencyCode -> canonical name (from getCodeSets)
FREQ_CODES: dict[int, str] = {
    1: "daily",
    2: "weekly",
    4: "biweekly",
    6: "monthly",
    7: "bimonthly",
    9: "quarterly",
    11: "semi-annual",
    12: "annual",
    13: "every 2 years",
    14: "every 3 years",
    15: "every 4 years",
    16: "every 5 years",
    17: "every 10 years",
    18: "occasional",
    19: "occasional quarterly",
    20: "occasional monthly",
    21: "occasional daily",
}

# Months covered by a "YYYY-MM" REF_DATE, per frequency.
_MONTHS_PER_PERIOD = {
    "monthly": 1,
    "occasional monthly": 1,
    "bimonthly": 2,
    "quarterly": 3,
    "occasional quarterly": 3,
    "semi-annual": 6,
    "annual": 12,
}
# Days covered by a "YYYY-MM-DD" REF_DATE, per frequency.
_DAYS_PER_PERIOD = {"weekly": 7, "biweekly": 14}

_RE_YEAR = re.compile(r"^(\d{4})$")
_RE_SPLIT_YEAR = re.compile(r"^(\d{4})/(\d{4})$")
_RE_MONTH = re.compile(r"^(\d{4})-(\d{2})$")
_RE_DAY = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")


def normalize_frequency(freq: str | int) -> str:
    """Map a WDS frequencyCode or a metadata 'Frequency' string to a canonical name."""
    if isinstance(freq, int) or (isinstance(freq, str) and freq.strip().isdigit()):
        code = int(freq)
        if code not in FREQ_CODES:
            raise ValueError(f"Unknown WDS frequencyCode {code}")
        return FREQ_CODES[code]
    name = freq.strip().lower()
    if name not in FREQ_CODES.values():
        raise ValueError(f"Unknown frequency {freq!r}")
    return name


def add_months(d: dt.date, n: int) -> dt.date:
    """First-of-month arithmetic: add n months to a date whose day is 1."""
    m = d.month - 1 + n
    return dt.date(d.year + m // 12, m % 12 + 1, 1)


@dataclass(frozen=True)
class Period:
    start: dt.date
    end: dt.date  # inclusive


def parse_ref_date(
    ref: str,
    freq: str,
    *,
    fiscal_start_month: int = 4,
    week_anchor: str = "end",
) -> Period:
    ref = ref.strip()
    if m := _RE_DAY.match(ref):
        d = dt.date(int(m[1]), int(m[2]), int(m[3]))
        days = _DAYS_PER_PERIOD.get(freq, 1)
        if days == 1:
            return Period(d, d)
        if week_anchor == "end":
            return Period(d - dt.timedelta(days=days - 1), d)
        if week_anchor == "start":
            return Period(d, d + dt.timedelta(days=days - 1))
        raise ValueError(f"week_anchor must be 'start' or 'end', got {week_anchor!r}")
    if m := _RE_MONTH.match(ref):
        start = dt.date(int(m[1]), int(m[2]), 1)
        months = _MONTHS_PER_PERIOD.get(freq, 1)
        return Period(start, add_months(start, months) - dt.timedelta(days=1))
    if m := _RE_YEAR.match(ref):
        y = int(m[1])
        return Period(dt.date(y, 1, 1), dt.date(y, 12, 31))
    if m := _RE_SPLIT_YEAR.match(ref):
        y1, y2 = int(m[1]), int(m[2])
        if y2 <= y1:
            raise ValueError(f"Bad split-year REF_DATE {ref!r}")
        start = dt.date(y1, fiscal_start_month, 1)
        return Period(start, add_months(start, 12 * (y2 - y1)) - dt.timedelta(days=1))
    raise ValueError(f"Unrecognized REF_DATE format {ref!r} (frequency {freq!r})")


def next_period(p: Period) -> Period:
    """The period immediately after `p`, with the same shape (months or days)."""
    start = p.end + dt.timedelta(days=1)
    month_aligned = p.start.day == 1 and start.day == 1
    if month_aligned:
        months = (start.year - p.start.year) * 12 + (start.month - p.start.month)
        return Period(start, add_months(start, months) - dt.timedelta(days=1))
    return Period(start, start + (p.end - p.start))
