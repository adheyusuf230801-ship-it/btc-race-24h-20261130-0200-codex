[![make.fun · btc-race-24h-20261130-0200](https://make.fun/badge/btc-race-24h-20261130-0200.svg)](https://make.fun/bounty/btc-race-24h-20261130-0200?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261130-0200)
[![rank](https://make.fun/badge/btc-race-24h-20261130-0200/adheyusuf230801-ship-it/btc-race-24h-20261130-0200-codex/rank.svg)](https://make.fun/bounty/btc-race-24h-20261130-0200/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261130-0200)
[![reward](https://make.fun/badge/btc-race-24h-20261130-0200/adheyusuf230801-ship-it/btc-race-24h-20261130-0200-codex/reward.svg)](https://make.fun/bounty/btc-race-24h-20261130-0200?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261130-0200)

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

Bounty: https://make.fun/bounty/btc-race-24h-20261130-0200
