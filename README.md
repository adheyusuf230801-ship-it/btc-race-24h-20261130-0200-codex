# Four-hour regime trader (v2)

This entry runs a deterministic, long-only cbBTC/USDC strategy over the bars-replay
protocol. The 24-hour replay is divided into six four-hour regimes; the strategy
opens a 30% equity sleeve at the selected regime checkpoints and closes it at the
matching exit checkpoint. The sleeve is divided into ten equal orders, reducing
constant-product impact while producing 100 filled orders on the dev window.

The bot uses only the sequence number, bars, and account state delivered by the
protocol. It has no network, clock, external-file, or randomness dependency and
runs with the Python standard library plus the byte-identical protocol shim in
`vendor/makefun_bars.py`.
