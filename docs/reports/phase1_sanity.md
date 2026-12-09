# Phase 1 sanity report

Generated 2026-12-06 by `python -m tempochart.sanity`.

Test sets drop each table's own most recent N months: `latest` = 0, `post_cutoff` = 8, `pre_cutoff` = 20. Eligible series are clean (non-null, non-suppressed, not terminated) in every period of the last 32 months (max offset 20 + lookback 12). Latest periods come from loading the actual chart frame.

## Latest period per test set

| table | title | latest | post_cutoff | pre_cutoff | eligible / all series | schema tokens | flags |
|---|---|---|---|---|---|---|---|
| 10100132 | Fisher commodity price index, United States dollar term | 2026-11 | 2026-03 | 2025-03 | 7 / 7 | 240 | SCHEMA_OUTDATED |
| 10100108 | Bank of Canada, assets and liabilities, at month-end | 2026-10 | 2026-02 | 2025-02 | 32 / 48 | 591 |  |
| 10100127 | Canada's official international reserves, millions of U | 2026-11 | 2026-03 | 2025-03 | 7 / 7 | 311 | SCHEMA_OUTDATED |
| 33100163 | Monthly average foreign exchange rates in Canadian doll | 2026-11 | 2026-03 | 2025-03 | 21 / 27 | 397 | SCHEMA_OUTDATED |
| 14100017 | Labour force characteristics by gender and detailed age | 2026-11 | 2026-03 | 2025-03 | 6,968 / 7,260 | 546 | SCHEMA_OUTDATED INCOMPLETE@latest |
| 14100223 | Employment and average weekly earnings (including overt | 2026-09 | 2026-01 | 2025-01 | 569 / 756 | 674 | SCHEMA_OUTDATED |
| 14100036 | Actual hours worked by industry, monthly, unadjusted fo | 2026-11 | 2026-03 | 2025-03 | 14,169 / 22,476 | 701 | SCHEMA_OUTDATED INCOMPLETE@latest |
| 14100058 | Unemployment by type of work sought and search method,  | 2026-11 | 2026-03 | 2025-03 | 2,147 / 3,861 | 533 | SCHEMA_OUTDATED INCOMPLETE@latest |
| 14100125 | Reason for leaving job during previous year, monthly, u | 2026-11 | 2026-03 | 2025-03 | 4,757 / 9,009 | 489 | SCHEMA_OUTDATED INCOMPLETE@latest |
| 14100065 | Employee wages by job permanency and union coverage, mo | 2026-11 | 2026-03 | 2025-03 | 5,870 / 5,940 | 487 | SCHEMA_OUTDATED |
| 16100011 | Manufacturing sales, by industry for 15 Selected Census | 2026-09 | 2026-01 | 2025-01 | 232 / 930 | 631 |  |
| 18100205 | New housing price index, monthly | 2026-10 | 2026-02 | 2025-02 | 120 / 120 | 545 |  |
| 18100266 | Industrial product price index, by product, monthly | 2026-10 | 2026-02 | 2025-02 | 380 / 394 | 1124 |  |
| 18100001 | Monthly average retail prices for gasoline and fuel oil | 2026-10 | 2026-02 | 2025-02 | 70 / 70 | 446 |  |
| 18100004 | Consumer Price Index, monthly, not seasonally adjusted | 2026-10 | 2026-02 | 2025-02 | 1,990 / 2,005 | 914 |  |
| 18100245 | Monthly average retail prices for selected products | 2026-10 | 2026-02 | 2025-02 | 1,209 / 1,308 | 680 | SCHEMA_OUTDATED |
| 20100085 | New motor vehicle sales, monthly | 2026-09 | 2026-01 | 2025-01 | 318 / 374 | 471 |  |
| 23100312 | Screened passenger traffic at the largest airports in C | 2026-10 | 2026-02 | 2025-02 | 53 / 54 | 389 | SCHEMA_OUTDATED |
| 24100050 | Non-resident visitors entering Canada, by country of re | 2026-09 | 2026-01 | 2025-01 | 1,138 / 2,802 | 539 | SCHEMA_OUTDATED |
| 25100015 | Electric power generation, monthly generation by type o | 2026-09 | 2026-01 | 2025-01 | 346 / 458 | 522 | SCHEMA_OUTDATED |
| 23100079 | Operating and financial statistics for major Canadian a | 2026-09 | 2026-01 | 2025-01 | 7 / 7 | 337 | SCHEMA_OUTDATED |
| 36100639 | Credit liabilities of households | 2026-09 | 2026-01 | 2025-01 | 100 / 100 | 691 |  |
| 20100056 | Monthly retail trade sales by province and territory | 2026-09 | 2026-01 | 2025-01 | 619 / 738 | 831 |  |
| 14100021 | Unemployment rate, participation rate, and employment r | 2026-11 | 2026-03 | 2025-03 | 6,682 / 8,250 | 541 | SCHEMA_OUTDATED INCOMPLETE@latest |
| 14100471 | Labour force characteristics of immigrants, three-month | 2026-11 | 2026-03 | 2025-03 | 3,708 / 3,816 | 632 | SCHEMA_OUTDATED INCOMPLETE@latest |

Total schema prompt tokens across tables: ~14,262.

## Data quality

| table | first period | suppressed rows (all history) | scalar factors |
|---|---|---|---|
| 10100132 | 1972-01 | 0.0% | units |
| 10100108 | 1935-01 | 6.8% | millions |
| 10100127 | 1951-01 | 0.0% | millions |
| 33100163 | 1981-05 | 8.0% | units |
| 14100017 | 1976-01 | 3.3% | thousands;units |
| 14100223 | 2001-01 | 18.8% | units |
| 14100036 | 1987-01 | 22.7% | thousands;units |
| 14100058 | 1976-01 | 33.7% | thousands |
| 14100125 | 1976-01 | 33.5% | thousands |
| 14100065 | 1997-01 | 0.5% | thousands;units |
| 16100011 | 2009-01 | 36.3% | thousands |
| 18100205 | 1981-01 | 16.4% | units |
| 18100266 | 1956-01 | 0.2% | units |
| 18100001 | 1979-01 | 0.0% | units |
| 18100004 | 1914-01 | 0.0% | units |
| 18100245 | 2017-01 | 0.0% | units |
| 20100085 | 1946-01 | 12.5% | thousands;units |
| 23100312 | 2019-01 | 0.0% | units |
| 24100050 | 1972-01 | 21.5% | units |
| 25100015 | 2008-01 | 23.5% | units |
| 23100079 | 1981-01 | 11.2% | thousands;units |
| 36100639 | 1990-01 | 1.4% | millions |
| 20100056 | 2017-01 | 12.9% | thousands |
| 14100021 | 1976-01 | 41.0% | thousands;units |
| 14100471 | 2006-03 | 4.6% | units |

## Flags

- **10100132**: SCHEMA_OUTDATED
- **10100127**: SCHEMA_OUTDATED
- **33100163**: SCHEMA_OUTDATED
- **14100017**: SCHEMA_OUTDATED INCOMPLETE@latest
- **14100223**: SCHEMA_OUTDATED
- **14100036**: SCHEMA_OUTDATED INCOMPLETE@latest
- **14100058**: SCHEMA_OUTDATED INCOMPLETE@latest
- **14100125**: SCHEMA_OUTDATED INCOMPLETE@latest
- **14100065**: SCHEMA_OUTDATED
- **18100245**: SCHEMA_OUTDATED
- **23100312**: SCHEMA_OUTDATED
- **24100050**: SCHEMA_OUTDATED
- **25100015**: SCHEMA_OUTDATED
- **23100079**: SCHEMA_OUTDATED
- **14100021**: SCHEMA_OUTDATED INCOMPLETE@latest
- **14100471**: SCHEMA_OUTDATED INCOMPLETE@latest

Flag legend: `tempochart/sanity.py` docstring.
