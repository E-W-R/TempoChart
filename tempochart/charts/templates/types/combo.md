Bars and a line over time, each with its **own value axis** (left and right).

- `select` returns exactly two series over 6–36 periods (12–24 read best). Prefer two related measures with different units (employment and a rate, units sold and dollars, passengers and load factor). If the table has only one unit, use two related series of very different magnitude.
- The bars are the quantity (axis from zero), the line is the rate, price or index (its axis may be zoomed, with limits computed from the data). Draw the line on top, with markers.
- Both axes have titles with their units, and it must be obvious which mark belongs to which axis: colour each axis's title and tick labels like its marks, and add a legend. Gridlines for one axis only. Choose the limits so that the line doesn't hide the bars' tops more than necessary.
- matplotlib and seaborn: `ax.twinx()`. Seaborn draws categorical bars at positions 0..n-1, so plot the line against the same positions. plotly: `make_subplots(specs=[[{"secondary_y": True}]])`. altair: `alt.layer(bars, line).resolve_scale(y="independent")`, with `orient="right"` on the line's axis.
- spec: `"y"` / `"unit"` describe the left axis, `"y2"` / `"unit2"` the right one.
