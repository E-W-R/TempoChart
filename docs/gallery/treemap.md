# Chart gallery: Treemap

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · **Treemap (8)** · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every treemap chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100108_5

`seaborn` · [code](../../artifacts/charts/10100108_5.py) · [questions and answer code](../../artifacts/qa/10100108_5.json)

A treemap of the Bank of Canada's latest month-end bond holdings, with Government of Canada bonds by remaining term alongside real return, provincial and mortgage bonds. Shares and size ratios shift as holdings mature, so the latest month supports ranking, share and ratio questions.

<img src="img/10100108_5.png" alt="10100108_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Is the combined area of the two shorter-term rectangles (GoC bonds, 3 years and under, plus GoC bonds, over 3 to 5 years) larger or smaller than the combined area of GoC bonds, 5 to 10 years, plus GoC bonds, over 10 years? → **larger**
2. *ratio · numeric*: The rectangle for GoC bonds, over 10 years, is how many times as large as the rectangle for GoC bonds, over 3 to 5 years? → **1.156 times**
3. *negated · binary*: True or false: GoC bonds, 5 to 10 years, do not make up more than 8% of the total area of the treemap. → **True**
4. *conditional · numeric*: Leaving out the largest rectangle in the chart, what percentage of the remaining area does the second-largest rectangle take up? → **42.25 percent**
5. *not applicable · categorical*: What percentage of the treemap's total area is taken up by Government of Canada Treasury Bills? → **Not Applicable**
6. *range · numeric*: Focusing on the four GoC bond rectangles, how many percentage points of the treemap's total area separate the largest of them from the smallest? → **26.33 percentage points**
7. *comparison · binary*: Does the rectangle for GoC bonds, 3 years and under, cover a larger area than GoC bonds, over 3 to 5 years, and GoC bonds, 5 to 10 years, put together? → **No**
8. *extreme of calculation · multiple choice*: When the five largest rectangles in the chart are ordered from largest to smallest, between which neighbouring positions is the drop in area the greatest?<br>A) Largest to second-largest<br>B) Second-largest to third-largest<br>C) Third-largest to fourth-largest<br>D) Fourth-largest to fifth-largest → **C) Third-largest to fourth-largest**
9. *not applicable · categorical*: What was the average yield on the provincial bonds held at the month-end shown in the chart? → **Not Applicable**
10. *rank · multiple choice*: Approximately what percentage of the treemap's total area belongs to the third-largest rectangle?<br>A) 11%<br>B) 15%<br>C) 19%<br>D) 23% → **D) 23%**

</details>

---

### 10100127_6

`plotly` · [code](../../artifacts/charts/10100127_6.py) · [questions and answer code](../../artifacts/qa/10100127_6.json)

A treemap of Canada's foreign-currency and IMF-related reserve assets in the latest month, with US dollar holdings emphasised, so readers can judge shares of the whole and ratios between holdings.

<img src="img/10100127_6.png" alt="10100127_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · multiple choice*: Which rectangle's share of the whole treemap is closest to exactly one quarter?<br>A) US dollars<br>B) Other foreign currencies<br>C) Special drawing rights<br>D) IMF → **B) Other foreign currencies**
2. *negated · binary*: True or false: the Other foreign currencies rectangle does not take up more than 19% of the treemap's total area. → **False**
3. *not applicable · categorical*: What percentage of the whole treemap is made up of euro holdings? → **Not Applicable**
4. *rank · multiple choice*: Ranking the rectangles by area, approximately what share of the whole does the second-largest one hold?<br>A) 22%<br>B) 27%<br>C) 32%<br>D) 37% → **B) 27%**
5. *range · numeric*: How many percentage points separate the largest and smallest rectangles' shares of the whole? → **47.42 percentage points**
6. *either or · categorical*: Which covers the greater area in the chart: Other foreign currencies, or Special drawing rights and IMF combined? → **Other foreign currencies**
7. *conditional · numeric*: If the US dollars holding shrank by 20% while the other three holdings stayed the same, what percentage of the new whole would US dollars make up? → **45.17 percent**
8. *ratio · numeric*: Judging by area, the US dollars holding is how many times the Special drawing rights holding? → **2.639 times**
9. *either or · categorical*: Taken together, is the share of the whole held by the two largest rectangles above or below 87%? → **below**
10. *comparison · binary*: Does the US dollars rectangle cover more area than Other foreign currencies and Special drawing rights put together? → **Yes**

</details>

---

### 14100125_5

`matplotlib` · [code](../../artifacts/charts/14100125_5.py) · [questions and answer code](../../artifacts/qa/14100125_5.json)

A two-level treemap of people without work who left or lost a job in the previous year, by gender and detailed reason; the latest month invites questions on each reason's share of the whole and on ratios between men and women.

<img src="img/14100125_5.png" alt="14100125_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · numeric*: Leaving out the largest rectangle in the Men+ group, what percentage of the remaining Men+ area does that group's second-largest rectangle take up? → **37.55 percent**
2. *range · numeric*: Expressing each reason's rectangle in the Women+ group as a percentage of the total Women+ area, how many percentage points separate the largest share from the smallest? → **40.09 percentage points**
3. *negated · binary*: True or false: no single reason takes up more than 58% of the Men+ area in the chart. → **True**
4. *either or · categorical*: For which group is the Temporary layoff rectangle larger in area: Men+ or Women+? → **Men+**
5. *extreme of calculation · categorical*: Comparing each reason's rectangle in the Men+ group with the same reason's rectangle in the Women+ group, which reason shows the biggest absolute difference in area? → **Permanent layoff**
6. *not applicable · categorical*: What percentage of the Women+ area is taken up by the "Have not worked in last year" rectangle? → **Not Applicable**
7. *ratio · numeric*: Based on the rectangle areas, the Permanent layoff value for Men+ is how many times the Permanent layoff value for Women+? → **1.369 times**
8. *comparison · binary*: Does the Men+ group as a whole cover more than 49% of the treemap's total area? → **Yes**
9. *comparison · multiple choice*: Within the Women+ group, how does the area of the Going to school rectangle compare with the areas of the Dissatisfied and Retired rectangles?<br>A) Larger than both<br>B) Between them<br>C) Smaller than both → **A) Larger than both**
10. *rank · multiple choice*: Ranking the Women+ rectangles from largest to smallest, what share of the total Women+ area belongs to the one in third place?<br>A) 16%<br>B) 19%<br>C) 22%<br>D) 25% → **A) 16%**

</details>

---

### 20100056_6

`plotly` · [code](../../artifacts/charts/20100056_6.py) · [questions and answer code](../../artifacts/qa/20100056_6.json)

A two-level treemap of Canada's latest-month unadjusted sales for 12 specialized store types in four columns (auto, food and drink, fashion, home), so readers can judge shares, ratios and rankings within and across groups.

<img src="img/20100056_6.png" alt="20100056_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · multiple choice*: For each of the four groups in the chart, divide the area of its largest rectangle by the area of its second-largest rectangle. Which group has the lowest result?<br>A) Auto<br>B) Food &amp; drink<br>C) Fashion<br>D) Home → **D) Home**
2. *rank · categorical*: Which store type has the fourth-largest rectangle among the 12 shown in the chart? → **Electronics &amp; appliances**
3. *range · numeric*: Focusing on the four groups' shares of the chart's total area, how many percentage points separate the largest group from the smallest? → **4.372 percentage points**
4. *ratio · numeric*: What percentage of the Auto group's sales is accounted for by Used car dealers? → **40.48 percent**
5. *negated · binary*: True or false: apart from Clothing &amp; accessories, no store type in the chart accounts for more than 17% of the combined sales of the 12 store types. → **True**
6. *comparison · binary*: Is the Beer, wine &amp; liquor rectangle larger than the Convenience &amp; vending and Specialty food rectangles put together? → **Yes**
7. *either or · categorical*: Which of these two store types had the higher sales according to the chart: Specialty food or Furniture? → **Furniture**
8. *not applicable · categorical*: What percentage of the Electronics &amp; appliances sales in the chart came from e-commerce? → **Not Applicable**
9. *ratio · multiple choice*: Based on the rectangle areas, Clothing &amp; accessories sales are about how many times Beer, wine &amp; liquor sales?<br>A) 1.02 times<br>B) 1.27 times<br>C) 1.52 times<br>D) 1.77 times → **C) 1.52 times**
10. *conditional · numeric*: If the largest of the four groups were left out of the chart, what percentage of the remaining three groups' combined sales would belong to the smallest group? → **30.58 percent**

</details>

---

### 20100085_8

`plotly` · [code](../../artifacts/charts/20100085_8.py) · [questions and answer code](../../artifacts/qa/20100085_8.json)

A treemap splits the latest month's dollar sales of new trucks across eight provinces, so readers can rank provincial markets and judge their shares and ratios.

<img src="img/20100085_8.png" alt="20100085_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: Alberta's rectangle is not larger than 68% of the size of Quebec's rectangle. → **True**
2. *ratio · numeric*: What percentage of the treemap's total area belongs to Quebec? → **24.55 percent**
3. *either or · categorical*: Taken together, are the Alberta and B.C. and Territories rectangles larger or smaller than 82% of Ontario's rectangle? → **smaller**
4. *not applicable · categorical*: What percentage of the treemap's total area is taken up by Newfoundland and Labrador? → **Not Applicable**
5. *rank · multiple choice*: Ordering the rectangles from largest to smallest, which province comes fifth?<br>A) New Brunswick<br>B) Saskatchewan<br>C) Nova Scotia<br>D) Manitoba → **B) Saskatchewan**
6. *ratio · multiple choice*: Judging by area, Quebec's new truck sales are about how many times those of B.C. and Territories?<br>A) 1.46 times<br>B) 1.81 times<br>C) 2.16 times<br>D) 2.51 times → **C) 2.16 times**
7. *range · numeric*: Expressed as shares of the total area, how many percentage points separate the largest rectangle from the smallest one? → **35.7 percentage points**
8. *conditional · numeric*: If Ontario were left out of the chart, what percentage of the remaining provinces' combined sales would Alberta hold? → **23.58 percent**
9. *comparison · binary*: Does Ontario's share of the total area exceed Quebec's share by more than 8 percentage points? → **Yes**
10. *extreme of calculation · categorical*: Compared with the average size of all the rectangles in the chart, which province's rectangle comes closest to that average? → **B.C. and Territories**

</details>

---

### 23100312_5

`seaborn` · [code](../../artifacts/charts/23100312_5.py) · [questions and answer code](../../artifacts/qa/23100312_5.json)

A two-level treemap of the latest month's screened passengers by sector and airport (Toronto, Vancouver, Montréal, Calgary), so questions can ask about each airport's share of a sector, each sector's share of the whole, and how tiles rank.

<img src="img/23100312_5.png" alt="23100312_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: In the chart, the Other international tile for Montréal is how many times the size of the Transborder (U.S.) tile for Montréal? → **1.631 times**
2. *conditional · multiple choice*: Leaving out all of Toronto's tiles, about what percentage of the remaining area in the chart is Domestic?<br>A) 29%<br>B) 38%<br>C) 47%<br>D) 56% → **C) 47%**
3. *not applicable · categorical*: What percentage of the Domestic sector's area is taken up by Edmonton's tile? → **Not Applicable**
4. *extreme of calculation · categorical*: Suppose each airport's largest tile is divided by that same airport's smallest tile across the three sectors. Which airport has the lowest resulting ratio, meaning the most even split between sectors? → **Toronto**
5. *rank · multiple choice*: Among the Transborder (U.S.) tiles only, which airport ranks third from the largest?<br>A) Toronto<br>B) Vancouver<br>C) Montréal<br>D) Calgary → **C) Montréal**
6. *comparison · binary*: True or false: the Domestic tile for Vancouver is more than 62% as large as the Domestic tile for Toronto. → **True**
7. *either or · categorical*: Which tile covers more area in the chart: Calgary's Domestic tile or Montréal's Other international tile? → **Calgary's Domestic tile**
8. *negated · binary*: Adding Vancouver's tiles across the three sectors, is it true that they do not reach 29% of the chart's total area? → **Yes**
9. *range · numeric*: Focusing on the Other international sector, how many percentage points separate the largest and smallest airport tiles when each is expressed as a share of that sector? → **43.93 percentage points**
10. *range · numeric*: Based on the total area of each sector, what is the difference in percentage points between the largest and the smallest sector's share of the whole chart? → **14.13 percentage points**

</details>

---

### 25100015_8

`altair` · [code](../../artifacts/charts/25100015_8.py) · [questions and answer code](../../artifacts/qa/25100015_8.json)

A treemap of the latest month's total electricity generation across nine provinces, coloured by region, inviting questions on each province's share, ranking and ratios to others.

<img src="img/25100015_8.png" alt="25100015_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Which province has the fifth-largest rectangle in the chart?<br>A) Alberta<br>B) British Columbia<br>C) Manitoba<br>D) Newfoundland and Labrador<br>E) Saskatchewan → **C) Manitoba**
2. *extreme of calculation · multiple choice*: For each region, consider the share of the region's total area taken by its largest province. In which region is that share the highest?<br>A) Western<br>B) Central<br>C) Atlantic → **C) Atlantic**
3. *either or · categorical*: Compared with the rectangles of Alberta and British Columbia put together, is Ontario's rectangle larger or smaller? → **larger**
4. *range · numeric*: Focusing on the Western region, how many percentage points separate its largest and smallest provinces, with each measured as a share of the whole treemap? → **10.38 percentage points**
5. *negated · numeric*: How many of the provinces shown do not reach one quarter of the area of Quebec's rectangle? → **5 provinces**
6. *comparison · binary*: True or false: the Central provinces' combined share of the total area exceeds the Western provinces' combined share by more than 12 percentage points. → **True**
7. *ratio · numeric*: Quebec's rectangle is how many times as large as Alberta's? → **1.793 times**
8. *conditional · binary*: If Alberta's generation rose by 68% while every other province stayed the same, would its rectangle become larger than Ontario's? → **No**
9. *not applicable · categorical*: What percentage of the total area is taken up by Prince Edward Island? → **Not Applicable**
10. *either or · categorical*: Which covers more of the treemap: the Atlantic provinces combined or British Columbia alone? → **British Columbia alone**

</details>

---

### 36100639_9

`seaborn` · [code](../../artifacts/charts/36100639_9.py) · [questions and answer code](../../artifacts/qa/36100639_9.json)

A treemap of six non-overlapping types of household credit in the latest month, for questions about each type's share of the total area, their ranking and the ratios between them.

<img src="img/36100639_9.png" alt="36100639_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What percentage of the treemap's total area belongs to "Residential mortgages"? → **Not Applicable**
2. *ratio · numeric*: The area of the "Credit cards" rectangle is how many times the area of the "Lines of credit excluding home equity" rectangle? → **1.54 times**
3. *negated · binary*: True or false: apart from the largest rectangle itself, no rectangle in the chart reaches 56% of the largest rectangle's area. → **False**
4. *either or · categorical*: Which covers more of the chart's area: the second-largest type or the three smallest types combined? → **the three smallest types combined**
5. *conditional · multiple choice*: If the largest rectangle were left out, about what percentage of the remaining area would the second-largest rectangle take up?<br>A) 23%<br>B) 30%<br>C) 37%<br>D) 44% → **B) 30%**
6. *range · numeric*: Expressing each rectangle as a percentage of the total area, how many percentage points separate the largest share from the smallest? → **23.99 percentage points**
7. *rank · multiple choice*: Among the six types of credit shown, which one has the fourth-largest area?<br>A) Credit cards<br>B) Lines of credit excluding home equity<br>C) Other personal loans<br>D) Personal loans<br>E) Unincorporated business → **B) Lines of credit excluding home equity**
8. *either or · categorical*: Judging by the difference in area, is the "Credit cards" rectangle closer in size to the largest rectangle or the smallest rectangle in the chart? → **the largest rectangle**
9. *comparison · binary*: Taken together, do "Unincorporated business" and "Other personal loans" cover an area greater than 100% of the "Personal loans" rectangle's area? → **No**
10. *extreme of calculation · numeric*: Suppose the six rectangles are lined up from largest to smallest and each one's area is divided by the area of the next one down. What is the largest of these ratios? → **1.649 times**

</details>
