# Chart gallery: Pie

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · **Pie (8)** · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every pie chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100108_1

`seaborn` · [code](../../artifacts/charts/10100108_1.py) · [questions and answer code](../../artifacts/qa/10100108_1.json)

A donut of the Bank of Canada's four main Canadian-dollar liabilities at the latest month-end. It shows how much of the balance sheet is bank notes and how much is settlement deposits, which raises ranking and share questions.

<img src="img/10100108_1.png" alt="10100108_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: the Deposits of Payments Canada members slice makes up more than 33% of the donut. → **False**
2. *ratio · numeric*: Government of Canada deposits are equal to what percentage of the Deposits of Payments Canada members in the chart? → **32.96 percent**
3. *range · numeric*: Measured as shares of the whole donut, how many percentage points separate the largest slice from the smallest? → **45.79 percentage points**
4. *not applicable · categorical*: What share of the donut belongs to securities sold under repurchase agreements? → **Not Applicable**
5. *conditional · multiple choice*: If the smallest slice were removed from the donut, approximately what share of the remaining three slices' total would Bank notes in circulation hold?<br>A) 50%<br>B) 56%<br>C) 62%<br>D) 68% → **B) 56%**
6. *extreme of calculation · categorical*: Which liability category's share of the donut is closest to exactly one quarter? → **Deposits of Payments Canada members**
7. *extreme of calculation · numeric*: With the four slices ordered from largest to smallest, consider the gap in share between each slice and the next one down. How big is the widest of these gaps, in percentage points of the donut? → **21.72 percentage points**
8. *rank · multiple choice*: Counting from the largest slice, which category ranks third in the chart?<br>A) Other Canadian-dollar deposits<br>B) Deposits of Payments Canada members<br>C) Bank notes in circulation<br>D) Government of Canada deposits → **D) Government of Canada deposits**
9. *either or · categorical*: Is the Government of Canada deposits slice closer in size to Deposits of Payments Canada members or to Other Canadian-dollar deposits? → **Other Canadian-dollar deposits**
10. *negated · binary*: Is it the case that no single category takes up at least half of the donut? → **No**

</details>

---

### 10100127_2

`plotly` · [code](../../artifacts/charts/10100127_2.py) · [questions and answer code](../../artifacts/qa/10100127_2.json)

Donut of the composition of Canada's reserves by asset type in the latest month, inviting questions on which asset dominates and how the shares rank.

<img src="img/10100127_2.png" alt="10100127_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: How many times as large as the Other currencies slice is the US dollars slice? → **1.899 times**
2. *comparison · binary*: True or false: Special drawing rights account for more than 15% of the reserves shown in the donut. → **True**
3. *rank · multiple choice*: Ordering the slices from largest to smallest, which one comes second in the chart?<br>A) US dollars<br>B) Other currencies<br>C) Special drawing rights<br>D) IMF reserve position<br>E) Other reserve assets → **B) Other currencies**
4. *either or · categorical*: Which of these two makes up a bigger part of the donut: IMF reserve position or Other reserve assets? → **IMF reserve position**
5. *range · numeric*: Focusing on Other currencies, Special drawing rights and IMF reserve position, how many percentage points separate the largest of these three shares of the donut from the smallest? → **22.98 percentage points**
6. *not applicable · categorical*: What percentage of the donut consists of reserves held in euros? → **Not Applicable**
7. *comparison · multiple choice*: Compared with the share held as Special drawing rights, by how many percentage points is the combined share of Other currencies and IMF reserve position higher (+) or lower (-)?<br>A) +11<br>B) +15<br>C) +19<br>D) +23 → **A) +11**
8. *extreme of calculation · categorical*: Which asset type has a share of the donut that differs least from exactly one-sixth of the whole? → **Special drawing rights**
9. *conditional · numeric*: If the US dollars slice were left out, what percentage of the remaining reserves in the chart would be Special drawing rights? → **37.64 percent**
10. *negated · binary*: Is it true that the US dollars slice does not cover more than half of the donut? → **Yes**

</details>

---

### 14100471_4

`plotly` · [code](../../artifacts/charts/14100471_4.py) · [questions and answer code](../../artifacts/qa/14100471_4.json)

A donut of employed immigrants in Canada by world region of birth at the latest month, showing how the five regions divide the immigrant workforce.

<img src="img/14100471_4.png" alt="14100471_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: How many times as large as the Europe slice is the Asia slice in the chart? → **3.793 times**
2. *comparison · binary*: True or false: Asia's share of the donut exceeds the combined share of the other four regions by more than 11 percentage points. → **True**
3. *rank · multiple choice*: Which region of birth has the third-largest slice in the chart?<br>A) Africa<br>B) Asia<br>C) Europe<br>D) Latin America<br>E) North America → **A) Africa**
4. *not applicable · categorical*: What share of the employed immigrants in the chart are Asian-born people working part-time? → **Not Applicable**
5. *extreme of calculation · multiple choice*: Measuring how far each region's share of the donut is from 12%, which region comes closest to that figure?<br>A) Asia<br>B) Europe<br>C) Africa<br>D) Latin America<br>E) North America → **C) Africa**
6. *conditional · numeric*: Excluding the Asia slice, what percentage of the remaining four regions' total does Africa account for? → **31.04 percent**
7. *range · numeric*: How many percentage points separate the largest and the smallest slices of the donut? → **55.84 percentage points**
8. *comparison · binary*: Does the Europe slice cover a larger share of employed immigrants than the Africa and North America slices put together? → **No**
9. *either or · categorical*: Based on the slice sizes, is the gap between Europe and Africa larger or smaller than the gap between Latin America and North America? → **smaller**
10. *negated · binary*: Is it true that neither the Africa slice nor the Latin America slice makes up more than 11% of the donut? → **No**

</details>

---

### 20100056_2

`plotly` · [code](../../artifacts/charts/20100056_2.py) · [questions and answer code](../../artifacts/qa/20100056_2.json)

Donut of eight retail subsectors' shares of Canadian seasonally adjusted sales in the latest month, inviting ranking and share-size questions.

<img src="img/20100056_2.png" alt="20100056_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: What percentage of the whole donut do the Food &amp; beverage and Health &amp; personal care slices take up together? → **28.34 percent**
2. *either or · categorical*: Looking at the chart, which had the larger share of sales: Gasoline &amp; fuel or Health &amp; personal care? → **Gasoline &amp; fuel**
3. *range · numeric*: How many percentage points separate the largest slice's share of the donut from the smallest slice's share? → **23.38 percentage points**
4. *conditional · multiple choice*: If the Motor vehicles &amp; parts slice were removed from the donut, about what percentage of the remaining sales would belong to Food &amp; beverage?<br>A) 23%<br>B) 26%<br>C) 29%<br>D) 32% → **B) 26%**
5. *not applicable · categorical*: What percentage of the donut belongs to the sporting goods, hobby, musical instrument, book and miscellaneous retailers subsector? → **Not Applicable**
6. *negated · binary*: True or false: neither Building &amp; garden nor Clothing, shoes &amp; jewellery made up more than 7% of the donut. → **True**
7. *rank · multiple choice*: Of all the subsectors in the donut, which one has the second-smallest slice?<br>A) Clothing, shoes &amp; jewellery<br>B) Health &amp; personal care<br>C) Building &amp; garden<br>D) Furniture &amp; electronics<br>E) Gasoline &amp; fuel → **C) Building &amp; garden**
8. *negated · numeric*: Based on the donut, what percentage of the sales shown did not come from the three largest subsectors? → **37.2 percent**
9. *comparison · binary*: Is the General merchandise slice larger than the Building &amp; garden and Clothing, shoes &amp; jewellery slices put together? → **Yes**
10. *extreme of calculation · categorical*: Among the other seven subsectors, which one's slice comes closest in size to exactly half of the Food &amp; beverage slice? → **Health &amp; personal care**

</details>

---

### 20100085_3

`altair` · [code](../../artifacts/charts/20100085_3.py) · [questions and answer code](../../artifacts/qa/20100085_3.json)

A donut of passenger car dollar sales in Canada by origin of manufacture at the latest month, so readers can rank the origins and estimate each one's share.

<img src="img/20100085_3.png" alt="20100085_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Which origin's share of dollar sales in the chart is furthest from an equal one-third split among the three origins? → **Japan**
2. *ratio · numeric*: How many times as large as the smallest slice is the largest slice in the chart? → **4.882 times**
3. *range · numeric*: Taking each slice as a percentage of the whole donut, how many percentage points separate the highest share from the lowest? → **41.67 percentage points**
4. *comparison · binary*: True or false: Other overseas countries accounted for more than 45% of the dollar sales shown in the chart. → **True**
5. *either or · categorical*: Is the North America slice in the chart closer in size to the slice for Japan or Other overseas countries? → **Other overseas countries**
6. *not applicable · categorical*: What was the number of new passenger cars made in Japan that were sold in Canada in the month shown? → **Not Applicable**
7. *ratio · multiple choice*: Based on the donut, about what percentage of the dollar sales came from Japan and Other overseas countries combined?<br>A) 63%<br>B) 69%<br>C) 75%<br>D) 81% → **A) 63%**
8. *conditional · numeric*: If the North America slice were removed from the chart, what percentage of the remaining dollar sales would Japan hold? → **17 percent**
9. *rank · multiple choice*: Ordering the origins by their share of dollar sales in the chart, which one takes the middle position?<br>A) Other overseas countries<br>B) North America<br>C) Japan → **B) North America**
10. *negated · binary*: Is it true that no origin in the chart holds more than 56% of the dollar sales? → **Yes**

</details>

---

### 23100312_1

`seaborn` · [code](../../artifacts/charts/23100312_1.py) · [questions and answer code](../../artifacts/qa/23100312_1.json)

A donut of how the latest month's screened passengers split across the eight largest airports, where questions can ask about Toronto's dominance or how the mid-sized hubs rank.

<img src="img/23100312_1.png" alt="23100312_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: What percentage of the donut do the four smallest slices take up together? → **17.28 percent**
2. *rank · multiple choice*: Counting up from the smallest slice in the chart, which airport comes second?<br>A) Edmonton<br>B) Ottawa<br>C) Winnipeg<br>D) Halifax → **D) Halifax**
3. *either or · categorical*: Based on the chart, which pair of airports has the larger combined share of screened passengers: Vancouver and Halifax, or Montréal Trudeau and Edmonton? → **Vancouver and Halifax**
4. *range · numeric*: How many percentage points separate the largest slice of the donut from the smallest one? → **31.84 percentage points**
5. *ratio · multiple choice*: In the chart, Calgary's slice is about how many times as large as Edmonton's?<br>A) 2.2 times<br>B) 2.6 times<br>C) 3.0 times<br>D) 3.4 times → **A) 2.2 times**
6. *conditional · binary*: If Calgary's passenger count rose by 66% from the level in the chart while the other airports stayed the same, would Calgary have more passengers than Vancouver? → **Yes**
7. *extreme of calculation · categorical*: Which airport's share in the chart is closest to exactly half of Toronto Pearson's share? → **Vancouver**
8. *negated · numeric*: How many of the airports in the chart did not reach one third of Montréal Trudeau's share of screened passengers? → **3 airports**
9. *comparison · binary*: True or false: Toronto Pearson's share of the screened passengers in the chart is more than 20 percentage points above Vancouver's. → **False**
10. *not applicable · categorical*: What percentage of Vancouver's screened passengers in the chart were transborder sector passengers? → **Not Applicable**

</details>

---

### 24100050_4

`seaborn` · [code](../../artifacts/charts/24100050_4.py) · [questions and answer code](../../artifacts/qa/24100050_4.json)

A donut of European visitors entering Canada in the latest month, split across four European sub-regions, shows which part of Europe sends the largest share.

<img src="img/24100050_4.png" alt="24100050_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · numeric*: Excluding the Western Europe slice, what percentage of the remaining visitors in the chart came from Northern Europe? → **69.84 percent**
2. *ratio · multiple choice*: About what percentage of the whole ring does the Western Europe slice make up?<br>A) 38%<br>B) 43%<br>C) 48%<br>D) 53% → **C) 48%**
3. *extreme of calculation · categorical*: Which sub-region's share of the ring is closest to exactly one quarter? → **Northern<br>Europe**
4. *conditional · binary*: If the number of visitors in the third-largest slice grew by 366% and the other slices' visitor numbers stayed the same, would it overtake the second-largest slice? → **Yes**
5. *negated · binary*: True or false: apart from the largest slice, no sub-region accounts for more than 43% of the visitors in the chart. → **True**
6. *comparison · numeric*: Comparing the Western Europe and Northern Europe slices, by how many percentage points do their shares of the ring differ? → **12.05 percentage points**
7. *either or · categorical*: Is the Western Europe slice larger or smaller than the Northern Europe and Southern Europe slices put together? → **larger**
8. *range · numeric*: How many percentage points separate the largest share from the smallest share among the four sub-regions in the chart? → **41.91 percentage points**
9. *rank · multiple choice*: Ordering the slices from largest to smallest, which sub-region comes third?<br>A) Central/Eastern Europe<br>B) Northern Europe<br>C) Southern Europe<br>D) Western Europe → **C) Southern Europe**
10. *not applicable · categorical*: What share of the visitors in the chart came from East Mediterranean Europe? → **Not Applicable**

</details>

---

### 25100015_1

`plotly` · [code](../../artifacts/charts/25100015_1.py) · [questions and answer code](../../artifacts/qa/25100015_1.json)

A donut of how the latest month's wind power generation splits among eight wind-producing provinces. It invites questions on which province leads and how the mid-sized shares rank.

<img src="img/25100015_1.png" alt="25100015_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What share of the donut belongs to British Columbia? → **Not Applicable**
2. *range · numeric*: How many percentage points separate the largest and smallest provincial shares of wind generation in the chart? → **36.17 percentage points**
3. *extreme of calculation · categorical*: Going through the slices from largest to smallest, which province's slice is bigger than the next one in order by the widest margin? → **Ontario**
4. *rank · multiple choice*: Counting from the largest slice, which province ranks fifth in wind power generation in the chart?<br>A) Manitoba<br>B) New Brunswick<br>C) Nova Scotia<br>D) Prince Edward Island<br>E) Saskatchewan → **C) Nova Scotia**
5. *either or · categorical*: Taken together, are the Nova Scotia, New Brunswick, Manitoba and Prince Edward Island slices larger or smaller than the Saskatchewan slice? → **larger**
6. *ratio · numeric*: Alberta's wind power generation in the chart is how many times that of Saskatchewan? → **7.208 times**
7. *comparison · binary*: True or false: Quebec's share of the donut differs from Saskatchewan's share by more than 16 percentage points. → **True**
8. *ratio · multiple choice*: Based on the donut, about what percentage of the eight provinces' combined wind generation comes from Ontario and Quebec together?<br>A) 48%<br>B) 53%<br>C) 58%<br>D) 63% → **A) 48%**
9. *negated · binary*: Is it true that Quebec is not one of the two largest slices in the chart? → **No**
10. *conditional · numeric*: If Quebec were left out of the chart, what percentage of the remaining provinces' wind generation would Ontario account for? → **30.16 percent**

</details>
