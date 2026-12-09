# Hand-written fixture (plotly, donut at the latest period). Not shown to the generator.
TABLE_ID = '14100017'
LIBRARY = 'plotly'
STYLE = {'template': 'simple_white'}

import pandas as pd
import plotly.graph_objects as go

CHART_TYPE = "pie"
TIME_MODE = "latest_period"
AGES = ["15 to 24 years", "25 to 54 years", "55 years and over"]


def select(df):
    m = (df["GEO"].eq("Canada") & df["Labour force characteristics"].eq("Employment") & df["Gender"].eq("Total - Gender")
         & df["Age group"].isin(AGES) & df["period_start"].eq(df["period_start"].max()))
    return df[m]


def draw(data):
    period = data["period_start"].max().strftime("%B %Y")
    title = f"Employment in Canada by age group, {period}"
    fig = go.Figure(go.Pie(labels=data["Age group"], values=data["VALUE"], hole=0.45, textinfo="label", sort=False))
    fig.update_layout(title=title, showlegend=True)
    return fig, {"title": title, "x": "age group", "y": "share of employment", "unit": "share of employed persons",
                 "encoding": {"theta": "VALUE", "color": "Age group"}}
