TABLE_ID = '18100004'
LIBRARY = 'plotly'
STYLE = {'template': 'plotly'}

import matplotlib.pyplot as plt
import plotly.express as px

CHART_TYPE = "pie"
TIME_MODE = "latest_period"


def select(df):
    return df[df["REF_DATE"].eq("2026-10") & df["GEO"].eq("Canada")]


def draw(data):
    fig = px.pie(data, names="Products and product groups", values="VALUE")
    fig.update_traces(textinfo="percent+label")
    fig.write_image("x.png")
    return fig, {"title": "t", "x": "x", "y": "y", "unit": "u"}
