# TempoChart scores (deterministic scorer)

Accuracy is over answered questions; unresolved answers count as wrong. `ruled` = decided by rulings.csv (hand or judge); `last line` = no <answer> tag, last line used.

Overall and by-answer-type results leave out `not_applicable` questions; the by-question-type table includes them.

Brackets: 95% percentile intervals from a chart-level bootstrap (10000 replicates; whole charts are redrawn, with all their questions).

| model | test set | answered | accuracy | 95% CI | correct | parse fail | last line | unresolved | ruled | scale err |
|---|---|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna-batch | latest | 1788/1788 |  89.2% | [87.2, 91.2] | 1595 | 0 | 4 | 0 | 1 | 0 |
| gpt-5.6-luna-batch | post_cutoff | 1788/1788 |  88.9% | [86.7, 90.9] | 1589 | 0 | 2 | 0 | 0 | 0 |
| gpt-5.6-luna-batch | pre_cutoff | 1788/1788 |  89.1% | [86.9, 91.2] | 1593 | 1 | 1 | 0 | 0 | 0 |
| muse-glimmer-30b-batch | latest | 1788/1788 |  77.7% | [74.9, 80.4] | 1389 | 0 | 0 | 0 | 0 | 0 |
| muse-glimmer-30b-batch | post_cutoff | 1788/1788 |  77.5% | [74.6, 80.3] | 1385 | 0 | 0 | 0 | 1 | 0 |
| muse-glimmer-30b-batch | pre_cutoff | 1788/1788 |  77.9% | [75.1, 80.6] | 1393 | 0 | 0 | 0 | 0 | 0 |

## Accuracy by answer type

| model | test set | numeric | binary | multiple_choice | categorical |
|---|---|---|---|---|---|
| gpt-5.6-luna-batch | latest | 86.5% [83.2, 89.7] (646) | 94.1% [91.6, 96.3] (405) | 90.8% [87.8, 93.6] (402) | 86.6% [82.6, 90.2] (335) |
| gpt-5.6-luna-batch | post_cutoff | 85.6% [82.1, 88.9] (646) | 95.6% [93.5, 97.3] (405) | 88.8% [85.5, 92.0] (402) | 87.2% [83.2, 90.8] (335) |
| gpt-5.6-luna-batch | pre_cutoff | 85.3% [82.0, 88.4] (646) | 94.6% [91.9, 96.8] (405) | 89.8% [86.4, 93.0] (402) | 89.0% [85.3, 92.3] (335) |
| muse-glimmer-30b-batch | latest | 69.3% [65.2, 73.5] (646) | 88.4% [85.0, 91.6] (405) | 78.1% [73.8, 82.5] (402) | 80.3% [76.0, 84.5] (335) |
| muse-glimmer-30b-batch | post_cutoff | 68.1% [63.7, 72.4] (646) | 91.9% [89.1, 94.3] (405) | 75.9% [71.3, 80.4] (402) | 80.0% [75.4, 84.5] (335) |
| muse-glimmer-30b-batch | pre_cutoff | 68.0% [63.4, 72.5] (646) | 90.4% [87.3, 93.3] (405) | 77.6% [73.3, 81.7] (402) | 82.4% [78.4, 86.2] (335) |

## Accuracy by question type (all question types)

| model | test set | comparison | conditional | either_or | extreme_of_calculation | negated | not_applicable | range | rank | ratio | trend |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gpt-5.6-luna-batch | latest | 94.5% (201) | 93.6% (204) | 90.6% (203) | 84.2% (203) | 90.1% (203) | 43.8% (203) | 88.6% (202) | 86.5% (200) | 89.2% (203) | 84.6% (169) |
| gpt-5.6-luna-batch | post_cutoff | 93.5% (201) | 95.6% (204) | 92.1% (203) | 85.2% (203) | 87.7% (203) | 40.9% (203) | 86.6% (202) | 85.0% (200) | 89.7% (203) | 83.4% (169) |
| gpt-5.6-luna-batch | pre_cutoff | 94.0% (201) | 94.6% (204) | 93.6% (203) | 83.7% (203) | 86.7% (203) | 44.8% (203) | 90.6% (202) | 86.5% (200) | 88.7% (203) | 82.2% (169) |
| muse-glimmer-30b-batch | latest | 83.1% (201) | 81.4% (204) | 90.1% (203) | 71.4% (203) | 79.3% (203) | 83.3% (203) | 74.8% (202) | 76.5% (200) | 64.5% (203) | 78.1% (169) |
| muse-glimmer-30b-batch | post_cutoff | 85.6% (201) | 83.8% (204) | 85.7% (203) | 71.4% (203) | 78.8% (203) | 84.2% (203) | 72.8% (202) | 76.0% (200) | 64.0% (203) | 79.3% (169) |
| muse-glimmer-30b-batch | pre_cutoff | 88.6% (201) | 83.8% (204) | 89.2% (203) | 75.4% (203) | 79.8% (203) | 83.7% (203) | 71.3% (202) | 73.5% (200) | 65.5% (203) | 73.4% (169) |

## Rules that decided the verdicts (all question types)

| rule | correct | wrong | unresolved |
|---|---|---|---|
| numeric_within_tol | 2990 | 0 | 0 |
| binary_first_word | 2247 | 183 | 0 |
| mc_letter | 2014 | 398 | 0 |
| numeric_outside_tol | 0 | 885 | 0 |
| member_exact | 782 | 0 | 0 |
| phrase_exact | 775 | 0 | 0 |
| na_phrase | 773 | 0 | 0 |
| na_gave_value | 0 | 441 | 0 |
| member_other_exact | 0 | 161 | 0 |
| period_exact | 89 | 0 | 0 |
| phrase_other_option | 0 | 73 | 0 |
| period_other | 0 | 62 | 0 |
| phrase_distinct_words | 22 | 0 | 0 |
| period_year_unique | 16 | 0 | 0 |
| period_month_ambiguous | 0 | 13 | 0 |
| ruling | 1 | 5 | 0 |
| period_month_unique | 5 | 0 | 0 |
| phrase_other_distinct_words | 0 | 4 | 0 |
| member_contains | 3 | 0 | 0 |
| member_other_contains | 0 | 2 | 0 |
| parse_failure_token_limit | 0 | 1 | 0 |
| said_none_or_neither | 0 | 1 | 0 |
