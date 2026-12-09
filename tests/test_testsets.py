import datetime as dt

import pandas as pd
import pytest

from tempochart import testsets

D = dt.date


def _meta(latest_start):
    return {"data": {"latest_period": {"start": latest_start}}}


def _frame(refs):
    starts = [pd.Timestamp(r + "-01") for r in refs]
    return pd.DataFrame({
        "REF_DATE": refs,
        "period_start": starts,
        "period_end": [s + pd.offsets.MonthEnd(0) for s in starts],
    })


def test_configured_offsets():
    assert testsets.test_sets() == {"latest": 0, "post_cutoff": 8, "pre_cutoff": 20}


@pytest.mark.parametrize("d,n,out", [
    (D(2026, 10, 1), -8, D(2026, 2, 1)),
    (D(2026, 10, 1), -20, D(2025, 2, 1)),
    (D(2026, 1, 1), -1, D(2025, 12, 1)),
    (D(2024, 3, 31), -1, D(2024, 2, 29)),  # day clamped
])
def test_shift_months(d, n, out):
    assert testsets.shift_months(d, n) == out


def test_truncate_monthly_drops_exact_number_of_periods():
    refs = [f"{y}-{m:02d}" for y in (2024, 2025, 2026) for m in range(1, 13)][:34]  # ... 2026-10
    df = _frame(refs)
    meta = _meta("2026-10-01")
    assert testsets.latest_period(testsets.truncate(df, meta, "latest"))["ref_date"] == "2026-10"
    assert testsets.latest_period(testsets.truncate(df, meta, "post_cutoff"))["ref_date"] == "2026-02"
    assert testsets.latest_period(testsets.truncate(df, meta, "pre_cutoff"))["ref_date"] == "2025-02"
    assert len(testsets.truncate(df, meta, "pre_cutoff")) == len(refs) - 20


def test_anchor_is_table_latest_not_frame_latest():
    """A series that stopped early must still be cut relative to the table's latest period."""
    df = _frame(["2025-01", "2025-02", "2025-03"])
    meta = _meta("2026-10-01")
    assert testsets.truncate(df, meta, "post_cutoff")["REF_DATE"].tolist() == ["2025-01", "2025-02", "2025-03"]
    assert testsets.truncate(df, meta, "pre_cutoff")["REF_DATE"].tolist() == ["2025-01", "2025-02"]


def test_quarterly_keeps_latest_period_at_or_before_limit():
    refs = ["2025-04", "2025-07", "2025-10", "2026-01", "2026-04", "2026-07"]
    df = _frame(refs)
    meta = _meta("2026-07-01")
    assert testsets.latest_period(testsets.truncate(df, meta, 8))["ref_date"] == "2025-10"  # limit 2025-11


def test_unknown_test_set():
    with pytest.raises(KeyError):
        testsets.offset_months("nope")
