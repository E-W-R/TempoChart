Box and whisker: one box per category (3–12 boxes), each summarising many observations.

- `window`: each box summarises one series' monthly values over the last 24–120 periods, ending at the latest. Series are comparable in level (same unit, similar magnitude), and preferably fluctuate rather than climb steadily. A single series is fine if the boxes are the 12 calendar months (seasonality over 10+ years, 120–240 periods).
- `latest_period`: each box summarises many members (8–40) of a second dimension at the latest period, such as the spread across industries for each province.
- In `window` mode, **mark the latest period's value** of each series with a distinct marker on its box, named in the legend ("latest month"). With calendar-month boxes, mark only the latest month's value.
- Standard boxes: median line, quartiles (linear interpolation, numpy's default), whiskers to the furthest observation within 1.5 × IQR, points beyond them drawn as outliers. Every library must give the same boxes. Plotly: compute the five numbers with numpy and pass them (`q1`, `median`, `q3`, `lowerfence`, `upperfence`), adding the outliers as a scatter trace. Altair: compute them in pandas too, and draw rules, bars and ticks. Don't draw means or notches.
- Say in a subtitle or axis title what a box shows ("each box: last 60 months").
- Choose value-axis limits that use the space. Sort boxes in a natural or fixed order.
