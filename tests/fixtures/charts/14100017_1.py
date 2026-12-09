# Hand-written fixture (matplotlib, multi_line). Not shown to the generator.
TABLE_ID = '14100017'
LIBRARY = 'matplotlib'
STYLE = {'style': 'bmh'}

import matplotlib.pyplot as plt
import pandas as pd

CHART_TYPE = "multi_line"
TIME_MODE = "time_axis"
PROVINCES = ["Quebec", "Ontario", "Alberta", "British Columbia", "Nova Scotia"]


def select(df: pd.DataFrame) -> pd.DataFrame:
    keep = sorted(df["period_start"].unique())[-12:]
    m = (
        df["GEO"].isin(PROVINCES)
        & df["Labour force characteristics"].eq("Unemployment rate")
        & df["Gender"].eq("Total - Gender")
        & df["Age group"].eq("15 years and over")
        & df["period_start"].isin(keep)
    )
    return df[m]


def draw(data: pd.DataFrame):
    wide = data.pivot(index="period_start", columns="GEO", values="VALUE")
    fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")
    for geo in PROVINCES:
        ax.plot(wide.index, wide[geo], marker="o", ms=3, label=geo)
        ax.annotate(geo, (wide.index[-1], wide[geo].iloc[-1]), xytext=(4, 0), textcoords="offset points", fontsize=7, va="center")
    ax.xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%b\n%Y"))
    ax.set_ylabel("Unemployment rate (%)")
    title = "Unemployment rate, selected provinces (15+, not seasonally adjusted)"
    ax.set_title(title, fontsize=10)
    ax.legend(fontsize=7, loc="upper left")
    return fig, {"title": title, "x": "month", "y": "unemployment rate", "unit": "percent", "encoding": {"color": "GEO"}}
