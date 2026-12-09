"""SOL 24h lowest-price call for the make.fun prediction bounty.

Round-2 refresh, snapshot 2026-12-09 ~00:00 UTC (SOL/USDT, Finnhub and
CoinGlass): price about 59.80, 24h range 58.54-61.14 (width 2.60),
+1% over 24h but -17.5% over 7 days. Daily lows: Dec 8 58.58,
Dec 7 58.94, Dec 6 56.49, Dec 5 53.02. The FOMC decision lands
Dec 9 19:00 UTC, inside this call's 24h window.

Derivation: price is ranging sideways above the 58.54 low into the
decision, so the likely low is the event wick, not a breakdown flush.
That wick sweeps the 58.54 stops by half the compressed 2.60 range
(58.54 - 1.30 = 57.24), where the 57.14 support shelf sits just above
Dec 6's 56.49 low and its demand zone.
"""

import os

RANGE_HIGH = 61.14  # 24h high
RANGE_LOW = 58.54  # 24h low: the stop shelf the wick sweeps
SUPPORT = 57.14  # support shelf under the sweep
DEC6_LOW = 56.49  # Dec 6 low the shelf protects


def build_line() -> str:
    range_width = round(RANGE_HIGH - RANGE_LOW, 2)  # 2.60
    target = round(RANGE_LOW - range_width / 2, 2)  # 57.24
    line = (
        f"${target:.2f} - SOL holds ${RANGE_LOW:.2f} pre-FOMC; "
        f"the 19:00Z wick sweeps that low by half its ${range_width:.2f} "
        f"range, then ${SUPPORT:.2f} support halts it above "
        f"Dec 6's ${DEC6_LOW:.2f}."
    )
    assert 1 <= len(line) <= 180, len(line)
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_line())


if __name__ == "__main__":
    main()
