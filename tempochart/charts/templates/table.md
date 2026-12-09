## Table

$schema

## Chart slots

$slots

## Constraints for this table

- $n_slots different `CHART_TYPE`s, with at least one `time_axis` and at least one `latest_period` chart.
- At least one `time_axis` chart reaches back several years or more, as far as its series allow, unless the History line rules that out.
- Chart types written so far across the benchmark ($n_done charts over $n_tables_done tables): $type_counts. When several types suit this table equally well, prefer the under-used ones. Don't force a type the table can't support well.
