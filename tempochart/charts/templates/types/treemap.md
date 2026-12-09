Rectangles whose area is the value: 4–16 categories, or two levels (2–4 groups × 3–8 members).

- Members are siblings that form parts of something (never a parent together with its children), in one additive unit, all positive in every snapshot.
- Label each rectangle with its name, wrapped or shortened to fit (`spec["labels"]`). A rectangle too small for its name gets a short code or number-free abbreviation and a legend entry, so every category can be identified. Choose font size and wrapping from the rectangle's size at run time. Text contrasts with its fill and is never smaller than 10 px (plotly shrinks text to fit: shorten the label or use a code instead, and set `uniformtext` with `minsize=10, mode="show"`).
- Two levels: colour by group with a legend or group header, thicker borders between groups.
- Nothing else shows the magnitude, so questions are about shares of the whole and ratios: the title says what the total area represents and the period. Never write values or percentages.
- Merge nothing and drop nothing: everything `select` returns is drawn. Avoid selections where one member holds over 70% or where several would be slivers.
- plotly: `go.Treemap(labels=..., parents=..., values=..., branchvalues="total", textinfo="label", pathbar_visible=False)`. Other libraries: `treemap_layout(values, 0, 0, w, h)` from `tempochart.charts.helpers`, with w:h equal to the plot's aspect ratio, then draw the rectangles with hidden axes.
