Overlapping density curves (joy plot), one row per category, 4–10 categories on one shared value axis.

- `window` mode: each curve is the distribution of one series' monthly values over the last 36–240 periods, ending at the latest. Series share one unit and have comparable levels and spreads; avoid series that only climb (their density says little) and sets where one category's level is far from the others.
- Densities: `kde(values, grid)` from `tempochart.charts.helpers`, on one shared grid that extends a little beyond the data. If the values can't be negative, start the grid and the axis at 0 or above. Scale all curves by the **same** factor, or each to its own peak (say which). Overlap adjacent rows moderately (each peak at most ~1.8 row heights), with filled translucent curves and a visible outline, drawn from the back (top) to the front (bottom).
- **Mark each series' latest value** on its own row: a short vertical tick or a dot on the row's baseline, in a contrasting colour, named in a legend ("latest month"). A median tick in another style is welcome, also in the legend.
- Category names at the left of each baseline. The value axis has ticks, light vertical gridlines and the unit. No density axis.
- Say the window's length in the title or subtitle ("last 120 months").
- altair: build one long frame (category, x, lower, upper) and draw `mark_area` with `y` and `y2` and no stack, layered per category from back to front. plotly: one `go.Scatter` per row, filled down to its baseline trace. matplotlib and seaborn: `fill_between` with rising `zorder`.
- Labels wrapped over several lines need clear line spacing (matplotlib and seaborn: `linespacing` at least 1.15) and room between rows: at most two lines, or shorten them.
