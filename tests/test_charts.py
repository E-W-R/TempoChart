from collections import Counter
from pathlib import Path

import pandas as pd
import pytest

from tempochart import ingest, schema
from tempochart.charts import contract, gen, prompts, runner
from tempochart.config import table_ids
from tempochart.tables import write_json_atomic

from .conftest import make_table_zip

FIXTURES = Path(__file__).parent / "fixtures" / "charts"


# ----------------------------------------------------------------------------- static checks


@pytest.mark.parametrize("name", ["14100017_1", "14100017_2", "18100004_1", "23100312_1", "99_bad_mixed", "99_bad_unstable"])
def test_fixture_sources_pass_static_checks(name):
    src = (FIXTURES / f"{name}.py").read_text()
    tid = contract.module_constants(__import__("ast").parse(src))["TABLE_ID"]
    iss = contract.check_source(src, allowed_strings=contract.allowed_strings(schema.load_schema(tid)["schema"]))
    assert iss.ok, iss.errors


def test_static_check_catches_contract_violations():
    errs = " | ".join(contract.check_source((FIXTURES / "99_bad_static.py").read_text()).errors)
    assert "matplotlib.pyplot" in errs  # wrong library for the slot
    assert "textinfo" in errs           # percentages on pie slices
    assert "write_image" in errs        # saving is the harness's job
    assert "'2026-10'" in errs          # hardcoded period


def test_years_inside_schema_strings_are_allowed():
    src = (FIXTURES / "18100004_1.py").read_text().replace('ax.set_xlabel("Index (2002=100)")', 'ax.set_xlabel("2002=100")')
    assert contract.check_source(src, allowed_strings={"2002=100"}).ok
    assert not contract.check_source(src, allowed_strings=set()).ok


# ----------------------------------------------------------------------------- selection checks


def _frame(n_months=12):
    months = pd.date_range("2025-01-01", periods=n_months, freq="MS")
    rows = []
    for m in months:
        for geo in ("Canada", "Ontario", "Quebec"):
            for prod, uom in (("Food", "Dollars"), ("Rate", "Percent")):
                rows.append({"REF_DATE": m.strftime("%Y-%m"), "period_start": m, "period_end": m + pd.offsets.MonthEnd(0),
                             "GEO": geo, "Prod": prod, "UOM": uom, "SCALAR_FACTOR": "units", "VALUE": float(len(rows))})
    return pd.DataFrame(rows)


def test_valid_time_axis_selection():
    df = _frame()
    data = df[df["Prod"].eq("Food")]
    iss, s = contract.check_selection(df, data, "multi_line", "time_axis")
    assert iss.ok, iss.errors
    assert s["n_periods"] == 12 and s["varying_dimensions"] == ["GEO"] and s["fixed_dimensions"] == {"Prod": "Food"}
    assert [r["GEO"] for r in s["series"]] == ["Canada", "Ontario", "Quebec"]


@pytest.mark.parametrize("make,needle", [
    (lambda df: df[df["Prod"].eq("Food")].assign(VALUE=0.0), "modified values"),
    (lambda df: df[df["Prod"].eq("Food") & (df["period_start"] < df["period_start"].max())], "not the latest"),
    (lambda df: df[df["Prod"].eq("Food") & (df["period_start"] > df["period_start"].max() - pd.DateOffset(months=3))], "at least 6 periods"),
    (lambda df: df[df["GEO"].eq("Canada")], "mixed units"),
    (lambda df: df[df["GEO"].eq("Canada")].drop(columns=["Prod"]), "dropped columns"),
    (lambda df: df[df["Prod"].eq("Food")].iloc[:-1], "one row per period"),
    (lambda df: df[df["Prod"].eq("Nope")], "no rows"),
])
def test_selection_violations(make, needle):
    df = _frame()
    iss, _ = contract.check_selection(df, make(df), "multi_line", "time_axis")
    assert any(needle in e for e in iss.errors), iss.errors


def test_long_and_yearly_windows_allowed():
    df = _frame(n_months=48)
    food = df[df["Prod"].eq("Food")]
    iss, s = contract.check_selection(df, food, "multi_line", "time_axis")  # full history
    assert iss.ok, iss.errors
    assert s["n_periods"] == 48 and s["period_step"] == 1
    yearly = food[food["period_start"].dt.month.eq(df["period_start"].max().month)]
    iss, s = contract.check_selection(df, yearly, "line", "time_axis")
    assert not iss.ok  # 4 yearly points < min_time_periods
    df = _frame(n_months=96)
    food = df[df["Prod"].eq("Food")]
    yearly = food[food["period_start"].dt.month.eq(df["period_start"].max().month)]
    iss, s = contract.check_selection(df, yearly, "grouped_bar", "time_axis")
    assert iss.ok, iss.errors
    assert s["period_step"] == 12 and s["n_periods"] == 8


def test_uneven_periods_and_long_bars_rejected():
    df = _frame(n_months=48)
    food = df[df["Prod"].eq("Food")]
    months = sorted(df["period_start"].unique())
    uneven = food[food["period_start"].isin(months[-10:-3] + months[-1:])]
    iss, _ = contract.check_selection(df, uneven, "multi_line", "time_axis")
    assert any("evenly spaced" in e for e in iss.errors), iss.errors
    iss, _ = contract.check_selection(df, food, "bar", "time_axis")
    assert any("at most 36 periods" in e for e in iss.errors), iss.errors


def test_window_must_start_where_all_series_have_data():
    df = _frame(n_months=24)
    df = df.drop(df.index[(df["GEO"] == "Quebec") & (df["period_start"] < "2025-07-01")]).reset_index(drop=True)
    food = df[df["Prod"].eq("Food")]
    iss, _ = contract.check_selection(df, food, "multi_line", "time_axis")
    assert any("unbroken data" in e for e in iss.errors), iss.errors
    iss, s = contract.check_selection(df, food[food["period_start"] >= "2025-07-01"], "multi_line", "time_axis")
    assert iss.ok, iss.errors


def test_stability_fixed_length_or_fixed_start():
    base = {"series": [], "varying_dimensions": [], "fixed_dimensions": {}, "period_step": 1, "latest_period": "x"}
    run = lambda **kw: {"errors": [], "summary": {**base, **kw}}  # noqa: E731
    same_len = {"latest": run(n_periods=24, first_period="2024-11"), "pre": run(n_periods=24, first_period="2023-03")}
    same_start = {"latest": run(n_periods=600, first_period="1976-01"), "pre": run(n_periods=580, first_period="1976-01")}
    drift = {"latest": run(n_periods=600, first_period="1976-01"), "pre": run(n_periods=290, first_period="1990-07")}
    assert not runner.stability_errors(same_len) and not runner.stability_errors(same_start)
    assert any("time window differs" in e for e in runner.stability_errors(drift))


def test_latest_period_selection_must_be_single_period():
    df = _frame()
    iss, _ = contract.check_selection(df, df[df["Prod"].eq("Food")], "bar", "latest_period")
    assert any("latest_period" in e for e in iss.errors)


# ----------------------------------------------------------------------------- prompts + parsing


def test_slot_plan_balances_libraries():
    tables = table_ids()
    slots = [s for t in tables for s in prompts.plan_slots(t, tables)]
    per_lib = Counter(s.library for s in slots)
    assert len(set(per_lib.values())) == 1  # equal proportion
    for t in tables:
        assert sorted(s.library for s in prompts.plan_slots(t, tables)) == sorted(per_lib)  # one per library per table
    assert prompts.plan_slots(tables[0], tables) == prompts.plan_slots(tables[0], tables)  # deterministic


def test_system_prompt_has_no_unfilled_placeholders():
    text = prompts.table_system_prompt()
    assert "$" not in text and "640×480" in text and "`heatmap`" in text


def test_parse_response():
    slots = prompts.plan_slots(table_ids()[0])
    text = "".join(
        f'<chart slot="{s.slot}">\n<idea>Idea {s.slot}.</idea>\n```python\nCHART_TYPE = "line"\n```\n</chart>\n' for s in slots[:-1]
    ) + '<chart slot="9"><idea>x</idea>\n```python\npass\n```\n</chart>'
    parsed, problems = gen.parse_response(text, slots)
    assert set(parsed) == {s.slot for s in slots[:-1]}
    assert parsed[1] == ("Idea 1.", 'CHART_TYPE = "line"\n')
    assert any("missing" in p for p in problems) and any("unexpected" in p for p in problems)


def test_plotly_default_pie_percentages_are_caught():
    import plotly.graph_objects as go

    assert not runner.plotly_value_labels(go.Figure(go.Pie(labels=["a", "b"], values=[1, 2]))).ok
    assert runner.plotly_value_labels(go.Figure(go.Pie(labels=["a", "b"], values=[1, 2], textinfo="label"))).ok
    assert not runner.plotly_value_labels(go.Figure(go.Bar(x=["a"], y=[1], texttemplate="%{y}"))).ok


# ----------------------------------------------------------------------------- end to end (synthetic table)

MONTHS = [f"{y}-{m:02d}" for y in (2023, 2024, 2025, 2026) for m in range(1, 13)][:44]
DIMS = {"Products": ["All products", "Food", "Energy"], "Adjustments": ["Unadjusted", "Seasonally adjusted"]}

CHART = '''TABLE_ID = "99100001"
LIBRARY = "matplotlib"
STYLE = {"style": "ggplot"}

import matplotlib.pyplot as plt

CHART_TYPE = "multi_line"
TIME_MODE = "time_axis"


def select(df):
    keep = sorted(df["period_start"].unique())[-8:]
    return df[df["GEO"].eq("Canada") & df["Adjustments"].eq("Unadjusted") & df["Products"].isin(["Food", "Energy"])
              & df["period_start"].isin(keep)]


def draw(data):
    fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")
    for p, g in data.groupby("Products"):
        ax.plot(g["period_start"], g["VALUE"], label=p)
    ax.legend()
    return fig, {"title": "Prices", "x": "month", "y": "price", "unit": "thousands of dollars"}
'''


def test_runner_end_to_end(data_dir, tmp_path):
    tid = "99100001"
    make_table_zip(data_dir["raw"], tid, "Monthly", MONTHS, DIMS)
    ingest.ingest_table(tid, None, ingest.offline_download_info(tid, "https://example.invalid", None), force=True)
    write_json_atomic(schema.schema_path(tid), schema.build_schema(tid))
    chart = tmp_path / f"{tid}_1.py"
    chart.write_text(CHART)
    res = runner.run_chart(chart, tmp_path / "out", ["latest", "post_cutoff", "pre_cutoff"])
    assert res["ok"], res["errors"]
    latest = {ts: r["summary"]["latest_period"] for ts, r in res["test_sets"].items()}
    assert latest == {"latest": "2026-08", "post_cutoff": "2025-12", "pre_cutoff": "2024-12"}
    assert res["chart_spec"]["series"] == [{"Products": "Energy"}, {"Products": "Food"}]
    assert all(Path(r["png"]).exists() for r in res["test_sets"].values())

    chart.write_text(CHART.replace('isin(["Food", "Energy"])', 'isin(["Food", "Nope"])').replace("[-8:]", "[-3:]"))
    bad = runner.run_chart(chart, tmp_path / "out", ["latest"])
    assert not bad["ok"] and any("at least 6 periods" in e for e in bad["errors"])


def test_year_like_numbers_only_fail_in_comparisons():
    base = (FIXTURES / "14100017_1.py").read_text()
    ticks = base + "\nTICKS = [500, 1000, 2000, 5000]\nMONTHS = [pd.Timestamp(2000, m, 1).strftime('%b') for m in range(1, 13)]\n"
    iss = contract.check_source(ticks)
    assert iss.ok, iss.errors
    assert any("2000" in w for w in iss.warnings)
    window = base + "\ndef recent(df):\n    return df[df['period_start'].dt.year >= 2020]\n"
    assert any("in a comparison" in e for e in contract.check_source(window).errors)


def test_completeness_flags_listed_members_without_data_and_incomplete_grids():
    df = pd.DataFrame({
        "REF_DATE": "2025-01", "period_start": pd.Timestamp("2025-01-01"), "period_end": pd.Timestamp("2025-01-31"),
        "GEO": ["A", "A", "B", "C"], "Fuel": ["x", "y", "x", "x"], "UOM": "u", "SCALAR_FACTOR": "units", "VALUE": 1.0,
    })
    ok = df[df["GEO"].eq("A")]
    assert contract.check_completeness(df, ok, 'F = ["x", "y"]\n').ok
    (err,) = contract.check_completeness(df, df[df["GEO"].eq("B")], 'F = ["x", "y"]\n').errors
    assert "'y'" in err and "'GEO' members with complete data: ['A']" in err
    (err,) = contract.check_completeness(df, df[df["GEO"].isin(["A", "B"])], 'F = ["x", "y"]\n').errors
    assert "3 of 4 combinations" in err
