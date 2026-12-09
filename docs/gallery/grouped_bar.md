# Chart gallery: Grouped bar

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · **Grouped bar (8)** · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every grouped bar chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100132_2

`seaborn` · [code](../../artifacts/charts/10100132_2.py) · [questions and answer code](../../artifacts/qa/10100132_2.json)

A grouped bar chart of the metals, agriculture and forestry indexes over the last six months. Readers can compare the newest month's bars across groups and against the earlier months.

<img src="img/10100132_2.png" alt="10100132_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: What is the difference between the tallest and the shortest bar in the most recent month shown? → **719.7 index points**
2. *rank · multiple choice*: Counting from the highest, where does the most recent month's Forestry bar rank among the six Forestry bars shown?<br>A) First or second<br>B) Third or fourth<br>C) Fifth or sixth → **C) Fifth or sixth**
3. *extreme of calculation · categorical*: Which index had the largest percentage change, whether up or down, from the first month shown to the most recent one? → **Metals and Minerals**
4. *conditional · binary*: Take the Agriculture and Forestry bars in the most recent month shown. If the shorter of the two rose by 44%, would it be taller than the other one is now? → **Yes**
5. *either or · categorical*: Considering the six months shown up to the most recent one, is the most recent Agriculture index closer to its highest value or its lowest value? → **its lowest value**
6. *comparison · multiple choice*: About how many index points separated the Metals and Minerals bar from the Forestry bar in the most recent month shown?<br>A) 460<br>B) 530<br>C) 600<br>D) 670 → **C) 600**
7. *trend · numeric*: Following the Metals and Minerals bars and the Forestry bars from the first month shown to the most recent one, how many month-to-month increases were there in total across the two indexes? → **2 increases**
8. *negated · binary*: Is it true that none of the three indexes was lower in the most recent month shown than in the previous month? → **No**
9. *not applicable · categorical*: What was the value of the Fish index in the most recent month shown? → **Not Applicable**
10. *ratio · numeric*: If the three bars for the most recent month shown were added together, what percentage of their sum would the Forestry bar make up? → **24.79 percent**

</details>

---

### 14100017_4

`plotly` · [code](../../artifacts/charts/14100017_4.py) · [questions and answer code](../../artifacts/qa/14100017_4.json)

This chart compares the employment rate of men and women aged 25 to 54 in each province in the latest month. Readers can compare the gender gap across provinces and see which provinces lead.

<img src="img/14100017_4.png" alt="14100017_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: none of the provinces in the chart has a Women+ employment rate below 78%. → **True**
2. *conditional · categorical*: Considering only the provinces whose Men+ employment rate is above the average of the ten Men+ bars, which one has the lowest Women+ employment rate? → **Alberta**
3. *rank · multiple choice*: Among the four provinces listed below, which has the second-highest Men+ employment rate in the chart?<br>A) Quebec<br>B) Ontario<br>C) Alberta<br>D) British Columbia → **A) Quebec**
4. *range · numeric*: Looking only at the Men+ bars, how many percentage points separate the province with the highest employment rate from the province with the lowest? → **7.7 percentage points**
5. *not applicable · categorical*: What is the labour force participation rate of women aged 25 to 54 in Manitoba in the chart? → **Not Applicable**
6. *conditional · binary*: If the Women+ employment rate in Newfoundland and Labrador were 4 percentage points higher than the chart shows, would it exceed the Men+ rate in Alberta? → **No**
7. *ratio · multiple choice*: In Saskatchewan, the Women+ employment rate is about what percentage of the Men+ employment rate in the chart?<br>A) 84%<br>B) 88%<br>C) 92%<br>D) 96% → **C) 92%**
8. *either or · categorical*: Which province has the wider gap between its Men+ and Women+ bars in the chart: Ontario or British Columbia? → **Ontario**
9. *extreme of calculation · numeric*: Measure the difference between the Men+ and Women+ employment rates within each province: how large, in percentage points, is the biggest such difference in the chart? → **9.5 percentage points**
10. *comparison · numeric*: By how many percentage points do the Women+ employment rates of Quebec and New Brunswick differ in the chart? → **3.4 percentage points**

</details>

---

### 14100036_1

`altair` · [code](../../artifacts/charts/14100036_1.py) · [questions and answer code](../../artifacts/qa/14100036_1.json)

Average weekly hours actually worked by men and women in each province at the latest month. The gender gap and the provincial ranking shift from month to month.

<img src="img/14100036_1.png" alt="14100036_1" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · numeric*: Looking only at the Women+ bars in the chart, how many of the other provinces rank above Manitoba, with strictly higher average weekly hours? → **7 provinces**
2. *not applicable · categorical*: What was the average number of hours per week worked by self-employed Men+ in Alberta in the month shown? → **Not Applicable**
3. *ratio · numeric*: In Saskatchewan, the Women+ average weekly hours are what percentage of the Men+ average in the month shown? → **79.02 percent**
4. *ratio · multiple choice*: Relative to the Women+ bar, the Men+ bar for Alberta is longer by a percentage closest to which of these?<br>A) 24%<br>B) 28%<br>C) 32% → **B) 28%**
5. *negated · binary*: True or false: in the month shown, no province has a Women+ average above 33 hours per week. → **True**
6. *comparison · binary*: Is the Women+ bar for Newfoundland and Labrador longer than the Men+ bar for Quebec? → **No**
7. *range · multiple choice*: Taking all the bars in the chart together, Men+ and Women+ alike, which option is closest to the difference between the longest and the shortest bar?<br>A) 5 hours<br>B) 7 hours<br>C) 9 hours → **C) 9 hours**
8. *extreme of calculation · categorical*: Which province has the lowest Women+ average hours as a percentage of its Men+ average hours in the chart? → **Alberta**
9. *conditional · numeric*: Among the provinces whose Men+ value is above the simple average of the ten Men+ bars, how many also have a Women+ value above the simple average of the ten Women+ bars? → **2 provinces**
10. *either or · categorical*: Is the simple average of the ten Women+ bars in the chart closer to the longest Women+ bar or the shortest Women+ bar? → **the shortest Women+ bar**

</details>

---

### 14100065_2

`altair` · [code](../../artifacts/charts/14100065_2.py) · [questions and answer code](../../artifacts/qa/14100065_2.json)

Compares average hourly wages of men and women across three age groups in Canada in the latest month, which brings out the gender gap by age.

<img src="img/14100065_2.png" alt="14100065_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Ranking all six bars in the chart from tallest to shortest, approximately what average hourly wage does the third-tallest bar show?<br>A) &#36;38<br>B) &#36;40<br>C) &#36;42<br>D) &#36;44 → **A) &#36;38**
2. *range · numeric*: Focusing on the Women+ bars only, how many dollars per hour separate the highest-paid age group from the lowest-paid one? → **16.56 dollars per hour**
3. *comparison · binary*: True or false: among those aged 25 to 54 years, the Men+ average hourly wage exceeds the Women+ average by more than &#36;6. → **False**
4. *negated · numeric*: How many of the six bars in the chart are not above &#36;22 per hour? → **1 bars**
5. *conditional · binary*: If the average hourly wage of Women+ aged 55 years and over rose by 14% while that of Men+ in the same age group stayed as shown, would the Women+ wage be the higher of the two? → **No**
6. *not applicable · categorical*: What is the median hourly wage of Women+ aged 25 to 54 years in the chart? → **Not Applicable**
7. *ratio · numeric*: The average hourly wage of Women+ aged 15 to 24 years is what percentage of that of Men+ aged 25 to 54 years? → **51.5 percent**
8. *range · multiple choice*: Considering every bar in the chart, about how large is the difference in average hourly wage between the tallest bar and the shortest bar?<br>A) &#36;15<br>B) &#36;17<br>C) &#36;19<br>D) &#36;21 → **D) &#36;21**
9. *extreme of calculation · categorical*: Which age group has the highest ratio of the Men+ average hourly wage to the Women+ average hourly wage? → **55 years and over**
10. *either or · categorical*: Based on the chart, for which gender is the absolute difference in average hourly wage between the 25 to 54 years group and the 55 years and over group larger: Men+ or Women+? → **Women+**

</details>

---

### 18100001_2

`altair` · [code](../../artifacts/charts/18100001_2.py) · [questions and answer code](../../artifacts/qa/18100001_2.json)

Regular gasoline versus diesel pump prices in six major cities in the latest month, inviting questions on which city is dearest and where diesel exceeds gasoline.

<img src="img/18100001_2.png" alt="18100001_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Focusing on the Diesel bars only, how many cents per litre separate the dearest city from the cheapest one in the chart? → **61.6 cents per litre**
2. *comparison · binary*: True or false: the Diesel price in Toronto is higher than 245 cents per litre. → **True**
3. *either or · categorical*: Which city has the wider gap, in either direction, between its Regular gasoline and Diesel prices: Halifax or Winnipeg? → **Halifax**
4. *extreme of calculation · numeric*: Take the absolute difference between the Regular gasoline and Diesel prices within each city: how large is the biggest of these six differences? → **100.8 cents per litre**
5. *rank · multiple choice*: What is the third-highest Regular gasoline price among the cities in the chart, in cents per litre?<br>A) 189<br>B) 198<br>C) 207<br>D) 216 → **A) 189**
6. *not applicable · categorical*: What is the price of premium gasoline in Montréal in the chart? → **Not Applicable**
7. *conditional · multiple choice*: If Calgary's Regular gasoline price rose by 10% while all other prices stayed the same, where would it stand relative to the Regular gasoline prices of Halifax and Montréal?<br>A) Above both<br>B) Between them<br>C) Below both → **C) Below both**
8. *ratio · numeric*: Expressed as a percentage of Calgary's Diesel price, how high is Vancouver's Diesel price? → **123.6 percent**
9. *negated · binary*: Is it true that in none of the cities shown is Regular gasoline more expensive than Diesel? → **Yes**
10. *either or · categorical*: Among the Regular gasoline bars of the six cities, is Toronto's price closer to the highest price or the lowest price? → **the lowest price**

</details>

---

### 18100245_4

`altair` · [code](../../artifacts/charts/18100245_4.py) · [questions and answer code](../../artifacts/qa/18100245_4.json)

Canadian prices of butter, block cheese and cream in the same month of each of the last six years, so readers can compare the latest year with earlier ones per product.

<img src="img/18100245_4.png" alt="18100245_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Looking only at the most recent group of bars, what is the price of the second-most expensive of the three products?<br>A) &#36;5.26<br>B) &#36;5.66<br>C) &#36;6.06<br>D) &#36;6.46 → **B) &#36;5.66**
2. *trend · binary*: True or false: from the first year shown to the most recent one, the price of "Butter, 454 grams" rose by more than &#36;1.27. → **False**
3. *ratio · numeric*: In the most recent year shown, the price of "Cream, 1 litre" was what percentage of the price of "Butter, 454 grams"? → **84.45 percent**
4. *either or · categorical*: Which price moved by more dollars, in either direction, between the previous year shown and the most recent one: "Block cheese, 500 grams" or "Cream, 1 litre"? → **Cream, 1 litre**
5. *not applicable · categorical*: What was the average price of margarine (907 grams) in the most recent year shown? → **Not Applicable**
6. *conditional · binary*: If the cheapest product in the most recent year shown became 31% more expensive while the others stayed the same, would it cost more than the priciest product of that year? → **No**
7. *extreme of calculation · categorical*: Considering every group of bars from the first year shown through the most recent one, in which period was the gap between the highest and lowest of the three prices the widest? → **2022-10**
8. *range · numeric*: Across all the years from the first shown to the most recent, how many dollars separate the highest and lowest prices of "Block cheese, 500 grams"? → **0.9 dollars**
9. *trend · multiple choice*: How does the most recent price of "Cream, 1 litre" compare with its average over all the earlier years shown?<br>A) More than 20% above that average<br>B) More than 10% and up to 20% above it<br>C) Between equal to it and 10% above it<br>D) Below it → **B) More than 10% and up to 20% above it**
10. *negated · numeric*: Take the second-tallest bar in the most recent group as a benchmark. Counting every bar in the chart, including the benchmark itself, how many are not taller than it? → **8 bars**

</details>

---

### 23100312_3

`plotly` · [code](../../artifacts/charts/23100312_3.py) · [questions and answer code](../../artifacts/qa/23100312_3.json)

Other international passengers screened at Toronto Pearson, Vancouver and Montréal Trudeau in the same month of each of the last 6 years, comparing the three hubs in the latest month and showing how that month changed from year to year.

<img src="img/23100312_3.png" alt="23100312_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · multiple choice*: Approximately how many passengers does the second-tallest bar in the most recent year's group represent?<br>A) 347,000<br>B) 377,000<br>C) 407,000<br>D) 437,000 → **A) 347,000**
2. *ratio · numeric*: What percentage of the three airports' combined passengers in the most recent year shown were screened at Toronto Pearson? → **52.12 percent**
3. *comparison · binary*: True or false: in the most recent year shown, Toronto Pearson screened more passengers than Vancouver and Montréal Trudeau combined. → **True**
4. *either or · categorical*: Compared with the previous year shown, was the gap between the Vancouver and Montréal Trudeau bars wider or narrower in the most recent year? → **narrower**
5. *trend · binary*: Did the number of passengers at Toronto Pearson change by more than 30,000, whether up or down, from the previous year shown to the most recent one? → **No**
6. *extreme of calculation · categorical*: Which airport had the highest percentage growth in passengers from the previous year shown to the most recent year? → **Vancouver**
7. *range · numeric*: Focusing on the most recent year shown, what is the difference in passengers between the tallest and shortest of the three bars? → **4.01e+05 passengers**
8. *not applicable · categorical*: What was the number of other international passengers screened at Calgary International in the most recent year shown? → **Not Applicable**
9. *conditional · numeric*: Assuming Vancouver's passenger count changes next year by the same number of passengers as it did from the previous year shown to the most recent one, what would it be? → **2.681e+05 passengers**
10. *trend · multiple choice*: Adding the three airports together, how did total passengers move from the previous year shown to the most recent year?<br>A) Fell or stayed the same<br>B) Rose by up to 5%<br>C) Rose by more than 5% and up to 10%<br>D) Rose by more than 10% → **B) Rose by up to 5%**

</details>

---

### 36100639_3

`plotly` · [code](../../artifacts/charts/36100639_3.py) · [questions and answer code](../../artifacts/qa/36100639_3.json)

Credit card balances at chartered banks, raw versus seasonally adjusted, over the last 12 months, showing how the holiday-season swing in the raw figures compares with the adjusted level in the latest month.

<img src="img/36100639_3.png" alt="36100639_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By roughly how many billions of dollars did the Unadjusted credit card balance change from the first month shown to the most recent month shown?<br>A) +2<br>B) +5<br>C) +8<br>D) +11 → **C) +8**
2. *conditional · binary*: If the Unadjusted balance fell by &#36;9 billion from its level in the most recent month shown, would it be below the lowest Unadjusted bar in the chart? → **Yes**
3. *ratio · multiple choice*: Focusing on the Seasonally adjusted bars, what is the percentage change in the balance from the first month shown to the most recent one?<br>A) +3%<br>B) +6%<br>C) +9%<br>D) +12% → **B) +6%**
4. *either or · categorical*: Is the most recent month's Unadjusted balance closer to the highest Unadjusted bar or the lowest Unadjusted bar of the 12 months shown? → **the highest Unadjusted bar**
5. *trend · numeric*: Going month by month from the first month shown to the most recent one, how many times did the Unadjusted balance rise compared with the month before? → **8 months**
6. *range · numeric*: Over the 12 months ending with the most recent month shown, how far apart are the highest and lowest Unadjusted balances? → **8.275 billions of dollars**
7. *extreme of calculation · categorical*: Between the first month shown and the most recent one, which month had the biggest increase in the Unadjusted balance over the month before? → **2026-08**
8. *not applicable · categorical*: What was the seasonally adjusted balance on lines of credit at chartered banks in the most recent month shown? → **Not Applicable**
9. *negated · binary*: True or false: the Seasonally adjusted balance was not above &#36;124 billion in the most recent month shown. → **True**
10. *rank · numeric*: Counting from the tallest, what position does the most recent month hold among the Unadjusted bars of the 12 months shown? → **2 rank**

</details>
