# Hand-written fixture (seaborn, bar at the latest period). Not shown to the generator.
TABLE_ID = '18100004'
LIBRARY = 'seaborn'
STYLE = {'style': 'whitegrid', 'palette': 'muted', 'context': 'notebook'}

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

CHART_TYPE = "bar"
TIME_MODE = "latest_period"
PROVINCES = ["Newfoundland and Labrador", "Prince Edward Island", "Nova Scotia", "New Brunswick", "Quebec",
             "Ontario", "Manitoba", "Saskatchewan", "Alberta", "British Columbia"]


def select(df):
    m = (df["GEO"].isin(PROVINCES) & df["Products and product groups"].eq("All-items")
         & df["period_start"].eq(df["period_start"].max()))
    return df[m].sort_values("VALUE", ascending=False)


def draw(data):
    fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")
    sns.barplot(data=data, y="GEO", x="VALUE", ax=ax, color=sns.color_palette()[0])
    period = data["period_start"].max().strftime("%B %Y")
    title = f"Consumer Price Index, all-items, by province, {period}"
    ax.set_title(title, fontsize=10)
    ax.set_xlabel("Index (2002=100)")
    ax.set_ylabel("")
    lo = data["VALUE"].min()
    ax.set_xlim(lo * 0.95, None)
    return fig, {"title": title, "x": "CPI (2002=100)", "y": "province", "unit": "index, 2002=100", "encoding": {"y": "GEO"}}
