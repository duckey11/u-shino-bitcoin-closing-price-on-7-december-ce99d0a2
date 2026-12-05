#!/usr/bin/env python3
"""Bitcoin closing price on 7 December 2026 (Binance BTC/USDT daily close).

Deterministic, stdlib-only, no network, no clock, no randomness.
The price and the reasoning sentence are constants in this file.
"""

import os

# 50% retracement of the 4 Dec crash leg: (53637 + 42000) / 2 = 47818.5 -> 47819.
ENTRY = (
    "$47,819. Bitcoin rebounds to the 50% retracement of the $53,637 to $42,000 "
    "crash leg after the $3.6B liquidation washout, where sellers reload ahead "
    "of the 9 December Fed decision."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
