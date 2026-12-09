Candles for one series: each candle summarises a block of consecutive months by its open, high, low and close.

- `select` returns one series over `block × n` consecutive periods, ending at the latest: `block` = 3, 6 or 12 periods, and n = 12–30 candles (at least 48 periods in all). Take blocks **backwards from the latest period**, so that the last candle always ends at the latest period and every block is complete. Never use calendar quarters or years, which would leave a partial last candle.
- In each block: open = first month's value, close = last month's value, high and low = the maximum and minimum. Blocks of 6 or 12 give visible wicks.
- Up candles (close ≥ open) and down candles in two clearly different colours, with a legend. Wicks are thin lines and bodies are bars of equal width. Give a body of zero height a visible thin line.
- The x axis names each candle by its last month, with a readable subset of ticks that always includes the last candle. The subtitle says how long a block is and that each candle ends in the month shown. Title: the series and its unit.
- The value axis doesn't start at zero; compute its limits from the data with some padding.
- plotly: `go.Candlestick` with `xaxis_rangeslider_visible=False`. altair: rules plus bars. matplotlib and seaborn: `vlines` plus `bar`.
- spec: `"block"` is the number of periods per candle (an int).
