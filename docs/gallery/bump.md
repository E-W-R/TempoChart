# Chart gallery: Bump

[Line (10)](line.md) · [Multi-line (9)](multi_line.md) · [Bar (9)](bar.md) · [Grouped bar (8)](grouped_bar.md) · [Stacked bar (9)](stacked_bar.md) · [Area (10)](area.md) · [Pie (8)](pie.md) · [Heatmap (11)](heatmap.md) · [Scatter (6)](scatter.md) · [Bubble (9)](bubble.md) · [Waterfall (9)](waterfall.md) · [Histogram (9)](histogram.md) · [Dumbbell (9)](dumbbell.md) · [Combo (8)](combo.md) · [Box (9)](box.md) · [Radar (8)](radar.md) · [Rose (8)](rose.md) · [Treemap (8)](treemap.md) · [Funnel (5)](funnel.md) · [Candlestick (4)](candlestick.md) · [Map (8)](map.md) · [Diverging bar (9)](diverging_bar.md) · **Bump (9)** · [Ridgeline (8)](ridgeline.md)

Every bump chart as drawn at the `latest` test set, built 7 December 2026. Open **Questions** under a chart for its questions and their answers at this test set.

---

### 10100132_7

`altair` · [code](../../artifacts/charts/10100132_7.py) · [questions and answer code](../../artifacts/qa/10100132_7.json)

The rank of five commodity groups and the all-commodities total by Fisher price index, in the same month of each of the last 14 years, so readers can see which groups sit above the total now and which have moved up or down.

<img src="img/10100132_7.png" alt="10100132_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *comparison · binary*: True or false: in the most recent year shown, the ranks of Energy and Forestry were exactly 3 place(s) apart. → **True**
2. *extreme of calculation · numeric*: Comparing each line's rank in the first year shown with its rank in the most recent year, what is the largest number of places that any line moved, whether up or down? → **1 places**
3. *range · multiple choice*: Over the last 10 years shown, ending with the most recent, how many places separate the best and worst ranks held by Energy?<br>A) 0<br>B) 1<br>C) 2<br>D) 3 → **A) 0**
4. *either or · categorical*: Looking at where Total (all) sits in the most recent year shown, are there more lines above it or more lines below it? → **more lines above it**
5. *ratio · numeric*: Of all the years shown, from the first through the most recent, in what percentage was Energy ranked above Metals &amp; minerals? → **100 percent**
6. *conditional · binary*: If Total (all) moved up 2 place(s) from its rank in the most recent year shown, would that be a better rank than it held in any of the earlier years shown? → **Yes**
7. *not applicable · categorical*: What rank did the "Total excluding energy" line hold in the most recent year shown? → **Not Applicable**
8. *trend · numeric*: Counting back from and including the most recent year shown, for how many consecutive years shown has Fish held the same rank as it does in the most recent year? → **12 periods**
9. *trend · multiple choice*: How did Forestry's rank in the most recent year compare with its rank in the first year shown?<br>A) It had moved up<br>B) It had moved down<br>C) It was at the same rank → **C) It was at the same rank**
10. *rank · categorical*: Which line occupies third place in the most recent year shown? → **Metals &amp; minerals**

</details>

---

### 14100021_9

`seaborn` · [code](../../artifacts/charts/14100021_9.py) · [questions and answer code](../../artifacts/qa/14100021_9.json)

Bump chart ranking the ten provinces by the unemployment rate of non-students aged 15 to 29, in the same month of each of the last 10 years, so the latest ranking can be read and compared with earlier years.

<img src="img/14100021_9.png" alt="14100021_9" width="640">

<details>
<summary><b>Questions (9)</b></summary>

1. *trend · multiple choice*: How did Ontario's position in the ranking change from the previous year shown to the most recent one?<br>A) It moved up (closer to rank 1)<br>B) It moved down (further from rank 1)<br>C) It kept the same rank → **A) It moved up (closer to rank 1)**
2. *trend · numeric*: Following the Alberta line from the first year shown to the most recent, in how many years did it move up to a rank closer to 1 than in the year shown just before? → **3 periods**
3. *conditional · numeric*: Considering only the provinces ranked 1 to 5 in the most recent year shown, how many of them were ranked further from 1 in the first year shown than they are now? → **3 provinces**
4. *range · multiple choice*: Across all the years shown, up to and including the most recent, how many places separate Saskatchewan's best rank (closest to 1) from its worst rank?<br>A) 6<br>B) 7<br>C) 8<br>D) 9 → **A) 6**
5. *ratio · numeric*: In what percentage of the years shown, up to and including the most recent, was Nova Scotia ranked above Alberta (that is, closer to rank 1)? → **50 percent**
6. *negated · binary*: Is it true that neither Nova Scotia nor New Brunswick is ranked in the top three (ranks 1 to 3) in the most recent year shown? → **Yes**
7. *comparison · binary*: True or false: in the most recent year shown, the ranks of Manitoba and British Columbia were more than 6 place(s) apart. → **False**
8. *extreme of calculation · numeric*: Comparing each province's rank in the previous year shown with its rank in the most recent year, what is the largest number of places that any one province moved, whether up or down? → **7 places**
9. *not applicable · categorical*: What was the unemployment rate, in percent, of non-students aged 15 to 29 in Quebec in the most recent year shown? → **Not Applicable**

</details>

---

### 14100223_7

`plotly` · [code](../../artifacts/charts/14100223_7.py) · [questions and answer code](../../artifacts/qa/14100223_7.json)

A bump chart of ten Canadian industries ranked by payroll employment in the same month of each of the last 10 years, where close-sized industries overtake each other and the latest ranking is highlighted and labelled directly.

<img src="img/14100223_7.png" alt="14100223_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · categorical*: Considering only the industries that moved up in rank between the first year shown and the most recent year, which one is ranked highest in the most recent year? → **Education**
2. *rank · multiple choice*: Which industry holds eighth place in the most recent year shown?<br>A) Transport &amp; warehousing<br>B) Finance &amp; insurance<br>C) Wholesale trade<br>D) Admin. support &amp; waste mgmt → **B) Finance &amp; insurance**
3. *not applicable · categorical*: What was the rank of the Retail trade industry in the most recent year shown? → **Not Applicable**
4. *either or · categorical*: In the most recent year shown, which is placed nearer the top of the ranking: Finance &amp; insurance or Wholesale trade? → **Finance &amp; insurance**
5. *trend · numeric*: Take the industry ranked third in the most recent year shown. For how many consecutive years shown, up to and including the most recent one, has it held third place? → **3 periods**
6. *extreme of calculation · numeric*: Comparing each industry's rank in the first year shown with its rank in the most recent year, what is the largest number of places that any industry moved, in either direction? → **2 places**
7. *negated · binary*: True or false: fewer than 10 of the industries shown are not in the same rank in the most recent year as they were in the first year shown. → **True**
8. *trend · multiple choice*: How did the rank of Transport &amp; warehousing change from the previous year shown to the most recent one?<br>A) It moved up<br>B) It moved down<br>C) It stayed at the same rank → **C) It stayed at the same rank**
9. *ratio · numeric*: Counting every year from the first one shown to the most recent, in what percentage of the years did Accommodation &amp; food rank above Public admin.? → **50 percent**
10. *comparison · binary*: Is Professional, scientific, tech. at least 5 places above Admin. support &amp; waste mgmt in the most recent year shown? → **No**

</details>

---

### 16100011_7

`matplotlib` · [code](../../artifacts/charts/16100011_7.py) · [questions and answer code](../../artifacts/qa/16100011_7.json)

A bump chart ranks eight mid-to-large metropolitan areas by total manufacturing sales in the same month of each of the last 10 years, so questions can ask who ranks where now and who climbed or slipped against earlier years.

<img src="img/16100011_7.png" alt="16100011_7" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: Counting every period shown up to and including the most recent one, was Windsor ranked above Québec in at least half of them or in fewer than half of them? → **fewer than half of them**
2. *conditional · binary*: If Kitch.-Camb.-Waterloo moved up by 1 place(s) from its rank in the most recent month shown, would it match or beat the best rank it has held in any of the periods shown? → **Yes**
3. *negated · numeric*: How many of the metro areas shown do not hold the same rank in the most recent month as they did in the first month shown? → **5 metro areas**
4. *comparison · binary*: True or false: in the most recent month shown, Calgary is ranked above both Winnipeg and Kitch.-Camb.-Waterloo. → **False**
5. *trend · numeric*: Following the Calgary line from the first period shown to the most recent one, how many times did its rank differ from its rank in the period just before? → **4 times**
6. *not applicable · categorical*: What was the dollar value of Hamilton's manufacturing sales in the most recent month shown? → **Not Applicable**
7. *range · numeric*: Over the last 8 periods shown, ending with the most recent one, how many places separate Windsor's best rank from its worst rank? → **3 places**
8. *rank · categorical*: Which metro area holds fifth place in the most recent month shown? → **Hamilton**
9. *extreme of calculation · multiple choice*: Taking each metro area's change in rank between the first month shown and the most recent month, what is the largest number of places that any of them moved, in either direction?<br>A) 1<br>B) 2<br>C) 3<br>D) 4 → **B) 2**
10. *trend · multiple choice*: Compared with the same month a year earlier, what happened to Québec's rank in the most recent month shown?<br>A) It moved up<br>B) It moved down<br>C) It stayed the same → **A) It moved up**

</details>

---

### 18100004_9

`altair` · [code](../../artifacts/charts/18100004_9.py) · [questions and answer code](../../artifacts/qa/18100004_9.json)

Bump chart of the ten provinces ranked by their transportation price index over the latest 13 months, so readers can see each province's current rank and how it compares with a year earlier.

<img src="img/18100004_9.png" alt="18100004_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *conditional · numeric*: Considering only the provinces that were in the top five (ranks 1 to 5) in the first month shown, what is the average of their ranks in the most recent month shown? → **4 rank**
2. *trend · binary*: True or false: from the first month shown to the most recent one, Nova Scotia's rank differed from its rank in the month before on at least 4 occasion(s). → **True**
3. *extreme of calculation · numeric*: Comparing each province's rank in the first month shown with its rank in the most recent month, what is the largest number of places that any one province moved, whether up or down? → **6 places**
4. *negated · numeric*: How many provinces were never ranked higher (closer to rank 1) in any earlier month shown than they are in the most recent month? → **6 provinces**
5. *trend · multiple choice*: How does Brit. Columbia's position in the most recent month compare with its position in the first month shown?<br>A) It moved up (closer to rank 1)<br>B) It moved down (further from rank 1)<br>C) It is at the same rank → **B) It moved down (further from rank 1)**
6. *ratio · numeric*: Counting all months shown, including the most recent one, in what percentage of them did New Brunswick hold the same rank as it holds in the most recent month? → **15.38 percent**
7. *comparison · binary*: Is it the case that Saskatchewan and Alberta were more than 8 place(s) apart in the ranking in the most recent month shown? → **No**
8. *either or · categorical*: Disregarding their order, are the provinces occupying ranks 1 to 3 in the most recent month the same set of provinces as in the first month shown, or a different set of provinces? Answer "the same set of provinces" or "a different set of provinces". → **a different set of provinces**
9. *rank · multiple choice*: Of the four provinces listed below, which one is second highest in the ranking in the most recent month shown?<br>A) Ontario<br>B) Quebec<br>C) P.E. Island<br>D) Manitoba → **D) Manitoba**
10. *not applicable · categorical*: What was the transportation price index value of the top-ranked province in the most recent month shown? → **Not Applicable**

</details>

---

### 18100205_8

`altair` · [code](../../artifacts/charts/18100205_8.py) · [questions and answer code](../../artifacts/qa/18100205_8.json)

Ranks nine metropolitan areas by the house-only new housing price index in the same month of each of the last eight years, so the latest ranks can be read and compared with earlier ones.

<img src="img/18100205_8.png" alt="18100205_8" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · multiple choice*: By how many places did Edmonton's rank change from the first month shown to the most recent month (a plus sign means it moved up towards rank 1, a minus sign means it moved down)?<br>A) +0<br>B) +1<br>C) +2<br>D) +3 → **A) +0**
2. *range · numeric*: Across all the months shown, from the first to the most recent, how many places separate Toronto's best rank from its worst rank? → **2 places**
3. *comparison · binary*: True or false: in the most recent month shown, the ranks of Halifax and Hamilton differed by 4 or more. → **False**
4. *rank · categorical*: Focusing on the most recent month shown, which city holds rank 3? → **Calgary**
5. *trend · numeric*: Compared with the first month shown, how many of the cities had moved down to a worse rank by the most recent month? → **3 cities**
6. *ratio · numeric*: Of all the months shown, from the first up to and including the most recent, in what percentage was Québec ranked above Vancouver? → **62.5 percent**
7. *either or · categorical*: Is Halifax's rank in the most recent month shown the same or different compared with its rank in the same month a year earlier? → **the same**
8. *negated · binary*: True or false: in no earlier month shown did Victoria hold a worse rank than it does in the most recent month. → **False**
9. *not applicable · categorical*: What was Montréal's rank in the most recent month shown? → **Not Applicable**
10. *conditional · multiple choice*: Considering only the cities that were ranked 4 or better in the first month shown, how many of them are also ranked 4 or better in the most recent month?<br>A) None or one<br>B) Two<br>C) Three<br>D) Four or more → **B) Two**

</details>

---

### 24100050_6

`plotly` · [code](../../artifacts/charts/24100050_6.py) · [questions and answer code](../../artifacts/qa/24100050_6.json)

Bump chart of how eight mid-sized world regions of residence rank by visitors entering Canada in each of the last 13 months, so the latest ranking can be compared with the previous month and the same month a year earlier.

<img src="img/24100050_6.png" alt="24100050_6" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *trend · numeric*: Following the Cent./East. Europe line from the first month shown to the most recent one, in how many months was its rank different from its rank in the month just before? → **1 periods**
2. *negated · binary*: True or false: Southeast Asia did not rank among the top 4 regions in the most recent month shown. → **True**
3. *trend · multiple choice*: How does Australasia's rank in the most recent month shown compare with its rank in the first month shown?<br>A) It moved up<br>B) It moved down<br>C) It is the same → **C) It is the same**
4. *ratio · numeric*: Counting every month from the first shown through the most recent one, in what percentage of them did Southern Europe hold a better rank than South America? → **30.77 percent**
5. *range · numeric*: Over the last 8 months shown, ending with the most recent one, how many places separate the Caribbean's best rank from its worst rank? → **3 places**
6. *not applicable · categorical*: What was Southern Asia's rank in the most recent month shown? → **Not Applicable**
7. *conditional · categorical*: Considering only the regions that hold ranks 1 to 4 in the most recent month shown, which one had the worst rank in the first month shown? → **Southern Europe**
8. *rank · multiple choice*: Take the region that ranked sixth six months before the most recent month shown. What rank does it hold in the most recent month?<br>A) 4<br>B) 5<br>C) 6<br>D) 7 → **D) 7**
9. *comparison · binary*: In the most recent month shown, did the Middle East rank above both the Caribbean and Cent./East. Europe? → **No**
10. *extreme of calculation · numeric*: Based on each region's move between the previous month and the most recent month shown, up or down, what is the largest number of places that any one region moved? → **2 places**

</details>

---

### 33100163_9

`plotly` · [code](../../artifacts/charts/33100163_9.py) · [questions and answer code](../../artifacts/qa/33100163_9.json)

A bump chart ranks nine lower-priced currencies by their Canadian-dollar value in the same month of eight successive years, so readers can ask where each one stands now and which ones have overtaken others.

<img src="img/33100163_9.png" alt="33100163_9" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *range · numeric*: Over the last 5 months shown, ending with the most recent one, how many places separate the Turkish lira's best rank from its worst rank? → **2 places**
2. *trend · numeric*: From the first month shown to the most recent one, how many times did the South African rand's rank differ from its rank in the month shown just before? → **3 periods**
3. *extreme of calculation · numeric*: Count the different ranks each currency has held across all months shown, up to and including the most recent. What is the largest such count for any single currency? → **6 ranks**
4. *comparison · binary*: True or false: in the most recent month shown, the Peruvian new sol stands exactly 5 places above the Mexican peso. → **False**
5. *conditional · categorical*: Considering only the currencies that hold a worse rank in the most recent month shown than in the first month shown, which one is ranked closest to the top in the most recent month? → **Turkish lira**
6. *rank · multiple choice*: Which currency occupies sixth place in the most recent month shown?<br>A) South African rand<br>B) Swedish krona<br>C) Mexican peso<br>D) Norwegian krone<br>E) Turkish lira → **A) South African rand**
7. *ratio · numeric*: Of all the months shown, up to and including the most recent, in what percentage did the Norwegian krone hold a better rank than the Swedish krona? → **50 percent**
8. *not applicable · categorical*: What rank did the Indian rupee hold in the most recent month shown? → **Not Applicable**
9. *negated · binary*: Is it true that no currency other than the Turkish lira moved down in rank from the previous month shown to the most recent one? → **No**
10. *trend · multiple choice*: Focusing on the Chinese renminbi, for how many consecutive months shown, counting back from and including the most recent one, has it held its current rank?<br>A) 6<br>B) 7<br>C) 8<br>D) 9 → **B) 7**

</details>

---

### 36100639_5

`seaborn` · [code](../../artifacts/charts/36100639_5.py) · [questions and answer code](../../artifacts/qa/36100639_5.json)

A bump chart ranks seven kinds of Canadian household credit by amount owed, in the same month of nine consecutive years, so readers can see where each type ranks in the latest month and which moved up or down.

<img src="img/36100639_5.png" alt="36100639_5" width="640">

<details>
<summary><b>Questions (10)</b></summary>

1. *either or · categorical*: From the first month shown to the most recent one, did the majority of the seven credit types change rank or keep the same rank? → **keep the same rank**
2. *range · numeric*: Count each credit type's move in rank from the first month shown to the most recent month as positive if it moved up and negative if it moved down. How many places separate the highest and lowest of these seven changes? → **2 places**
3. *negated · binary*: True or false: in no earlier month shown was Credit cards (banks) ranked higher (closer to 1) than it was in the most recent month shown. → **True**
4. *trend · multiple choice*: How does the rank of Other personal loans (banks) in the most recent month shown compare with its rank in the first month shown?<br>A) It moved up<br>B) It moved down<br>C) It is the same → **C) It is the same**
5. *ratio · numeric*: Counting every month shown, including the most recent, in what percentage of them did Off balance-sheet NHA-MBS hold the same rank as it holds in the most recent month? → **100 percent**
6. *not applicable · categorical*: What rank did residential mortgages held by chartered banks have in the most recent month shown? → **Not Applicable**
7. *extreme of calculation · numeric*: For each credit type, consider the number of places between its best and worst rank over the last 5 months shown, ending with the most recent. What is the largest such number among the seven types? → **1 places**
8. *comparison · binary*: True or false: in the most recent month shown, the difference in rank between Auto loans (banks) and Unincorporated business (banks) was exactly 3. → **False**
9. *conditional · categorical*: Considering only the credit types whose labels are marked "(banks)", which one is third from the top in the most recent month shown? → **Lines excl. home equity (banks)**
10. *trend · multiple choice*: Going from each month shown to the next, from the first through to the most recent, in how many of these steps did at least one credit type change rank?<br>A) 0<br>B) 1<br>C) 2<br>D) 3 → **B) 1**

</details>
