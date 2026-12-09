Horizontal or vertical bars on both sides of a zero line.

- `two_period`: the change (or percentage change) of each of 5–12 categories from an earlier period, usually the same month a year earlier, to the latest. Compute it in `draw`. Categories share one unit. Percentage changes suit categories of different sizes. For rates, use changes in percentage points.
- `latest_period`: two groups back to back (such as a population pyramid: men to the left, women to the right, by age group), both drawn from zero, with the axis labelled by absolute values on both sides.
- `time_axis`: the period-to-period or year-over-year change of one series over 6–36 periods, positive up and negative down. (For year-over-year change, `select` must include the extra 12 earlier periods, so show at most 24 changes.)
- Two colours, for positive and negative or for the two groups, with a legend, and a clear zero line. Limits computed from the data, with positive and negative sides on the same scale. Category labels must not collide with the bars: put them at the axis edge.
- The title or axis title says what the change is measured against.
