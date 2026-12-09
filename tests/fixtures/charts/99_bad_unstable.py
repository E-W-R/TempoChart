TABLE_ID = '14100017'
LIBRARY = 'matplotlib'
STYLE = {'style': 'ggplot'}

import matplotlib.pyplot as plt

CHART_TYPE = "bar"
TIME_MODE = "latest_period"


def select(df):
    m = (df["Labour force characteristics"].eq("Unemployment rate") & df["Gender"].eq("Total - Gender")
         & df["Age group"].eq("15 to 24 years") & df["period_start"].eq(df["period_start"].max()) & df["GEO"].ne("Canada"))
    return df[m].nlargest(3, "VALUE")   # selects by value: series change between test sets


def draw(data):
    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    ax.bar(data["GEO"], data["VALUE"])
    return fig, {"title": "t", "x": "x", "y": "y", "unit": "percent"}
