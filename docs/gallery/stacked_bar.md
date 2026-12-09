# Chart gallery: Stacked bar

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · **Stacked bar (9)** · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every stacked bar chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100108_4

`matplotlib` · [code](../../artifacts/charts/10100108_4.py) · [questions and answer code](../../artifacts/qa/10100108_4.json)

Stacked bars of four major asset groups, taken in the same month each year over up to 15 years. They show how the mix of Treasury bills, bonds, repo lending and other assets has shifted up to the latest month.

<img src="img/10100108_4.png" alt="10100108_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · numeric*: Leaving out the most recent year itself, how many of the years shown have a full stacked bar that is not taller than the most recent year's bar? → **8 years**
2. *not applicable · categorical*: What was the value of Canada mortgage bonds held by the Bank of Canada in the most recent year shown? → **Not Applicable**
3. *trend · multiple choice*: By about how many billions of dollars did the combined height of the four stacked segments change from the previous year shown to the most recent year?<br>A) -20<br>B) -5<br>C) +10<br>D) +25 → **B) -5**
4. *ratio · numeric*: The full height of the most recent year's bar is what percentage of the height of the tallest bar in the chart? → **39.92 percent**
5. *range · numeric*: Focusing on the last 5 years shown, what is the difference between the highest and lowest values of Government of Canada bonds, in billions of dollars? → **234.7 billions of dollars**
6. *comparison · binary*: True or false: Government of Canada bonds were more than 66 billion dollars higher in the most recent year shown than in the first year shown. → **True**
7. *conditional · binary*: If Government of Canada bonds fell by 10% from their most recent value, would they be below their average across all the years shown, including the most recent one? → **Yes**
8. *extreme of calculation · categorical*: Of the three segments stacked above Government of Canada bonds, which one changed the most in dollar terms, up or down, between the previous year shown and the most recent year? → **Securities purchased under resale agreements**
9. *rank · multiple choice*: Within the most recent year's bar, which segment is the second largest?<br>A) Government of Canada bonds<br>B) Treasury bills<br>C) Securities purchased under resale agreements<br>D) All other assets → **C) Securities purchased under resale agreements**
10. *either or · categorical*: Did everything other than Government of Canada bonds make up a larger share of the whole bar in the most recent year or the previous year? → **the most recent year**

</details>

---

### 14100021_4

`altair` · [code](../../artifacts/charts/14100021_4.py) · [questions and answer code](../../artifacts/qa/14100021_4.json)

Employed students aged 15 to 24 in Canada over the last 16 school months, split into full-time and part-time jobs, so the latest month's total and its mix can be compared with earlier months.

<img src="img/14100021_4.png" alt="14100021_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: the number of students with full-time jobs was above 91 thousand in the most recent month shown. → **True**
2. *trend · multiple choice*: Looking at the total height of the bars, by how many thousands did the number of employed students change from the same month a year earlier to the most recent month shown?<br>A) -158<br>B) -118<br>C) -78<br>D) -38 → **B) -118**
3. *trend · numeric*: Over the last 8 months shown, ending with the most recent one, in how many months was the part-time segment larger than in the bar immediately before it? → **4 months**
4. *ratio · numeric*: What percentage of all employed students in the most recent month shown held full-time jobs? → **10.42 percent**
5. *rank · categorical*: Among the last 6 months shown, up to and including the most recent one, which month ranks second-highest for part-time student employment? → **2026-03**
6. *not applicable · categorical*: What was the number of unemployed students aged 15 to 24 in Canada in the most recent month shown? → **Not Applicable**
7. *either or · categorical*: Based on total bar heights across all the months shown, is the most recent month's number of employed students closer to the highest total or the lowest total? → **the lowest total**
8. *extreme of calculation · multiple choice*: Compare the full-time share of each month's total bar. In which of these months did full-time jobs make up the largest share of student employment?<br>A) The most recent month shown<br>B) The month shown just before the most recent one<br>C) The same month a year before the most recent one<br>D) The first month shown → **B) The month shown just before the most recent one**
9. *negated · binary*: Is it true that none of the three months shown just before the most recent month had a larger full-time segment than the most recent month? → **No**
10. *range · numeric*: Focusing on the last 8 months shown, ending with the most recent one, how far apart are the highest and lowest totals of employed students (full-time and part-time combined)? → **81 thousands of persons**

</details>

---

### 14100036_3

`matplotlib` · [code](../../artifacts/charts/14100036_3.py) · [questions and answer code](../../artifacts/qa/14100036_3.json)

Stacked bars of Canadian employment by weekly hours worked over the last 24 months. Holiday and summer months move workers between the hour bands, so the latest month's mix is worth comparing.

<img src="img/14100036_3.png" alt="14100036_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Within the most recent month's bar, what is the difference, in millions of persons, between the largest and the smallest hours-worked segments? → **3.176 millions of persons**
2. *ratio · numeric*: What percentage of all employed persons in the most recent month's bar worked exactly 40 h? → **22.45 percent**
3. *extreme of calculation · categorical*: Comparing the most recent month shown with the previous month, which hours-worked band gained the most employed persons? → **40 h**
4. *comparison · binary*: True or false: in the most recent month shown, the 35–39 h and 40 h segments together represented more than 7.1 million employed persons. → **True**
5. *negated · numeric*: How many of the eight hours-worked bands did not reach one-tenth of the total height of the most recent month's bar? → **4 bands**
6. *either or · categorical*: Looking at the upper part of the most recent month's bar, which segment is larger: 41–49 h or 50+ h? → **41–49 h**
7. *conditional · binary*: If the largest segment of the most recent month's bar lost 0.8 million persons, with every other segment unchanged, would it still be larger than the 15–29 h segment? → **Yes**
8. *trend · multiple choice*: How does the 0 h segment in the most recent month shown compare with its own average over the last 12 months shown (including the most recent)?<br>A) More than 20% above the average<br>B) Within 20% of the average<br>C) More than 20% below the average → **B) Within 20% of the average**
9. *rank · multiple choice*: Counting from the largest of the eight segments, where does the 30–34 h segment rank in the most recent month's bar?<br>A) First or second<br>B) Third or fourth<br>C) Fifth or sixth<br>D) Seventh or eighth → **B) Third or fourth**
10. *not applicable · categorical*: What was the number of self-employed persons working 50+ h in the most recent month shown? → **Not Applicable**

</details>

---

### 14100058_4

`altair` · [code](../../artifacts/charts/14100058_4.py) · [questions and answer code](../../artifacts/qa/14100058_4.json)

For the latest month, this splits unemployed Canadians in three age groups into men and women, which supports questions on group size and on each gender's share within an age group.

<img src="img/14100058_4.png" alt="14100058_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · categorical*: Counting Men+ and Women+ together, which age group ranks second by number of unemployed persons in the chart? → **45 years and over**
2. *extreme of calculation · multiple choice*: For which age group do Women+ make up the largest share of the bar?<br>A) 15 to 24 years<br>B) 25 to 44 years<br>C) 45 years and over → **C) 45 years and over**
3. *rank · numeric*: Looking at all six coloured segments individually, how many thousand persons does the third-largest segment represent? → **231.2 thousands of persons**
4. *ratio · numeric*: Of all the unemployed persons shown across the three bars, what percentage are in the 15 to 24 years group? → **27.44 percent**
5. *not applicable · categorical*: What was the number of unemployed Women+ aged 55 to 64 years in the month shown? → **Not Applicable**
6. *either or · categorical*: Based on segment length, which group had more unemployed persons: Men+ aged 45 years and over or Women+ aged 25 to 44 years? → **Women+ aged 25 to 44 years**
7. *range · multiple choice*: Approximately how many thousand persons separate the longest full bar from the shortest full bar?<br>A) 97<br>B) 137<br>C) 177<br>D) 217 → **C) 177**
8. *comparison · binary*: True or false: there were more than 214 thousand unemployed Women+ aged 45 years and over in the month shown. → **False**
9. *conditional · binary*: If the number of unemployed Women+ aged 15 to 24 years rose by 42 thousand while the number of Men+ in that age group stayed the same, would Women+ outnumber Men+ in that bar? → **Yes**
10. *negated · numeric*: How many of the six age-and-gender segments do not reach the average size of all six segments? → **3 segments**

</details>

---

### 14100125_3

`altair` · [code](../../artifacts/charts/14100125_3.py) · [questions and answer code](../../artifacts/qa/14100125_3.json)

Monthly stacked reasons why people now outside the labour force left their job in the past two years. The seasonal swings in going to school and retirement change the mix in the latest month.

<img src="img/14100125_3.png" alt="14100125_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: in the most recent month shown, the Dissatisfied segment did not reach 24% of the size of the Retired segment. → **True**
2. *conditional · numeric*: Leaving out the largest segment of the most recent month's bar, what is the average size of the remaining segments, in thousands of persons? → **109.2 thousands of persons**
3. *rank · multiple choice*: Counting from the largest segment, where does Going to school rank among the reasons in the most recent month's bar?<br>A) First<br>B) Second<br>C) Third<br>D) Fourth or lower → **A) First**
4. *trend · numeric*: Focusing on the full height of the stacked bars, by how many thousand persons did the total change, in absolute terms, from the previous month to the most recent month shown? → **9 thousands of persons**
5. *comparison · binary*: Is the Personal or family segment larger in the most recent month shown than it was in the same month a year earlier? → **No**
6. *extreme of calculation · categorical*: Which reason's segment changed the most, in either direction and measured in thousands of persons, between the previous month and the most recent month shown? → **Going to school**
7. *ratio · numeric*: What percentage of the most recent month's whole bar do the Retired and Going to school segments make up together? → **72.34 percent**
8. *not applicable · categorical*: What was the number of persons, in thousands, in the Permanent layoff category in the most recent month shown? → **Not Applicable**
9. *trend · multiple choice*: Based on total bar heights, by about what percentage did the most recent month differ from the average of the last 12 months shown (the most recent month included)?<br>A) +5%<br>B) +13%<br>C) +21%<br>D) +29% → **A) +5%**
10. *either or · categorical*: Looking at every month from the first shown to the most recent, is the total height of the most recent bar closer to that of the tallest bar or the shortest bar? → **the tallest bar**

</details>

---

### 14100471_1

`matplotlib` · [code](../../artifacts/charts/14100471_1.py) · [questions and answer code](../../artifacts/qa/14100471_1.json)

Full-time and part-time employment of landed immigrants stacked for six regions at the latest month and sorted by total, so readers can rank regions and compare the part-time portions.

<img src="img/14100471_1.png" alt="14100471_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · multiple choice*: Of the four regions listed below, which has the largest part-time share of its total employment of landed immigrants?<br>A) Quebec<br>B) Ontario<br>C) Alberta<br>D) British Columbia → **D) British Columbia**
2. *range · numeric*: Looking only at the full-time segments, how many thousands of persons separate the longest segment from the shortest one across the six regions in the chart? → **2,358 thousands of persons**
3. *ratio · numeric*: Based on the full length of each bar, what percentage of the six regions' combined employment of landed immigrants is in Alberta? → **13.18 percent**
4. *either or · categorical*: Which region has the longer part-time segment in the chart: Quebec or British Columbia? → **British Columbia**
5. *conditional · binary*: If total employment of landed immigrants in Alberta were 59 thousand higher than the chart shows, with Quebec unchanged, would Alberta's bar be longer than Quebec's? → **No**
6. *comparison · binary*: Counting full-time and part-time together, does Ontario have more employed landed immigrants than Quebec, Alberta and British Columbia combined? → **Yes**
7. *not applicable · categorical*: What is the number of unemployed landed immigrants in Quebec, in thousands of persons, in the chart? → **Not Applicable**
8. *either or · categorical*: With the bars ordered by total length, which is larger: the gap between the second- and third-longest bars or the gap between the third- and fourth-longest bars? → **the gap between the third- and fourth-longest bars**
9. *rank · multiple choice*: What is the total employment, in thousands of persons, of the region whose bar ranks third from the top in length?<br>A) 585<br>B) 695<br>C) 805<br>D) 915 → **D) 915**
10. *negated · numeric*: How many of the six regions do not have part-time employment above the average part-time employment of all six regions in the chart? → **4 regions**

</details>

---

### 16100011_3

`matplotlib` · [code](../../artifacts/charts/16100011_3.py) · [questions and answer code](../../artifacts/qa/16100011_3.json)

Horizontal stacked bars split each large CMA's latest-month sales into durable and non-durable goods, inviting questions on which city leans most on each type and how totals rank.

<img src="img/16100011_3.png" alt="16100011_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Ranking the cities by the share of their own total sales that comes from durable goods, which one has the second-highest share?<br>A) Toronto<br>B) Montréal<br>C) Vancouver<br>D) Calgary<br>E) Edmonton → **D) Calgary**
2. *not applicable · categorical*: What were Hamilton's sales of non-durable goods in the chart? → **Not Applicable**
3. *comparison · binary*: True or false: Montréal's total sales (both segments together) exceeded Edmonton's total sales by more than 4.4 billion dollars. → **False**
4. *either or · categorical*: Focusing on the Montréal bar, which made up the larger part: durable goods or non-durable goods? → **durable goods**
5. *extreme of calculation · categorical*: For which city is the absolute gap, in dollars, between durable goods and non-durable goods sales the smallest? → **Vancouver**
6. *ratio · numeric*: What percentage of the five cities' combined sales, counting both types of goods, came from Toronto? → **37.02 percent**
7. *conditional · numeric*: Excluding Toronto, what is the average value of durable goods sales across the remaining four cities? → **2.385 billions of dollars**
8. *range · multiple choice*: Across the five cities, how far apart are the largest and the smallest non-durable goods segments, in billions of dollars?<br>A) 5.1<br>B) 5.6<br>C) 6.1<br>D) 6.6 → **A) 5.1**
9. *negated · binary*: True or false: Vancouver's durable goods sales did not exceed the durable goods sales of Edmonton and Calgary combined. → **True**
10. *conditional · numeric*: If Edmonton's non-durable goods sales rose by 25% while its durable goods sales stayed the same, what would Edmonton's total sales be? → **7.247 billions of dollars**

</details>

---

### 20100056_3

`matplotlib` · [code](../../artifacts/charts/20100056_3.py) · [questions and answer code](../../artifacts/qa/20100056_3.json)

Stacked monthly bars of the three motor vehicle and parts components in Canada over the last 24 months, showing how the latest month's total and mix compare with earlier months.

<img src="img/20100056_3.png" alt="20100056_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Counting from the tallest, where does the most recent month's full bar rank among the last 12 months shown (including the most recent)?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th<br>D) 10th to 12th → **A) 1st to 3rd**
2. *trend · numeric*: Over the last 12 months shown, up to and including the most recent one, in how many months was the full stacked bar taller than in the month before? → **8 months**
3. *ratio · numeric*: Focusing on the two upper segments of the most recent month's bar, what is the ratio of sales by Other motor vehicle dealers to sales of Parts, accessories &amp; tires? → **0.8735 times**
4. *trend · binary*: True or false: sales by Automobile dealers in the most recent month shown differed by more than 6%, upward or downward, from the same month a year earlier. → **True**
5. *extreme of calculation · categorical*: Over the last 12 months shown, ending with the most recent, in which month did total sales of the three components change the most, up or down, compared with the month before? → **2026-01**
6. *comparison · multiple choice*: In the most recent month shown, by about how many billions of dollars did sales by Automobile dealers exceed those of the other two components combined?<br>A) 9<br>B) 11<br>C) 13<br>D) 15 → **D) 15**
7. *negated · binary*: Is it true that, in the most recent month shown, the combined sales of Other motor vehicle dealers and Parts, accessories &amp; tires did not reach 13% of sales by Automobile dealers? → **No**
8. *conditional · binary*: If sales by Automobile dealers fell by 5% from their most recent level while the other two components stayed the same, would the resulting full bar be shorter than every bar currently shown? → **No**
9. *either or · categorical*: Considering all the months shown, is the height of the most recent month's full bar closer to that of the tallest bar or the shortest bar? → **the tallest bar**
10. *range · numeric*: Over the last 12 months shown, including the most recent, what is the difference between the highest and lowest monthly sales by Automobile dealers? → **1.238 billions of dollars**

</details>

---

### 20100085_1

`matplotlib` · [code](../../artifacts/charts/20100085_1.py) · [questions and answer code](../../artifacts/qa/20100085_1.json)

A 100% stacked horizontal bar of zero-emission versus other new vehicles sold in each province and Canada in the latest month, so readers can compare and rank provincial ZEV shares.

<img src="img/20100085_1.png" alt="20100085_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What percentage of new trucks sold in Ontario were zero-emission in the month shown? → **Not Applicable**
2. *conditional · binary*: If Ontario's zero-emission share were 21 percentage points higher than the chart shows, would it exceed the zero-emission share of B.C. &amp; Territories? → **Yes**
3. *rank · numeric*: Counting Canada as one of the bars, what is the third-highest zero-emission share in the chart? → **15.79 percent**
4. *comparison · binary*: True or false: New Brunswick had a higher zero-emission share of new motor vehicle sales than Manitoba in the month shown. → **False**
5. *either or · categorical*: Focusing on the zero-emission segments, is the share for B.C. &amp; Territories closer to that of Quebec or Canada? → **Quebec**
6. *range · multiple choice*: About how many percentage points separate the highest and lowest zero-emission shares in the chart?<br>A) 25<br>B) 27<br>C) 29<br>D) 31 → **A) 25**
7. *ratio · numeric*: Quebec's zero-emission share is how many times as large as Ontario's zero-emission share in the chart? → **2.025 times**
8. *negated · numeric*: Leaving Canada itself aside, how many of the bars do not reach even half of Canada's zero-emission share? → **4 bars**
9. *either or · categorical*: Take the point halfway between the highest and the lowest zero-emission shares in the chart: is Canada's zero-emission share above the midpoint or below the midpoint? → **above the midpoint**
10. *extreme of calculation · multiple choice*: Which of these has the zero-emission share with the smallest percentage-point gap, in either direction, from Canada's?<br>A) Ontario<br>B) Quebec<br>C) B.C. &amp; Territories<br>D) Prince Edward Island<br>E) Manitoba → **A) Ontario**

</details>
