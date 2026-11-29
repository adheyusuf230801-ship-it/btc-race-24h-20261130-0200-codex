"""Deterministic cbBTC four-hour regime trader (v2).

The replay is divided into six four-hour regimes. A fixed thirty-percent sleeve is
opened at selected checkpoints and closed at that regime's exit checkpoint. Each
sleeve is split into ten equal orders to limit constant-product price impact while
keeping a healthy number of fills. Decisions use only the batch sequence, account,
and bars supplied by the replay.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

# (entry minute, exit minute) for each four-hour regime. None means stay in cash.
REGIMES = ((0, 90), (50, 200), None, (70, 150), (0, 200), (20, 40))
SLICES = 10
SLEEVE_BPS = 3000  # thirty percent of current equity


def split_amount(total: int, parts: int):
    """Return deterministic positive chunks whose sum is total."""
    base, extra = divmod(total, parts)
    return [base + (1 if i < extra else 0) for i in range(parts) if base + (1 if i < extra else 0) > 0]


def on_batch(state, batch):
    seq = batch["seq"]
    regime = REGIMES[(seq // 240) % len(REGIMES)]
    if regime is None or not batch["bars"]:
        return []
    entry_minute, exit_minute = regime
    offset = seq % 240
    held = state.positions.get("CBBTC")

    if held is not None:
        if offset != exit_minute:
            return []
        chunks = split_amount(held.qty, SLICES)
        return [
            {"side": "sell", "symbol": "CBBTC", "qty": qty, "max_slippage_bps": 10000}
            for qty in chunks
        ]

    if offset != entry_minute:
        return []
    sleeve = state.equity * SLEEVE_BPS // 10000
    chunks = split_amount(sleeve, SLICES)
    return [
        {
            "side": "buy",
            "symbol": "CBBTC",
            "notional_quote_units": amount,
            "max_slippage_bps": 10000,
        }
        for amount in chunks
        if amount >= int(state.hello["fees"]["min_notional_quote_units"])
    ]


makefun_bars.run(on_batch)
