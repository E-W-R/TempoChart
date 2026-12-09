# Chart gallery: Diverging bar

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · **Diverging bar (9)** · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every diverging bar chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100108_7

`plotly` · [code](../../artifacts/charts/10100108_7.py) · [questions and answer code](../../artifacts/qa/10100108_7.json)

One-year change in ten Bank of Canada asset and liability items up to the latest month-end, showing which grew or shrank most and inviting ranking, sign and size-comparison questions.

<img src="img/10100108_7.png" alt="10100108_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Over the year to the most recent month shown, which changed more in absolute size, regardless of direction: Canada bonds, 3 years or less or Payments Canada member deposits? → **Canada bonds, 3 years or less**
2. *negated · binary*: True or false: for the year ending in the most recent month shown, no liability item has a longer bar, in either direction, than the longest bar among the asset items. → **True**
3. *comparison · numeric*: Taking signs into account, how many billions of dollars apart are the one-year changes of Treasury bills and Canada bonds, over 10 years up to the most recent month shown? → **6.746 billions of dollars**
4. *not applicable · categorical*: What was the one-year change in Provincial bonds up to the most recent month shown? → **Not Applicable**
5. *trend · multiple choice*: From a year earlier to the most recent month shown, by about how much did Government of Canada deposits change, in billions of dollars?<br>A) -7<br>B) -2<br>C) +3<br>D) +8 → **A) -7**
6. *ratio · numeric*: Ignoring signs, add up the sizes of the six asset items' changes over the year to the most recent month shown. What percentage of that sum comes from the single largest of them? → **30.58 percent**
7. *extreme of calculation · categorical*: Focusing on the six asset items, which one's signed change up to the most recent month shown lies furthest, in either direction, from the average change of those six items? → **Resale agreements (repo loans)**
8. *conditional · binary*: If the liability item with the lowest signed change up to the most recent month shown had a change 8 billion dollars higher, would it overtake the liability item that currently has the highest change? → **No**
9. *range · numeric*: Across the four Canada bonds items, what is the range (highest minus lowest, counting signs) of their one-year changes up to the most recent month shown, in billions of dollars? → **39.32 billions of dollars**
10. *rank · multiple choice*: Order these four items from the highest to the lowest signed change over the year to the most recent month shown. Which one comes third?<br>A) Treasury bills<br>B) Resale agreements (repo loans)<br>C) Government of Canada deposits<br>D) Payments Canada member deposits → **D) Payments Canada member deposits**

</details>

---

### 10100127_5

`altair` · [code](../../artifacts/charts/10100127_5.py) · [questions and answer code](../../artifacts/qa/10100127_5.json)

Diverging bars show the month-to-month change in Canada's reserves of convertible currencies other than US dollars over the latest 24 months, so the latest change can be judged for sign, size and rank against earlier ones.

<img src="img/10100127_5.png" alt="10100127_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · numeric*: Among the last 12 months shown, including the most recent one, how many bars do not belong to the "Increase" group? → **4 months**
2. *range · numeric*: Focusing on the last 6 months shown, ending with the most recent one, what is the difference between the highest and the lowest signed monthly change? → **1,783 millions of US dollars**
3. *trend · multiple choice*: Adding up the signed bars of the last 3 months shown, including the most recent one, by about how many millions of US dollars did the reserves change in total?<br>A) +160<br>B) +1,020<br>C) +1,880<br>D) +2,740 → **A) +160**
4. *rank · numeric*: If the last 12 monthly changes shown are ordered from the highest signed value (rank 1) to the lowest, what rank does the most recent month hold? → **11 rank**
5. *comparison · binary*: True or false: the signed change in the most recent month shown and the signed change in the same month a year earlier are more than 290 million US dollars apart. → **True**
6. *conditional · numeric*: Considering only those of the last 12 months shown whose bars point in the same direction (above or below zero) as the most recent month's bar, and including that bar, what is the average size of the change, ignoring its sign? → **604.5 millions of US dollars**
7. *not applicable · categorical*: What was the change from the previous month in Canada's special drawing rights in the most recent month shown? → **Not Applicable**
8. *either or · categorical*: Looking at all the months from the first one shown to the most recent, is the signed change in the most recent month closer to the highest value or the lowest value reached by any bar? → **the lowest value**
9. *extreme of calculation · multiple choice*: For each of the last 4 months shown, compare its signed change with that of the month immediately before it. Which month's bar differs most, in either direction, from the preceding bar?<br>A) The most recent month shown<br>B) One month before the most recent<br>C) Two months before the most recent<br>D) Three months before the most recent → **A) The most recent month shown**
10. *trend · binary*: Do the three latest bars, up to and including the most recent month shown, all lie on the same side of the zero line? → **No**

</details>

---

### 10100132_8

`plotly` · [code](../../artifacts/charts/10100132_8.py) · [questions and answer code](../../artifacts/qa/10100132_8.json)

Year-over-year percentage change of the Metals and Minerals price index in the same month of each of the last 24 years, so readers can judge whether the latest swing is a rise or a fall and how it ranks against past booms and slumps.

<img src="img/10100132_8.png" alt="10100132_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the year-over-year percentage change in the Forestry price index in the most recent year shown? → **Not Applicable**
2. *negated · numeric*: Looking at the last 10 years shown, up to and including the most recent one, how many did not show an increase from a year earlier? → **3 years**
3. *ratio · multiple choice*: Ignoring direction, the length of the most recent year's bar is how many times the length of the bar for the first year shown?<br>A) Less than 0.5 times<br>B) At least 0.5 but less than 1 time<br>C) At least 1 but less than 2 times<br>D) 2 times or more → **A) Less than 0.5 times**
4. *extreme of calculation · numeric*: Across the last 8 years shown, ending with the most recent, take the gap between each pair of neighbouring bars (signed values, gap in either direction). How many percentage points is the largest of these gaps? → **43.35 percentage points**
5. *comparison · binary*: True or false: the year-over-year change in the most recent year shown was above +6%. → **False**
6. *conditional · numeric*: If the price index had stood at 100 two years before the most recent period shown, what level would it have reached in the most recent period after the changes given by the last two bars, applied one after the other? → **129 index points**
7. *trend · multiple choice*: From the previous year's bar to the most recent one, by about how many percentage points did the year-over-year change move?<br>A) -27<br>B) -21<br>C) -15<br>D) -9 → **A) -27**
8. *either or · categorical*: Based on signed values, is the most recent year's change closer to the highest bar or the lowest bar among all the years shown? → **the lowest bar**
9. *trend · binary*: Was the average year-over-year change (signed) higher over the last 5 years shown, ending with the most recent, than over the 5 years just before them? → **No**
10. *rank · numeric*: Counting from the highest signed change (1 = largest increase), what rank does the most recent year hold among all the years shown? → **15 rank**

</details>

---

### 14100058_6

`matplotlib` · [code](../../artifacts/charts/14100058_6.py) · [questions and answer code](../../artifacts/qa/14100058_6.json)

For the latest month, youth (15 to 24) and adults (25 and over) are set back to back across six job-search methods in Canada, inviting questions on method rankings and age gaps.

<img src="img/14100058_6.png" alt="14100058_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If the longest 25 years and over bar in the chart were reduced by 370 thousand persons, would it still be longer than the second-longest 25 years and over bar? → **No**
2. *comparison · numeric*: For the method "Friends or relatives", how many more unemployed persons aged 25 years and over than aged 15 to 24 years does the chart show? → **226.8 thousands of persons**
3. *either or · categorical*: Looking at the difference in length between the two age groups' bars, is it larger for "Contacted employers directly" or "Placed or answered ads"? → **Contacted employers directly**
4. *ratio · numeric*: For "Looked at job ads", the number of unemployed persons aged 25 years and over is how many times the number aged 15 to 24 years? → **2.876 times**
5. *not applicable · categorical*: What is the number of unemployed persons aged 25 years and over who checked with a private employment agency in the chart? → **Not Applicable**
6. *range · multiple choice*: Focusing on the 15 to 24 years side, about how far apart are the most-used and least-used methods, in thousands of persons?<br>A) 234<br>B) 274<br>C) 314<br>D) 354 → **A) 234**
7. *comparison · binary*: True or false: among those aged 15 to 24 years, the counts for "Friends or relatives" and "Public employment agency" added together are greater than the count for "Looked at job ads". → **False**
8. *negated · numeric*: Counting the bars of both age groups, how many do not reach half the length of the longest bar in the chart? → **9 bars**
9. *rank · multiple choice*: Of the four methods listed below, which one has the second-longest bar for persons aged 25 years and over?<br>A) Public employment agency<br>B) Placed or answered ads<br>C) Friends or relatives<br>D) Contacted employers directly → **D) Contacted employers directly**
10. *extreme of calculation · categorical*: Based on the two bars for each method, which method has the highest share of its combined users aged 15 to 24 years? → **Placed or answered ads**

</details>

---

### 14100065_5

`seaborn` · [code](../../artifacts/charts/14100065_5.py) · [questions and answer code](../../artifacts/qa/14100065_5.json)

Year-over-year percentage change in the number of union-covered employees in each of the ten provinces, so that which provinces gained or lost in the latest month, and by how much, is worth asking about.

<img src="img/14100065_5.png" alt="14100065_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *extreme of calculation · categorical*: Taking the simple average of the ten provinces' percentage changes up to the most recent month shown, which province's change lies furthest from that average in either direction? → **Prince Edward Island**
2. *comparison · binary*: True or false: counting decreases as negative, Nova Scotia's change from a year earlier to the most recent month shown was above 5%. → **False**
3. *ratio · numeric*: Ignoring whether bars point left or right, the longest bar in the most recent month's comparison with a year earlier is how many times as long as the third-longest bar? → **1.651 times**
4. *negated · numeric*: How many of the ten provinces had a change up to the most recent month shown that, in size and regardless of direction, did not reach half the length of the longest bar? → **7 provinces**
5. *not applicable · categorical*: What was the total number of union-covered employees in Quebec, in thousands, in the most recent month shown? → **Not Applicable**
6. *either or · categorical*: With provinces ordered by their signed change up to the most recent month shown, is the gap between the top two provinces larger or smaller than the gap between the bottom two? → **larger**
7. *conditional · binary*: Look at the signed changes for Alberta and British Columbia up to the most recent month shown. If the lower of the two were 2 percentage points higher, would it be above the other? → **No**
8. *trend · multiple choice*: How did the number of union-covered employees in Quebec move from a year earlier to the most recent month shown?<br>A) It fell by more than 3%<br>B) It fell by 3% or less<br>C) It was unchanged or rose by up to 3%<br>D) It rose by more than 3% → **A) It fell by more than 3%**
9. *rank · multiple choice*: Among only the five provinces listed below, which one ranks third from the highest by signed percentage change up to the most recent month shown?<br>A) Newfoundland and Labrador<br>B) Prince Edward Island<br>C) New Brunswick<br>D) Manitoba<br>E) Saskatchewan → **E) Saskatchewan**
10. *range · numeric*: Across all ten provinces, how many percentage points separate the highest and lowest signed changes from a year earlier to the most recent month shown? → **13.36 percentage points**

</details>

---

### 16100011_8

`seaborn` · [code](../../artifacts/charts/16100011_8.py) · [questions and answer code](../../artifacts/qa/16100011_8.json)

Year-over-year percentage change in total manufacturing sales for 12 metropolitan areas, so questions can ask which cities gained or lost most in the latest month and how they rank.

<img src="img/16100011_8.png" alt="16100011_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Across all the metropolitan areas shown, how many percentage points separate the highest and lowest changes in sales from a year earlier to the most recent month shown? → **56.76 percentage points**
2. *not applicable · categorical*: What was the percentage change in manufacturing sales for Saskatoon from a year earlier to the most recent month shown? → **Not Applicable**
3. *conditional · binary*: If the metropolitan area with the third-highest change in the most recent month shown had a change 34 percentage points higher, and all other areas stayed the same, would it have the highest change in the chart? → **Yes**
4. *extreme of calculation · numeric*: Focusing on each pair of neighbouring bars in the most recent month's ordering from top to bottom, what is the largest gap between the values of two neighbouring bars, in percentage points? → **22.05 percentage points**
5. *rank · multiple choice*: Counting from the highest signed change, which value is closest to that of the metropolitan area ranked fourth in the most recent month shown?<br>A) +5%<br>B) +10%<br>C) +15%<br>D) +20% → **D) +20%**
6. *comparison · binary*: True or false: in the most recent month shown, Vancouver's signed percentage change from a year earlier was higher than the average of the Toronto and Montréal changes. → **True**
7. *trend · multiple choice*: From the same month a year earlier to the most recent month shown, how did manufacturing sales move in Hamilton and Windsor?<br>A) Rose in both<br>B) Rose in Hamilton but fell in Windsor<br>C) Fell in Hamilton but rose in Windsor<br>D) Fell in both → **B) Rose in Hamilton but fell in Windsor**
8. *either or · categorical*: Regardless of direction, which had the larger percentage change in sales from a year earlier to the most recent month shown: Calgary or Edmonton? → **Edmonton**
9. *negated · numeric*: How many of the metropolitan areas shown did not see their sales change by more than 10% in either direction from a year earlier to the most recent month shown? → **6 metropolitan areas**
10. *ratio · numeric*: Based on bar length alone, ignoring direction, the longest bar in the most recent month shown is how many times as long as the fourth-longest bar? → **2.522 times**

</details>

---

### 18100245_8

`altair` · [code](../../artifacts/charts/18100245_8.py) · [questions and answer code](../../artifacts/qa/18100245_8.json)

Year-over-year percentage change in the Canadian average price of twelve fresh vegetables, so readers can ask which rose or fell most by the latest month and how the changes rank.

<img src="img/18100245_8.png" alt="18100245_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Comparing the most recent month shown with a year earlier, which was larger in percentage size among the vegetables in the chart: the biggest price rise or the biggest price fall? → **the biggest price rise**
2. *extreme of calculation · numeric*: Look at each pair of vertically neighbouring bars for the year up to the most recent month shown. What is the largest difference in percentage change between two neighbouring vegetables? → **4.743 percentage points**
3. *not applicable · categorical*: What was the average retail price, in dollars, of Broccoli (each) in the most recent month shown? → **Not Applicable**
4. *negated · binary*: True or false: at least 5 of the twelve vegetables did not rise in price between a year earlier and the most recent month shown. → **False**
5. *comparison · binary*: Based on the changes from a year earlier to the most recent month shown, are the values for Tomatoes (kg) and Cucumber (each) more than 7 percentage points apart? → **Yes**
6. *conditional · categorical*: Considering only the vegetables whose label ends in "(each)", which one had the lowest signed percentage change in price from a year earlier to the most recent month shown? → **Romaine lettuce (each)**
7. *range · multiple choice*: How many percentage points separate the highest and the lowest price change among the vegetables in the most recent month shown compared with a year earlier?<br>A) 22<br>B) 24<br>C) 26<br>D) 28 → **A) 22**
8. *trend · multiple choice*: From a year earlier to the most recent month shown, how did the prices of Potatoes (4.54 kg) and Carrots (1.36 kg) move?<br>A) Both rose<br>B) Only Potatoes (4.54 kg) rose<br>C) Only Carrots (1.36 kg) rose<br>D) Neither rose → **A) Both rose**
9. *rank · numeric*: Counting from the highest signed change (1 = highest), where does Cabbage (kg) rank among the twelve vegetables for the year up to the most recent month shown? → **10 rank**
10. *ratio · numeric*: If the sizes of all twelve changes to the most recent month shown are added together, ignoring their direction, what percentage of that sum comes from the single longest bar? → **15.26 percent**

</details>

---

### 18100266_5

`matplotlib` · [code](../../artifacts/charts/18100266_5.py) · [questions and answer code](../../artifacts/qa/18100266_5.json)

Year-over-year percentage change in producer prices of nine food and drink products, so readers can see which rose or fell most up to the latest month.

<img src="img/18100266_5.png" alt="18100266_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *not applicable · categorical*: What was the price index level of Coffee and tea in the most recent month shown? → **Not Applicable**
2. *rank · multiple choice*: With the nine products ordered from the highest to the lowest percentage change (counting signs) from a year earlier to the most recent month shown, where does Cheese and cheese products fall?<br>A) In the top three<br>B) Fourth to sixth<br>C) In the bottom three → **C) In the bottom three**
3. *conditional · binary*: If the product with the lowest percentage change in the most recent month shown had a change 5 percentage points higher, would it be above the product that is now in the middle (fifth-highest) of the nine? → **No**
4. *extreme of calculation · categorical*: Taking the simple average of the nine percentage changes from a year earlier to the most recent month shown, which product's change lies closest to that average? → **Coffee and tea**
5. *ratio · numeric*: Ignoring signs, the longest bar for the most recent month shown is how many times the length of the second-longest bar? → **1.355 times**
6. *either or · categorical*: Which had the larger percentage price change in either direction from a year earlier to the most recent month shown: Animal feed or Beer? → **Animal feed**
7. *comparison · binary*: True or false: the percentage change for Soft drinks, bottled water and ice in the most recent month shown was higher than +5%. → **True**
8. *trend · multiple choice*: Focusing on Chocolate (except confectionery), by about what percentage did its price index change from a year earlier to the most recent month shown?<br>A) +2%<br>B) +4%<br>C) +6%<br>D) +8% → **A) +2%**
9. *range · numeric*: How many percentage points separate the highest and lowest of the nine products' percentage changes (counting signs) in the most recent month shown? → **16.87 percentage points**
10. *negated · numeric*: Based on the size of the bars regardless of direction, how many of the nine products had a change to the most recent month shown that did not reach half the size of the largest one? → **5 products**

</details>

---

### 25100015_5

`plotly` · [code](../../artifacts/charts/25100015_5.py) · [questions and answer code](../../artifacts/qa/25100015_5.json)

Year-over-year change in Canada's monthly hydroelectric generation over the last 24 months, with the latest month outlined, so readers can ask about its sign, size and rank against earlier months.

<img src="img/25100015_5.png" alt="25100015_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · numeric*: Counting from the highest signed value (1 = highest), what rank does the most recent month's bar hold among the last 12 months shown? → **5 rank**
2. *not applicable · categorical*: What was the change from a year earlier in Quebec's hydro power generation in the most recent month shown? → **Not Applicable**
3. *extreme of calculation · categorical*: Focusing on the last 12 months shown, which month's bar value differed most, in either direction, from the bar value of the month just before it? → **2026-03**
4. *conditional · binary*: If the most recent month's bar value were shifted by -4,660 GWh, would it be above the bar value shown for the same month a year earlier? → **No**
5. *ratio · multiple choice*: Ignoring direction, how large is the most recent month's change as a percentage of the largest change (up or down) among the last 12 months shown?<br>A) Less than 25%<br>B) 25% to less than 50%<br>C) 50% to less than 75%<br>D) 75% or more → **C) 50% to less than 75%**
6. *trend · numeric*: By how many GWh, in absolute terms, does the bar value of the most recent month differ from that of the first month shown? → **2,895 GWh**
7. *negated · numeric*: Over the last 12 months shown, up to and including the most recent one, how many months did not have higher hydro generation than a year earlier? → **5 months**
8. *comparison · binary*: True or false: the change from a year earlier in the most recent month shown was above +2,330 GWh. → **True**
9. *either or · categorical*: Considering all the bars up to the most recent month, is the most recent month's value closer to the highest value or the lowest value in the chart? → **the highest value**
10. *trend · multiple choice*: From the previous month to the most recent month shown, by about how many GWh did the plotted bar value move (positive = upward, negative = downward)?<br>A) -2,400<br>B) -1,700<br>C) -1,000<br>D) -300 → **C) -1,000**

</details>
