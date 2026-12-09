Three measures of the same categories (6–10 bubbles) at the latest period: x position, y position and bubble **area**.

- `select` varies exactly two dimensions: the category, and one dimension pinned to exactly three members that act as x, y and size (three statistics, three products, men / women / total, ...). Each axis has one unit. Pivot in `draw`.
- Choose measures that aren't near-copies of each other: rates, shares and prices spread out, whereas three totals of provinces line up on a diagonal with Ontario far away. If one category dwarfs the rest, leave it out (never mix a total such as Canada with its parts) or use a log axis with readable ticks.
- Scale area, not radius, to the value, with the smallest bubble still visible and the largest not hiding others (semi-transparent fill, thin edge). Draw large bubbles first.
- A **size legend** with 3 reference bubbles and their rounded values, so sizes can be read. Pick round reference values from `data` at run time.
- Identify bubbles so that nothing collides wherever the values land: bubbles cluster in some snapshots, and you can't see which. Use distinct colours with a legend (up to 9 categories), or very short codes (two letters, such as province abbreviations) centred on or just above each bubble, with the category spelled out in the title, subtitle or legend. Never write full names next to bubbles, and never rely on nudging. Record codes in `spec["labels"]`.
- spec: `"size"` says what the area shows, with its unit.
