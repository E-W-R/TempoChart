Two dots per category joined by a line, for 4–12 categories.

- `two_period`: the dots are the same category at an earlier period and at the latest period. `select` varies one dimension (the category) and returns both periods.
- `latest_period`: the dots are two members of a second dimension (men / women, union / non-union, two products) at the latest period.
- Categories on the y axis, sorted (by the latest value, or in a natural order such as age), values on a shared x axis. The axis need not start at zero: choose limits from the data so that the gaps are readable.
- The two dots have clearly different colours, and different shapes or fills, with a legend naming them. For `two_period` the legend gives the periods, with the latest one the most prominent.
- All categories share one unit and comparable magnitudes. One huge category squeezes the others together, so leave it out, or use a log axis with readable ticks.
