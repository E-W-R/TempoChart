TABLE_ID = '14100017'
LIBRARY = 'seaborn'
STYLE = {'style': 'ticks', 'palette': 'deep', 'context': 'paper'}

import matplotlib.pyplot as plt
import seaborn as sns

CHART_TYPE = "line"
TIME_MODE = "time_axis"


def select(df):
    keep = sorted(df["period_start"].unique())[-4:]
    return df[df["GEO"].eq("Canada") & df["Labour force characteristics"].isin(["Employment", "Unemployment rate"])
              & df["period_start"].isin(keep)]


def draw(data):
    fig, ax = plt.subplots()
    sns.lineplot(data=data, x="period_start", y="VALUE", ax=ax)
    return fig, {"title": "t", "x": "x", "y": "y", "unit": "u"}
