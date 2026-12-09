The rank of 4–10 series over 6–24 periods: one line per series through its rank at each period.

- Compute ranks in `draw`: rank 1 is the highest value, at the top (inverted rank axis, integer ticks, title "rank (1 = highest)"). Ties share the better rank (`method="min"`).
- Choose series whose ranks really change: similar magnitudes and some movement. Ten provinces ranked by a total never cross, but ranked by a rate or price they do.
- One period per year, or the last 8–24 months. Every period needs all series.
- Thick smooth or straight lines with large markers at every period, and distinct colours. Label each series at the right end, next to its latest rank (and at the left end if there is room), instead of a legend where possible. If two series tie at the latest period, their labels must not overlap: stack them.
- All periods have x ticks, or a readable subset that always includes the latest.
- The reader sees only ranks, never values: the title says what is being ranked.
- Labels wrapped over several lines need clear line spacing (matplotlib and seaborn: `linespacing` at least 1.15) and room between rows: at most two lines, or shorten them.
