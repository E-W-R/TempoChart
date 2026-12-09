# Chart gallery: Histogram

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · **Histogram (9)** · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every histogram chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 14100017_8

`plotly` · [code](../../artifacts/charts/14100017_8.py) · [questions and answer code](../../artifacts/qa/14100017_8.json)

A histogram of Newfoundland and Labrador's monthly unemployment rate over the last 120 months, with the latest month's bin and value highlighted so readers can judge where it sits in a strongly seasonal distribution.

<img src="img/14100017_8.png" alt="14100017_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Over the last 120 months shown, ending at the most recent one, did more months fall in the bins to the left of the bin that holds the most recent value, or in the bins to the right of it? Answer "bins to the left" or "bins to the right". → **bins to the right**
2. *comparison · binary*: Based on the last 120 months shown, ending at the most recent one, does the tallest bar contain more months than all the bars to the left of the most recent value's bin combined? → **Yes**
3. *range · numeric*: For the last 120 months shown, ending at the most recent one, what is the difference in number of months between the tallest bar and the shortest visible bar (ignoring any empty bins)? → **19 months**
4. *ratio · numeric*: What percentage of the last 120 months shown, ending at the most recent one, is accounted for by the three tallest bars together? → **43.33 percent**
5. *rank · numeric*: Focusing on the bin that holds the most recent month's value, how many of the other bars are taller than its bar? → **1 bars**
6. *rank · multiple choice*: Over the last 120 months shown, ending at the most recent one, how many months fall in the third-tallest bar (counting bars of equal height separately)?<br>A) 15<br>B) 17<br>C) 19<br>D) 21 → **A) 15**
7. *not applicable · categorical*: What was the unemployment rate for women aged 15 and over in Newfoundland and Labrador in the most recent month shown? → **Not Applicable**
8. *negated · binary*: True or false: the bar for the bin that holds the most recent month's value does not reach half the height of the tallest bar. → **False**
9. *conditional · numeric*: Excluding the bin that holds the most recent month's value, what is the average number of months per bar across the remaining visible bars (ignoring any empty bins)? → **9.455 months**
10. *extreme of calculation · multiple choice*: Compare each bin with its immediate neighbour across the last 120 months shown, ending at the most recent one. What is the largest difference in number of months between two neighbouring bins?<br>A) 17<br>B) 21<br>C) 25<br>D) 29 → **A) 17**

</details>

---

### 14100065_6

`altair` · [code](../../artifacts/charts/14100065_6.py) · [questions and answer code](../../artifacts/qa/14100065_6.json)

The distribution of Newfoundland and Labrador's monthly temporary employment over the last 120 months, with the latest month marked so a reader can judge whether it is high, typical or low.

<img src="img/14100065_6.png" alt="14100065_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Ranking the bars by height, how many bars are strictly taller than the one that holds the most recent month's value?<br>A) None<br>B) 1 or 2<br>C) 3 or 4<br>D) 5 or more → **B) 1 or 2**
2. *extreme of calculation · numeric*: For the last 120 months shown, ending at the most recent one, take the difference in height between each pair of neighbouring bars. How many months is the largest such difference? → **18 months**
3. *not applicable · categorical*: What was the number of temporary employees with union coverage in Newfoundland and Labrador in the most recent month shown? → **Not Applicable**
4. *conditional · binary*: If the most recent month's value were changed by +15 thousand persons, with the bars left as drawn, would it fall within the range of a bar taller than the one it falls in now? → **No**
5. *negated · numeric*: Based on the last 120 months shown, up to the most recent one, how many of the bins along the horizontal axis (counting any empty ones) do not reach half the height of the tallest bar? → **4 bins**
6. *extreme of calculation · multiple choice*: Adding up the heights of every set of three side-by-side bars, what is the largest total number of months found in any such set over the last 120 months shown, ending at the most recent one?<br>A) 62<br>B) 70<br>C) 78<br>D) 86 → **C) 78**
7. *range · numeric*: Focusing on the bin that holds the most recent month's value and the bin or bins directly beside it, what is the difference between the highest and lowest number of months among them? → **20 months**
8. *comparison · binary*: True or false: the number of temporary employees in the most recent month shown was above 37 thousand. → **True**
9. *either or · categorical*: Leaving aside the bar that holds the most recent month's value, do more of the last 120 months shown fall in bars to the left of it or to the right of it? → **to the right of it**
10. *ratio · numeric*: The number of months in the tallest bar is how many times the number of months in the bar that holds the most recent month's value? → **1.074 times**

</details>

---

### 18100001_9

`matplotlib` · [code](../../artifacts/charts/18100001_9.py) · [questions and answer code](../../artifacts/qa/18100001_9.json)

Distribution of Vancouver's monthly regular gasoline prices over the last 120 months, with the latest month's bin and exact position marked so readers can judge how unusual the current price is.

<img src="img/18100001_9.png" alt="18100001_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · numeric*: For the whole window ending at the most recent month shown, compare each bin with the bin immediately next to it (an empty bin counts as zero). What is the largest difference in number of months between two neighbouring bins? → **9 months**
2. *rank · multiple choice*: If the bars covering the window up to the most recent month are put in order from tallest to shortest, how many months does the third bar in that order contain?<br>A) 8<br>B) 10<br>C) 12<br>D) 14 → **D) 14**
3. *range · numeric*: Focusing on the bars, over the window ending at the most recent month, that are at least half as tall as the tallest bar: how many cents per litre separate the lower edge of the leftmost such bar from the upper edge of the rightmost such bar? → **90 cents per litre**
4. *conditional · binary*: Suppose the latest month's price had been 20 cents per litre lower. With the bars left as drawn, would it lie in a bin holding more months than the bin that contains it now? → **No**
5. *conditional · numeric*: Considering only the bins that lie entirely to the left of the bin containing the most recent month's price, what is the average number of months per bin (counting any empty bin as zero)? → **9.455 months**
6. *not applicable · categorical*: What was the price of premium unleaded gasoline at Vancouver's self-service stations in the most recent month shown? → **Not Applicable**
7. *ratio · numeric*: Out of all the months shown, up to and including the most recent one, what percentage fall in the bin containing the latest month's price or in any bin to the right of it? → **13.33 percent**
8. *either or · categorical*: Within the bin that contains it, is the most recent month's price closer to the lower edge or the upper edge? → **the upper edge**
9. *negated · binary*: True or false: of the months shown, up to and including the most recent one, at least 73 are not in either of the two tallest bars. → **True**
10. *comparison · multiple choice*: About how many cents per litre higher is the most recent month's price than the lower edge of the leftmost bar?<br>A) 117<br>B) 122<br>C) 127<br>D) 132 → **A) 117**

</details>

---

### 18100004_5

`altair` · [code](../../artifacts/charts/18100004_5.py) · [questions and answer code](../../artifacts/qa/18100004_5.json)

A horizontal histogram of 80 province-by-component CPI indexes (8 major components in 10 provinces) in the latest month, so readers can find the most common index range, the spread since 2002, and how many pairs sit in the tails.

<img src="img/18100004_5.png" alt="18100004_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: What is the difference in the number of province–component pairs between the longest and the shortest bar shown in the chart? → **16 province–component pairs**
2. *not applicable · categorical*: What is the Shelter index for Ontario in the chart? → **Not Applicable**
3. *comparison · binary*: True or false: more province–component pairs fall in the bins above the 160 index mark than in the bins below it. → **True**
4. *rank · multiple choice*: With the bars ordered from longest to shortest, how many province–component pairs does the third-longest bar represent?<br>A) 11<br>B) 13<br>C) 15<br>D) 17 → **C) 15**
5. *range · numeric*: Consider only the bars that are at least half as long as the longest bar. How many index points separate the lower edge of the lowest-index one from the upper edge of the highest-index one? → **100 index points**
6. *extreme of calculation · multiple choice*: Each index level listed below is a boundary between two neighbouring bins in the chart. At which of them is the difference in count between the bin just below and the bin just above the largest (an empty bin counts as zero)?<br>A) 120<br>B) 160<br>C) 180<br>D) 220 → **D) 220**
7. *either or · categorical*: Adding up the counts on each side of the longest bar, which hold more province–component pairs: the lower-index bins or the higher-index bins? → **the lower-index bins**
8. *conditional · binary*: If the longest bar lost 9 province–component pairs and every other bar stayed the same, would it still be longer than the bar that is currently fourth-longest? → **No**
9. *ratio · numeric*: What percentage of all the province–component pairs in the chart do the three longest bars account for together? → **60 percent**
10. *negated · numeric*: How many province–component pairs belong to neither the two lowest-index bars nor the two highest-index bars shown in the chart? → **65 province–component pairs**

</details>

---

### 18100205_9

`plotly` · [code](../../artifacts/charts/18100205_9.py) · [questions and answer code](../../artifacts/qa/18100205_9.json)

A histogram of the land-only new housing price index across the 27 urban areas at the latest month, so questions can ask which bin is most common, how many areas sit above or below the base of 100, and how the tails look.

<img src="img/18100205_9.png" alt="18100205_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · numeric*: Leaving out the tallest bar and any empty bins, what is the average number of urban areas per bar among the remaining bars in the chart? → **3.2 urban areas**
2. *rank · multiple choice*: If the urban areas in the chart are ranked from the highest index to the lowest, which bin contains the area ranked eighth?<br>A) 90 to 100<br>B) 100 to 110<br>C) 110 to 120<br>D) 120 to 130 → **C) 110 to 120**
3. *extreme of calculation · numeric*: Moving across the chart one bin at a time and counting an empty bin as zero, what is the largest absolute difference in the number of urban areas between two neighbouring bins? → **9 urban areas**
4. *extreme of calculation · numeric*: Consider every set of three consecutive bins along the axis. How many urban areas does the fullest such set hold in total? → **22 urban areas**
5. *not applicable · categorical*: What is the most common bin of the house-only price index across the urban areas in the chart? → **Not Applicable**
6. *comparison · binary*: True or false: in the chart, more urban areas are in the bins to the right of 110 on the index axis than in the bins to the left of it. → **True**
7. *either or · categorical*: Which account for more of the urban areas in the chart: the two tallest bars combined or all the other bars combined? → **the two tallest bars combined**
8. *negated · binary*: Looking at every bin between the first and last tick marks of the index axis, is it true that none of them is empty? → **No**
9. *ratio · multiple choice*: Counting every bin on the axis, including any empty ones, what share of all the urban areas in the chart falls in the four rightmost bins?<br>A) Less than 15%<br>B) At least 15% but less than 25%<br>C) At least 25% but less than 40%<br>D) 40% or more → **B) At least 15% but less than 25%**
10. *range · numeric*: Focusing on the bars at least half as tall as the tallest bar (the tallest included), how many index points separate the left edge of the leftmost such bar from the right edge of the rightmost one? → **20 index points**

</details>

---

### 18100245_6

`matplotlib` · [code](../../artifacts/charts/18100245_6.py) · [questions and answer code](../../artifacts/qa/18100245_6.json)

Distribution of Canadian average retail prices across 25 foods sold by the kilogram in the latest month, so readers can ask where most products sit, how many are cheap, and how far the expensive tail reaches.

<img src="img/18100245_6.png" alt="18100245_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the average retail price per kilogram of beef striploin cuts in Ontario in the most recent month shown? → **Not Applicable**
2. *ratio · numeric*: What percentage of all the products in the chart fall in the two leftmost price bins combined? → **64 percent**
3. *comparison · binary*: True or false: more than 4 of the products in the chart lie in bins at or above 15 dollars per kilogram. → **True**
4. *either or · categorical*: Which accounts for more of the products in the chart: the tallest bar or all the other bars combined? → **all the other bars combined**
5. *range · numeric*: Focusing on the three leftmost price bins of the chart, how many products separate the fullest of them from the least full? → **6 products**
6. *extreme of calculation · numeric*: Comparing each price bin in the chart with the bin immediately to its right, what is the largest absolute difference in the number of products between two such neighbours? → **6 products**
7. *rank · multiple choice*: If the bars in the chart are lined up from tallest to shortest, how many products does the second bar in that line contain?<br>A) 4<br>B) 5<br>C) 6<br>D) 7 → **D) 7**
8. *rank · multiple choice*: Counting products from the most expensive downwards, in which price bin of the chart (dollars per kilogram) does the fifth-most-expensive product fall?<br>A) 15 to 20<br>B) 20 to 25<br>C) 25 to 30<br>D) 30 to 35 → **B) 20 to 25**
9. *negated · numeric*: Including any empty ones, how many of the price bins marked along the chart's horizontal axis do not reach half of the tallest bar's count? → **5 bins**
10. *conditional · binary*: If 3 products moved from the tallest bar in the chart into the rightmost bin, would the bar that is currently tallest still hold more products than the rightmost bin? → **Yes**

</details>

---

### 23100079_6

`seaborn` · [code](../../artifacts/charts/23100079_6.py) · [questions and answer code](../../artifacts/qa/23100079_6.json)

A histogram of monthly passenger-kilometres over the last 120 months, with the latest month's bin highlighted and its value marked, so readers can judge where current traffic sits in the decade's distribution.

<img src="img/23100079_6.png" alt="23100079_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · numeric*: How many bars are taller than the bar that contains the most recent month's value? → **3 bars**
2. *extreme of calculation · numeric*: Looking at the distribution of the last 120 months shown, up to the most recent one, what is the largest difference in number of months between two neighbouring bins (counting an empty bin as zero)? → **23 months**
3. *ratio · numeric*: What percentage of the last 120 months shown, up to the most recent one, lie in bins entirely to the left of the bin that holds the most recent month's value? → **80 percent**
4. *range · multiple choice*: Based on the last 120 months shown, ending at the most recent one, what is the difference in number of months between the tallest bar and the shortest bar that contains at least one month?<br>A) 29<br>B) 33<br>C) 37<br>D) 41 → **B) 33**
5. *extreme of calculation · numeric*: For each bar that contains at least one month, take the distance along the horizontal axis between the bar's midpoint and the most recent month's value. How large is the greatest of these distances, in billions of passenger-kilometres? → **19.77 billions of passenger-kilometres**
6. *either or · categorical*: Within the bin that holds it, is the most recent month's value closer to the lower edge or the upper edge? → **the lower edge**
7. *not applicable · categorical*: What was the number of available seat-kilometres, in billions, in the most recent month shown? → **Not Applicable**
8. *conditional · binary*: If the most recent month's passenger-kilometres were 5.0 billion lower, would that value lie in the range of a taller bar than the one it is in now (judging by the bars as drawn)? → **Yes**
9. *comparison · binary*: True or false: passenger-kilometres in the most recent month shown were above 18.3 billion. → **True**
10. *negated · multiple choice*: Of the last 120 months shown, up to the most recent one, how many fell neither in the bin that holds the most recent month's value nor in a bin directly next to it?<br>A) 55<br>B) 62<br>C) 69<br>D) 76 → **B) 62**

</details>

---

### 25100015_6

`matplotlib` · [code](../../artifacts/charts/25100015_6.py) · [questions and answer code](../../artifacts/qa/25100015_6.json)

The distribution of British Columbia's monthly hydroelectric generation over the last 96 months, with the latest month's value marked, so readers can ask whether that month is low, typical or high and how many months fall in each range.

<img src="img/25100015_6.png" alt="25100015_6" width="640">

<details>
<summary><b>Questions (9)</b></summary>

1. *extreme of calculation · numeric*: Across the window of months ending at the most recent one, compare each bar with the bar directly to its right. What is the largest difference in number of months, in either direction, between two such neighbouring bars? → **9 months**
2. *negated · binary*: True or false: the bar holding the latest month does not represent more than 20 of the months shown. → **True**
3. *not applicable · categorical*: What was British Columbia's wind power generation in the most recent month shown? → **Not Applicable**
4. *conditional · binary*: If the latest month's hydroelectric generation were changed by -1,170 thousand MWh, would its new value lie in the range of a bar that, as drawn, is taller than the bar currently holding the latest month? → **No**
5. *either or · categorical*: Relative to the bar holding the latest month, which contain more months in total: the bars to the left or the bars to the right? → **the bars to the left**
6. *ratio · numeric*: Taking the bar that holds the latest month together with any bar directly beside it, what percentage of all the months shown do these bars contain? → **44.79 percent**
7. *comparison · numeric*: How far below the highest value labelled on the horizontal axis does the dashed line for the latest month lie, in thousand MWh? → **1,081 thousand MWh**
8. *rank · multiple choice*: For the window of months ending at the most recent one, how many months does the second-tallest bar contain (if two bars tie for tallest, use their shared height)?<br>A) 18<br>B) 20<br>C) 22<br>D) 24 → **A) 18**
9. *range · numeric*: Counting any empty bin as zero, what is the difference in number of months between the tallest and the shortest bar in the distribution of months up to the most recent one? → **15 months**

</details>

---

### 33100163_7

`seaborn` · [code](../../artifacts/charts/33100163_7.py) · [questions and answer code](../../artifacts/qa/33100163_7.json)

A histogram of the U.K. pound's last 84 monthly average rates in Canadian dollars, with the latest month's rate and bin marked, so readers can judge where it now sits in its seven-year distribution.

<img src="img/33100163_7.png" alt="33100163_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: What percentage of the last 84 months shown fell in the bin that contains the most recent month's rate? → **19.05 percent**
2. *negated · numeric*: Over the last 84 months shown, ending at the most recent one, how many of the bins along the axis (counting any empty ones) did not reach half the count of the tallest bin? → **7 bins**
3. *not applicable · categorical*: What was the monthly average rate of the European euro, in Canadian dollars, in the most recent month shown? → **Not Applicable**
4. *either or · categorical*: Looking only at the bin that contains the most recent month's rate, is that rate closer to the bin's left edge or right edge? → **right edge**
5. *range · numeric*: Across the last 84 months shown, ending at the most recent one, what is the difference in number of months between the tallest bar and the shortest non-empty bar? → **31 months**
6. *conditional · binary*: If the most recent month's rate changed by -0.24 Canadian dollars, would it be higher than the left edge of the tallest bar (the leftmost such bar if tied)? → **No**
7. *extreme of calculation · multiple choice*: For the last 84 months shown, ending at the most recent one, take the difference in number of months between each pair of neighbouring bins. How large is the biggest such difference, in months?<br>A) 22<br>B) 25<br>C) 28<br>D) 31 → **B) 25**
8. *rank · numeric*: Counting from the tallest bar as 1, what rank does the bar containing the most recent month's rate hold by number of months, if its rank is one plus the number of strictly taller bars? → **2 rank**
9. *conditional · multiple choice*: Leaving out the tallest bar (the leftmost such bar if tied), what share of the remaining months in the 84-month window ending at the most recent month lies in bins to the left of that bar?<br>A) Less than 30%<br>B) At least 30% but less than 45%<br>C) At least 45% but less than 60%<br>D) 60% or more → **B) At least 30% but less than 45%**
10. *comparison · binary*: True or false: the U.K. pound's rate in the most recent month shown was above 1.92 Canadian dollars. → **False**

</details>
