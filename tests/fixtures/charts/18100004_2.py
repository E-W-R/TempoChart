TABLE_ID = "18100004"
LIBRARY = "plotly"
STYLE = {"template": "simple_white"}

import pandas as pd
import plotly.graph_objects as go

CHART_TYPE = "multi_line"
TIME_MODE = "time_axis"

GEOS = ["Canada", "Ontario", "Quebec", "Alberta", "British Columbia"]


def select(df):
    periods = pd.Index(sorted(df["period_start"].unique()))
    sel = df[df["GEO"].isin(GEOS) & df["Products and product groups"].eq("All-items")]
    full = sel.groupby("period_start").size().reindex(periods, fill_value=0).eq(len(GEOS))
    gaps = (~full).to_numpy().nonzero()[0]
    since = periods[gaps[-1] + 1:] if len(gaps) else periods
    return sel[sel["period_start"].isin(since)]


def draw(data):
    fig = go.Figure()
    for geo in GEOS:
        g = data[data["GEO"].eq(geo)]
        fig.add_trace(go.Scatter(x=g["period_start"], y=g["VALUE"], name=geo, mode="lines",
                                 line=dict(width=2.6 if geo == "Canada" else 1.3)))
    first, last = data["period_start"].min(), data["period_start"].max()
    title = f"Consumer Price Index, all-items, {first:%Y}–{last:%Y}"
    fig.update_layout(title=dict(text=title + "<br><sub>2002=100, not seasonally adjusted</sub>"),
                      legend=dict(orientation="h", y=-0.15), margin=dict(l=60, r=20, t=70, b=40))
    fig.update_yaxes(title_text="Index (2002=100)", tickformat=",")
    fig.update_xaxes(dtick="M120", tickformat="%Y")
    return fig, {"title": title, "x": "month", "y": "consumer price index", "unit": "index, 2002=100",
                 "encoding": {"color": "GEO"}}
