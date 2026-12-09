# Chart gallery: Area

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · **Area (10)** · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · [Bump (9)](bump.md) · [Ridgeline (8)](ridgeline.md)

Every area chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100108_3

`plotly` · [code](../../artifacts/charts/10100108_3.py) · [questions and answer code](../../artifacts/qa/10100108_3.json)

A stacked area of the Bank of Canada's Government of Canada bond holdings by maturity bucket over the last decade. Holdings expanded and then ran off, so each bucket's latest size and how its share is shifting give good questions.

<img src="img/10100108_3.png" alt="10100108_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · binary*: True or false: in the most recent month shown, the combined height of all four maturity bands did not exceed 145 billion dollars. → **True**
2. *conditional · numeric*: Excluding the largest maturity band, what is the average holding of the remaining three bands in the most recent month shown? → **29.15 billions of dollars**
3. *ratio · numeric*: What percentage of the total bond holdings shown did the "Over 10 years" band make up in the most recent month? → **36.22 percent**
4. *range · numeric*: Looking at the right-hand edge of the chart, how many billions of dollars separate the thickest and thinnest maturity bands in the most recent month shown? → **39.85 billions of dollars**
5. *extreme of calculation · multiple choice*: Which maturity band's holdings changed the most in dollar terms, whether up or down, between the same month a year earlier and the most recent month shown?<br>A) 3 years and under<br>B) Over 3 to 5 years<br>C) 5 to 10 years<br>D) Over 10 years → **C) 5 to 10 years**
6. *not applicable · categorical*: What was the value of the Bank of Canada's holdings of real return bonds in the most recent month shown? → **Not Applicable**
7. *trend · numeric*: From its highest point on the chart to the most recent month shown, by how many billions of dollars did the total of the four bands decline? → **298.5 billions of dollars**
8. *either or · categorical*: In the most recent month shown, which holding was larger: "Over 3 to 5 years" or "5 to 10 years"? → **Over 3 to 5 years**
9. *comparison · binary*: Was the "3 years and under" band larger than the "Over 3 to 5 years" and "5 to 10 years" bands put together in the most recent month shown? → **No**
10. *rank · multiple choice*: Focusing on the most recent month shown, about how large was the second-largest maturity band, in billions of dollars?<br>A) 31<br>B) 37<br>C) 43<br>D) 49 → **C) 43**

</details>

---

### 14100036_2

`plotly` · [code](../../artifacts/charts/14100036_2.py) · [questions and answer code](../../artifacts/qa/14100036_2.json)

A stacked area of weekly total actual hours worked by employees and by the self-employed in Canada, sampled in the same month for each of the last 35 years, so readers can compare the latest year's hours and split with earlier decades.

<img src="img/14100036_2.png" alt="14100036_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Looking at the thickness of the Self-employed layer over the last 20 years shown, is its value in the most recent year closer to its highest value or its lowest value in that window? → **its lowest value**
2. *rank · multiple choice*: Among the last 6 years shown, where does the most recent year rank for hours worked by the Self-employed, counting from the highest?<br>A) First (the highest)<br>B) Second or third<br>C) Fourth or fifth<br>D) Sixth (the lowest) → **D) Sixth (the lowest)**
3. *extreme of calculation · categorical*: Which class of worker had the larger percentage change in hours, in either direction, from the previous year shown to the most recent year? → **Self-employed**
4. *not applicable · categorical*: What was the average number of hours worked per person among Employees in the most recent year shown? → **Not Applicable**
5. *range · numeric*: Over the last 20 years shown, ending with the most recent one, what is the difference between the highest and lowest weekly hours worked by Employees? → **140.1 millions of hours**
6. *trend · multiple choice*: From the first year shown to the most recent one, by about how many million hours per week did the Employees layer change?<br>A) +193<br>B) +228<br>C) +263<br>D) +298 → **B) +228**
7. *comparison · binary*: True or false: in the most recent year shown, the top of the whole stack (both classes of worker together) stood above 628 million hours per week. → **True**
8. *negated · binary*: Is it true that the Self-employed did not account for more than 11% of all hours worked in the most recent year shown? → **No**
9. *conditional · numeric*: If hours worked by the Self-employed were cut in half from their most recent level while the Employees' hours stayed the same, what would the combined weekly total be? → **618.8 millions of hours**
10. *trend · numeric*: Comparing each of the last 8 years shown (through the most recent one) with the year just before it, in how many did the combined total of the two layers decline? → **3 years**

</details>

---

### 14100471_2

`seaborn` · [code](../../artifacts/charts/14100471_2.py) · [questions and answer code](../../artifacts/qa/14100471_2.json)

A stacked area covering the full history of Canada's employed immigrants, split by time since landing, which shows how the recent-arrival cohort has grown or shrunk up to the latest month.

<img src="img/14100471_2.png" alt="14100471_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: In the most recent month shown, what is the difference in employment, in thousands of persons, between the thickest and the thinnest of the three bands? → **3,091 thousands of persons**
2. *ratio · numeric*: What percentage of all the employed immigrants shown for the most recent month belonged to the "Landed ≤5 years earlier" group? → **19.08 percent**
3. *trend · multiple choice*: Looking at the top edge of the whole stack, by about how many thousand persons did total employment of immigrants change from the first month shown to the most recent month?<br>A) +2,200<br>B) +2,500<br>C) +2,800<br>D) +3,100 → **D) +3,100**
4. *conditional · binary*: If employment in the "Landed >10 years earlier" group rose by 10% from its most recent value while the other two groups stayed the same, would the total of all three groups exceed 7,000 thousand persons? → **No**
5. *negated · numeric*: How many employed immigrants, in thousands of persons, were not in the "Landed >10 years earlier" group in the most recent month shown? → **2,146 thousands of persons**
6. *comparison · binary*: True or false: in the most recent month shown, the "Landed 5–10 years earlier" and "Landed ≤5 years earlier" groups combined had more than half as many employed people as the "Landed >10 years earlier" group. → **True**
7. *rank · multiple choice*: Ranking the three groups by how many employed people each added between the first month shown and the most recent month, which group comes second?<br>A) Landed ≤5 years earlier<br>B) Landed 5–10 years earlier<br>C) Landed >10 years earlier → **A) Landed ≤5 years earlier**
8. *not applicable · categorical*: What was the number of employed people born in Canada, in thousands of persons, in the most recent month shown? → **Not Applicable**
9. *either or · categorical*: Is the most recent employment level of the "Landed ≤5 years earlier" group closer to its own highest level from the first month shown to the most recent one, or to the most recent level of the "Landed 5–10 years earlier" group? Answer with "its own highest level" or "the level of the other group". → **its own highest level**
10. *trend · numeric*: Focusing on the "Landed ≤5 years earlier" band, by how many thousand persons does its most recent employment exceed its lowest level over the whole period from the first month shown to the most recent? → **748.5 thousands of persons**

</details>

---

### 20100085_4

`plotly` · [code](../../artifacts/charts/20100085_4.py) · [questions and answer code](../../artifacts/qa/20100085_4.json)

A stacked area of monthly passenger car and truck sales in Canada over the available recent years, showing seasonal swings and the trucks' dominance in the latest month.

<img src="img/20100085_4.png" alt="20100085_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · binary*: If truck sales dropped by 48k units from their level in the most recent month shown, would they be below their lowest monthly level over the last 12 months shown? → **No**
2. *comparison · binary*: True or false: in the most recent month shown, truck sales exceeded passenger car sales by more than 120k units. → **True**
3. *extreme of calculation · numeric*: Looking at the top of the stack (trucks and passenger cars together), what was the largest change in either direction, in absolute terms, from one month to the next within the last 12 months shown, up to and including the most recent month? → **5.243e+04 units**
4. *rank · multiple choice*: Counting from the highest, where does the most recent month rank for truck sales among the last 12 months shown?<br>A) 1st to 3rd<br>B) 4th to 6th<br>C) 7th to 9th<br>D) 10th to 12th → **B) 4th to 6th**
5. *trend · multiple choice*: By about how many units did combined sales of trucks and passenger cars change from the previous month to the most recent month shown?<br>A) +6k<br>B) +15k<br>C) +24k<br>D) +33k → **A) +6k**
6. *either or · categorical*: Comparing the first month shown with the most recent month shown, which had the bigger percentage change in sales, regardless of direction: Trucks or Passenger cars? → **Trucks**
7. *trend · numeric*: Over the last 6 months shown, ending with the most recent one, in how many months were truck sales lower than in the month immediately before? → **3 months**
8. *not applicable · categorical*: What was the number of zero-emission passenger cars sold in the most recent month shown? → **Not Applicable**
9. *ratio · numeric*: Of all the trucks and passenger cars sold in the most recent month shown, what percentage were passenger cars? → **12.36 percent**
10. *range · numeric*: Based on the total height of the stack, how far apart were the highest and lowest monthly combined sales over the last 12 months shown, including the most recent month? → **7.627e+04 units**

</details>

---

### 23100079_3

`altair` · [code](../../artifacts/charts/23100079_3.py) · [questions and answer code](../../artifacts/qa/23100079_3.json)

Total monthly operating revenues of major Canadian airlines over their full unbroken history (about a decade), with the latest month highlighted so its level can be read and compared with the pre-pandemic and recovery periods.

<img src="img/23100079_3.png" alt="23100079_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By about how much have monthly operating revenues risen from the lowest point on the chart to the most recent month shown?<br>A) &#36;2.0 billion<br>B) &#36;2.3 billion<br>C) &#36;2.6 billion<br>D) &#36;2.9 billion → **D) &#36;2.9 billion**
2. *conditional · numeric*: Assuming operating revenues change next month by the same dollar amount as they did from the previous month to the most recent month shown, what would next month's revenues be, in billions of dollars? → **2.906 billions of dollars**
3. *not applicable · categorical*: What was the number of passengers carried by major Canadian airlines in the most recent month shown? → **Not Applicable**
4. *extreme of calculation · categorical*: Focusing on the last 6 months shown, up to and including the most recent one, in which month did operating revenues change the most, in either direction, compared with the month before? → **2026-04**
5. *comparison · binary*: True or false: the operating revenues of major Canadian airlines were above &#36;3.5 billion in the most recent month shown. → **False**
6. *trend · multiple choice*: How do operating revenues in the most recent month compare with their average over the last 12 months shown (including the most recent one)?<br>A) More than 5% above the average<br>B) Within 5% of the average<br>C) More than 5% below the average → **A) More than 5% above the average**
7. *range · numeric*: Over the last 12 months shown, ending with the most recent one, how far apart were the highest and lowest monthly operating revenues, in billions of dollars? → **1.072 billions of dollars**
8. *negated · binary*: Is it true that operating revenues in the most recent month did not reach 89% of the highest level shown on the chart? → **No**
9. *ratio · numeric*: Operating revenues in the most recent month shown were how many times their level in the first month shown? → **2.02 times**
10. *rank · numeric*: Counting from the highest (1 = highest), what rank does the most recent month hold for operating revenues among the last 12 months shown? → **3 rank**

</details>

---

### 23100312_2

`altair` · [code](../../artifacts/charts/23100312_2.py) · [questions and answer code](../../artifacts/qa/23100312_2.json)

A stacked area of domestic, transborder and other international passengers at the eight largest airports over their full history, ending at the latest month, so questions can ask how each sector stands after the pandemic collapse and recovery.

<img src="img/23100312_2.png" alt="23100312_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *rank · categorical*: Which sector ranks second by number of screened passengers in the most recent month shown? → **Other international**
2. *extreme of calculation · multiple choice*: Comparing the most recent month shown with the same month a year earlier, which sector's passenger count changed by the largest absolute amount, whether up or down?<br>A) Domestic<br>B) Transborder (U.S.)<br>C) Other international → **A) Domestic**
3. *range · numeric*: Looking at the total height of the stack over the last 12 months shown, ending at the most recent month, how many million passengers separate the busiest month from the quietest? → **1.91 millions of passengers**
4. *negated · binary*: True or false: the number of Transborder (U.S.) passengers did not exceed 1.0 million in the most recent month shown. → **False**
5. *either or · categorical*: Was the number of Domestic passengers higher in the first month shown or in the most recent month shown? → **the most recent month shown**
6. *not applicable · categorical*: What was the number of non-passengers screened at the eight largest airports in the most recent month shown? → **Not Applicable**
7. *trend · multiple choice*: By roughly how many million passengers did the combined total of the three sectors change from the first month shown to the most recent month?<br>A) +0.7 million<br>B) +1.1 million<br>C) +1.5 million<br>D) +1.9 million → **A) +0.7 million**
8. *comparison · numeric*: What is the absolute difference, in millions of passengers, between the Domestic and Other international sectors in the most recent month shown? → **1.091 millions of passengers**
9. *conditional · numeric*: Leaving Domestic passengers aside, what percentage of the remaining passengers in the most recent month shown were Transborder (U.S.)? → **46.9 percent**
10. *trend · binary*: Did the combined passenger total of the three sectors rise from the previous month to the most recent month shown? → **No**

</details>

---

### 24100050_2

`plotly` · [code](../../artifacts/charts/24100050_2.py) · [questions and answer code](../../artifacts/qa/24100050_2.json)

Stacked area of US and other-country visitors entering Canada in the same month of each of the last 25 years, so the latest year's total and the US/other split can be compared with the pandemic collapse and earlier peaks.

<img src="img/24100050_2.png" alt="24100050_2" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *negated · numeric*: Counting only the years before the most recent one, in how many of the years shown was the number of visitors who were United States residents not higher than in the most recent year shown? → **19 years**
2. *trend · binary*: True or false: from the previous year shown to the most recent one, the number of United States residents moved to a level that is more than 122% of its previous-year value. → **False**
3. *extreme of calculation · multiple choice*: Focusing on the last 4 years shown, in which one did residents of other countries make up the largest share of all visitors?<br>A) The most recent year shown<br>B) One year before the most recent<br>C) Two years before the most recent<br>D) Three years before the most recent → **B) One year before the most recent**
4. *trend · multiple choice*: By approximately how much did the total number of visitors (both groups stacked) change from the first year shown to the most recent one?<br>A) -1.1M<br>B) -0.7M<br>C) -0.3M<br>D) +0.1M → **B) -0.7M**
5. *conditional · binary*: If the number of United States residents fell by 79% from its most recent level while the number of residents of other countries stayed the same, would United States residents still outnumber residents of other countries? → **No**
6. *not applicable · categorical*: What was the number of visitors who were residents of Europe in the most recent year shown? → **Not Applicable**
7. *either or · categorical*: Comparing the most recent year shown with the year before it, which group's number of visitors changed more in percentage terms, regardless of direction: "United States residents" or "Residents of other countries"? → **United States residents**
8. *rank · numeric*: Counting from the highest (1 = highest), what rank does the most recent year hold for the total number of visitors among the last 10 years shown? → **1 rank**
9. *range · numeric*: Over the last 6 years shown, ending with the most recent one, how far apart were the highest and lowest numbers of residents of other countries, in millions of visitors? → **0.6272 millions of visitors**
10. *ratio · numeric*: The number of residents of other countries in the most recent year shown is how many times its value in the first year shown? → **1.688 times**

</details>

---

### 25100015_3

`seaborn` · [code](../../artifacts/charts/25100015_3.py) · [questions and answer code](../../artifacts/qa/25100015_3.json)

A stacked area of Canada's monthly generation by source over the last four years, showing how hydro, nuclear, fuels, wind and solar shift seasonally up to the latest month.

<img src="img/25100015_3.png" alt="25100015_3" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *ratio · numeric*: What percentage of the combined height of all the layers shown does Hydro account for in the most recent month? → **53.47 percent**
2. *trend · multiple choice*: Compared with the same month a year earlier, how did Hydro generation in the most recent month shown change?<br>A) Fell by more than 5%<br>B) Stayed within 5% either way<br>C) Rose by more than 5% → **C) Rose by more than 5%**
3. *rank · numeric*: Counting from the highest, what rank does the most recent month hold for Hydro generation among the last 12 months shown? → **11 rank**
4. *comparison · binary*: True or false: Combustible fuels generated more than 10 million MWh in the most recent month shown. → **True**
5. *extreme of calculation · categorical*: Based on the thickness of each layer, which source's generation changed the most, in absolute terms, from the previous month to the most recent month shown? → **Hydro**
6. *range · numeric*: Focusing on the top edge of the stack over the last 12 months shown, up to and including the most recent one, how far apart are the highest and lowest monthly totals, in million MWh? → **18.95 million MWh**
7. *negated · binary*: Is it true that Nuclear and Wind taken together did not exceed Combustible fuels in the most recent month shown? → **Yes**
8. *either or · categorical*: Considering the last 24 months shown, is the total height of the stack in the most recent month closer to its highest or its lowest level in that window? Answer "its highest" or "its lowest". → **its lowest**
9. *trend · multiple choice*: By about how many million MWh did the total of all the layers change between the first month shown and the most recent month?<br>A) -6<br>B) -3<br>C) +0<br>D) +3 → **C) +0**
10. *not applicable · categorical*: What was the generation from tidal power in the most recent month shown, in million MWh? → **Not Applicable**

</details>

---

### 33100163_4

`altair` · [code](../../artifacts/charts/33100163_4.py) · [questions and answer code](../../artifacts/qa/33100163_4.json)

An area chart of the Japanese yen's value in Canadian dollars over the last four years, with the latest month marked, so readers can read its current level against recent highs and lows.

<img src="img/33100163_4.png" alt="33100163_4" width="640">

<details>
<summary><b>Questions (9)</b></summary>

1. *not applicable · categorical*: What was the value of the South Korean won in Canadian dollars in the most recent month shown? → **Not Applicable**
2. *trend · multiple choice*: From the first month shown to the most recent one, by about what percentage did the yen's value in Canadian dollars change?<br>A) -26%<br>B) -21%<br>C) -16%<br>D) -11% → **D) -11%**
3. *comparison · binary*: True or false: in the most recent month shown, one yen was worth more than 0.0082 Canadian dollars. → **True**
4. *negated · binary*: Is it true that none of the 12 months just before the most recent month shown had a lower yen value than the most recent month? → **No**
5. *conditional · binary*: If the yen fell by 5% from its value in the most recent month shown, would it be below the lowest value on the chart? → **Yes**
6. *range · numeric*: Over the last 24 months shown, up to and including the most recent one, how far apart were the yen's highest and lowest values? → **0.00106 Canadian dollars per yen**
7. *ratio · numeric*: Compared with the highest point reached on the chart, what percentage of that peak value was the yen worth in the most recent month shown? → **86.7 percent**
8. *either or · categorical*: Considering all months from the first shown to the most recent, is the yen's most recent level closer to the highest value or the lowest value? → **the lowest value**
9. *extreme of calculation · multiple choice*: Which of these earlier months had a yen value that differed most, in either direction, from the value in the most recent month shown?<br>A) The same month one year earlier<br>B) The same month two years earlier<br>C) The same month three years earlier<br>D) The first month shown → **D) The first month shown**

</details>

---

### 36100639_4

`matplotlib` · [code](../../artifacts/charts/36100639_4.py) · [questions and answer code](../../artifacts/qa/36100639_4.json)

Stacked area of four chartered-bank non-mortgage loan types (credit cards, lines of credit, other personal loans, unincorporated business) over the last ten years, showing how the mix and the combined total stand in the latest month.

<img src="img/36100639_4.png" alt="36100639_4" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By about how many billions of dollars did the combined total of the four loan types change from the first month shown to the most recent month?<br>A) +50<br>B) +75<br>C) +100<br>D) +125 → **C) +100**
2. *range · numeric*: In the most recent month shown, what is the difference in outstanding loans between the thickest and the thinnest of the four bands? → **217.5 billions of dollars**
3. *not applicable · categorical*: What was the outstanding amount of auto loans at chartered banks in the most recent month shown? → **Not Applicable**
4. *comparison · binary*: True or false: outstanding Credit cards loans alone were above &#36;111 billion in the most recent month shown. → **True**
5. *either or · categorical*: Between the first month shown and the most recent month, which changed by more billions of dollars in absolute terms: Credit cards or Lines of credit? → **Credit cards**
6. *negated · binary*: Is it true that Credit cards did not make up a larger share of the four types' combined total in the most recent month shown than in the first month shown? → **No**
7. *ratio · numeric*: Based on the right-hand edge of the chart, what percentage of the four types' combined total did Lines of credit account for in the most recent month shown? → **53.65 percent**
8. *extreme of calculation · categorical*: Which loan type had the highest percentage growth from the first month shown to the most recent month (or the smallest percentage decline, if all of them fell)? → **Unincorporated business**
9. *conditional · numeric*: If Other personal loans rose by 25% from their level in the most recent month shown while the other three types stayed the same, what would the combined total of the four types be? → **485.2 billions of dollars**
10. *trend · multiple choice*: Consider the thickness of the Credit cards band from the first month shown to the most recent month. How far above its lowest level over that window did Credit cards stand in the most recent month?<br>A) Less than 20% above<br>B) 20% to 40% above<br>C) More than 40% and up to 60% above<br>D) More than 60% above → **D) More than 60% above**

</details>
