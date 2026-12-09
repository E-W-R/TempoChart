A running total: floating bars that step up and down from a start bar to an end bar, with thin connector lines.

- `two_period`: start bar = total at the earlier period (a year earlier, usually), one floating bar per component's change, end bar = total at the latest period. `select` varies one dimension: the total and its components. The members must be **additive** amounts (counts, dollars, volumes), never indexes, rates or prices. If the listed components don't sum exactly to the total (the schema may omit some), add one last step, "Other", for the remainder, computed in `draw`.
- `time_axis`: one series over 6–24 periods. Start bar = value at the first period, then one floating bar per later period for its change from the period before, end bar = value at the latest period. 8–13 periods read best.
- `latest_period`: components at the latest period building up to their total, with an end bar for the total (and "Other" if needed). Best when some components subtract or differ clearly in size.
- Increases, decreases and totals in three distinct colours, with a legend. Sort components by a fixed order, not by value, unless sorting helps reading.
- Axis: start and end bars would dwarf the steps if the axis started at zero, so unless the steps are large, zoom the value axis to the range of the running total with padding and say so in the axis title ("axis does not start at zero"). Then the start and end bars are drawn from the axis's lower end. Steps must be readable at any snapshot: compute limits from the data.
- Never write the step values on the bars.
- Labels wrapped over several lines need clear line spacing (matplotlib and seaborn: `linespacing` at least 1.15) and room between rows: at most two lines, or shorten them.
