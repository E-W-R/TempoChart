Centred horizontal bars for 3–7 **nested** stages of one dimension, widest at the top.

- Each stage is a subset of the one before it (population > labour force > employed > employed full-time; all visitors > overseas visitors > visitors from Europe > from France). The hierarchy in the schema shows what is nested in what. Siblings aren't stages. The order is fixed by the nesting, not by value.
- Choose stages that shrink visibly. Two stages of nearly equal size, or a last stage that is a sliver, are hard to read.
- A symmetric value axis with ticks that show absolute sizes on both sides isn't natural for readers, so instead draw a value axis of the full **width**: gridlines or ticks from which a bar's width can be read. Put ticks at the symmetric positions −w/2 and +w/2 for 2–4 round widths w, plus 0 in the middle, each labelled with its full width w, and light gridlines from them up through the bars. Title the axis like "width of bar, thousands of persons". All ticks must be drawn and labelled.
- Stage names on the left or inside the bars. No values or percentages on the bars, and no conversion rates.
- Optionally (not in altair) fill the trapezoids between bars in a light tint.
- plotly: centred `go.Bar` (with `base = -value/2`) gives the axis control needed. `go.Funnel` writes values by default, so it needs `textinfo="none"` and a visible axis.
