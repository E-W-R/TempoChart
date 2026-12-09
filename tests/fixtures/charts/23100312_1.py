# Hand-written fixture (altair, heatmap). Not shown to the generator.
TABLE_ID = '23100312'
LIBRARY = 'altair'
STYLE = {'theme': 'urbaninstitute'}

import altair as alt
import pandas as pd

CHART_TYPE = "heatmap"
TIME_MODE = "time_axis"
SHORT = {
    "Halifax/Robert L Stanfield International, Nova Scotia": "Halifax",
    "Montréal/Pierre Elliott Trudeau International, Quebec": "Montréal",
    "Ottawa/Macdonald-Cartier International, Ontario": "Ottawa",
    "Toronto/Lester B Pearson International, Ontario": "Toronto",
    "Winnipeg/James Armstrong Richardson International, Manitoba": "Winnipeg",
    "Calgary International, Alberta": "Calgary",
    "Edmonton International, Alberta": "Edmonton",
    "Vancouver International, British Columbia": "Vancouver",
}


def select(df):
    keep = sorted(df["period_start"].unique())[-12:]
    return df[df["GEO"].isin(list(SHORT)) & df["Screened traffic"].eq("Total screened traffic") & df["period_start"].isin(keep)]


def draw(data):
    d = data.assign(airport=data["GEO"].map(SHORT), value_k=data["VALUE"] / 1000)
    title = "Screened traffic at Canada's largest airports (thousands)"
    chart = alt.Chart(d, title=title).mark_rect().encode(
        x=alt.X("yearmonth(period_start):O", title="Month", axis=alt.Axis(format="%b %y", labelAngle=-45)),
        y=alt.Y("airport:N", title=None, sort="-color"),
        color=alt.Color("value_k:Q", title="Thousands", scale=alt.Scale(scheme="viridis")),
    )
    return chart, {"title": title, "x": "month", "y": "airport", "unit": "thousands of screened passengers and non-passengers",
                   "encoding": {"y": "GEO", "color": "VALUE"}, "labels": SHORT}
