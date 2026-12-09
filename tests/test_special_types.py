"""The special chart types: contract checks, shape rules and drawing helpers."""

import numpy as np
import pandas as pd
import pytest

from tempochart.charts import contract, runner
from tempochart.charts.helpers import kde, map_features, provinces, treemap_layout


# ----------------------------------------------------------------------------- contract


def _frame(n=24, geos=("Canada", "Ontario", "Quebec", "Alberta"), prods=("A", "B", "C")):
    rows = []
    for m in pd.date_range("2024-01-01", periods=n, freq="MS"):
        for g in geos:
            for p in prods:
                rows.append({"REF_DATE": m.strftime("%Y-%m"), "period_start": m, "period_end": m + pd.offsets.MonthEnd(0),
                             "GEO": g, "Prod": p, "UOM": "Percent" if p == "C" else "Persons", "SCALAR_FACTOR": "units",
                             "VALUE": float(len(rows))})
    return pd.DataFrame(rows)


def _errors(df, data, ctype, mode):
    return contract.check_selection(df, data, ctype, mode)[0].errors


def test_two_period_and_window_modes():
    df = _frame()
    one = df[df["Prod"].eq("A")]
    last = df["period_start"].max()
    two = one[one["period_start"].isin([last, last - pd.DateOffset(years=1)])]
    assert not _errors(df, two, "dumbbell", "two_period")
    assert any("two_period" in e for e in _errors(df, one, "dumbbell", "two_period"))
    assert not _errors(df, one, "ridgeline", "window")
    assert any("at least 24" in e for e in _errors(df, one[one["period_start"] > "2024-06-01"], "ridgeline", "window"))


def test_mixed_units_only_where_allowed():
    df = _frame()
    latest = df[df["period_start"].eq(df["period_start"].max())]
    assert not _errors(df, latest, "bubble", "latest_period")
    combo = df[df["GEO"].eq("Canada") & df["Prod"].isin(["A", "C"])]
    assert not _errors(df, combo, "combo", "time_axis")
    assert any("mixed units" in e for e in _errors(df, latest, "treemap", "latest_period"))


def test_type_shapes():
    df = _frame()
    latest = df[df["period_start"].eq(df["period_start"].max())]
    assert any("exactly 3 members" in e for e in _errors(df, latest[latest["Prod"].ne("C")], "bubble", "latest_period"))
    assert any("ten provinces" in e for e in _errors(df, latest[latest["Prod"].eq("A")], "map", "latest_period"))
    assert any("observations" in e for e in _errors(df, latest[latest["Prod"].eq("A")], "histogram", "latest_period"))
    assert any("exactly 1" in e for e in _errors(df, df[df["Prod"].eq("A")], "candlestick", "time_axis"))


def test_map_selection_passes():
    df = _frame(n=2, geos=("Canada", *contract.PROVINCES[:10]), prods=("A",))
    assert not _errors(df, df[df["period_start"].eq(df["period_start"].max())], "map", "latest_period")


def test_spec_keys_by_type():
    base = {"title": "t", "x": "x", "y": "y", "unit": "u"}
    assert contract.check_spec(base, "treemap").ok
    assert not contract.check_spec(base, "combo").ok
    assert not contract.check_spec({**base, "map_kind": "other"}, "map").ok
    assert contract.check_spec({**base, "block": 6}, "candlestick", 60).ok
    assert not contract.check_spec({**base, "block": 7}, "candlestick", 60).ok


def test_helpers_import_allowed_but_nothing_else():
    src = 'import matplotlib\nfrom tempochart.charts.helpers import kde\nfrom tempochart.charts.data import load_chart_input\n'
    errs = contract.check_source(src, library="matplotlib").errors
    assert any("charts.data" in e for e in errs) and not any("helpers" in e for e in errs)


def test_plotly_funnel_values_are_caught():
    import plotly.graph_objects as go

    assert not runner.plotly_value_labels(go.Figure(go.Funnel(y=["a"], x=[1]))).ok
    assert runner.plotly_value_labels(go.Figure(go.Funnel(y=["a"], x=[1], textinfo="none"))).ok
    assert not runner.plotly_value_labels(go.Figure(go.Treemap(labels=["a"], parents=[""], values=[1], textinfo="label+value"))).ok


def test_text_overlaps_and_flatten(tmp_path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image

    fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")
    ax.plot([0, 1], [0, 1])
    ax.set_title("Title")
    fig.savefig(tmp_path / "a.png")
    assert runner.text_overlaps(fig) == []
    ax.text(0.5, 0.5, "First label")
    ax.text(0.5, 0.5, "Second label")
    ax.text(2.0, 0.5, "far away")
    fig.set_layout_engine("none")
    fig.savefig(tmp_path / "a.png")
    errs = " | ".join(runner.text_overlaps(fig))
    assert "'First label' and 'Second label' overlap" in errs and "'far away' runs off" in errs
    plt.close("all")

    assert runner.scientific_labels(["1e+1", "2e5", "1e6"]) and not runner.scientific_labels(["10", "Home & e1 shop", "1.2M", "June"])
    p = tmp_path / "t.png"
    Image.new("RGBA", (4, 4), (255, 0, 0, 0)).save(p)
    runner.flatten_png(p)
    assert Image.open(p).convert("RGB").getpixel((0, 0)) == (255, 255, 255)


# ----------------------------------------------------------------------------- helpers


@pytest.mark.parametrize("values", [[5, 3, 2, 2, 1, 0.5], [1, 1, 1], [10, 0, 2], [1]])
def test_treemap_layout_areas_and_bounds(values):
    rects = treemap_layout(values, 0, 0, 10, 6)
    areas = np.array([w * h for *_, w, h in rects])
    assert np.allclose(areas, np.array(values) / sum(values) * 60)
    assert all(x >= -1e-9 and y >= -1e-9 and x + w <= 10 + 1e-6 and y + h <= 6 + 1e-6 for x, y, w, h in rects)


def test_kde_integrates_to_one():
    grid = np.linspace(-10, 10, 2001)
    assert abs(kde([0, 1, 2, 3], grid).sum() * (grid[1] - grid[0]) - 1) < 1e-3


def test_canada_shapes():
    assert [p["name"] for p in provinces()] == list(contract.PROVINCES)
    assert len(provinces(territories=False)) == 10
    feats = map_features({"Ontario": 1.5, "Quebec": "rose"})
    props = {f["properties"]["name"]: f["properties"] for f in feats}
    assert props["Ontario"]["value"] == 1.5 and props["Quebec"]["value"] == "rose" and "value" not in props["Yukon"]
