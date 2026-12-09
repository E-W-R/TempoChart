import datetime as dt

import pytest

from tempochart.periods import Period, next_period, normalize_frequency, parse_ref_date

D = dt.date


@pytest.mark.parametrize(
    "ref,freq,start,end",
    [
        ("2024-01", "monthly", D(2024, 1, 1), D(2024, 1, 31)),
        ("2024-02", "monthly", D(2024, 2, 1), D(2024, 2, 29)),  # leap year
        ("2024-12", "monthly", D(2024, 12, 1), D(2024, 12, 31)),
        ("2024-10", "quarterly", D(2024, 10, 1), D(2024, 12, 31)),
        ("2024-07", "semi-annual", D(2024, 7, 1), D(2024, 12, 31)),
        ("2024-11", "bimonthly", D(2024, 11, 1), D(2024, 12, 31)),
        ("2024", "annual", D(2024, 1, 1), D(2024, 12, 31)),
        ("2021", "every 5 years", D(2021, 1, 1), D(2021, 12, 31)),
        ("2024/2025", "annual", D(2024, 4, 1), D(2025, 3, 31)),
        ("2024-03-15", "daily", D(2024, 3, 15), D(2024, 3, 15)),
        ("2024-03-16", "weekly", D(2024, 3, 10), D(2024, 3, 16)),
        ("2024-03-16", "biweekly", D(2024, 3, 3), D(2024, 3, 16)),
    ],
)
def test_parse_ref_date(ref, freq, start, end):
    assert parse_ref_date(ref, freq) == Period(start, end)


def test_week_anchor_start():
    assert parse_ref_date("2024-03-10", "weekly", week_anchor="start") == Period(D(2024, 3, 10), D(2024, 3, 16))


def test_fiscal_start_override():
    assert parse_ref_date("2023/2024", "annual", fiscal_start_month=8) == Period(D(2023, 8, 1), D(2024, 7, 31))


def test_bad_format():
    with pytest.raises(ValueError):
        parse_ref_date("Q1 2024", "quarterly")


def test_normalize_frequency():
    assert normalize_frequency(6) == "monthly"
    assert normalize_frequency("Quarterly") == "quarterly"
    assert normalize_frequency("9") == "quarterly"


@pytest.mark.parametrize(
    "ref,freq",
    [("2024-11", "monthly"), ("2024-10", "quarterly"), ("2024", "annual"), ("2024/2025", "annual"), ("2024-12-28", "weekly")],
)
def test_next_period_matches_parse(ref, freq):
    p = parse_ref_date(ref, freq)
    n = next_period(p)
    assert n.start == p.end + dt.timedelta(days=1)
    assert (n.end - n.start).days in range((p.end - p.start).days - 3, (p.end - p.start).days + 4)
