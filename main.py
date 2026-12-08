"""SOL 24h lowest-price call for the make.fun prediction bounty.

Market snapshot taken 2026-12-08 14:29 UTC (Binance SOL/USDT via Finnhub):
price 59.87, 24h range 58.68-62.23, Dec 6 low 56.49, Dec 5 low 53.02,
7d return about -18%. Daily ranges just printed 3.55 (Dec 8 so far),
4.03 (Dec 7) and 6.51 (Dec 6), so a 7-8% flush fits the tape.

Derivation: the bounce failed at the 24h high. Losing the 24h low
projects the range height downward (a measured move), which sweeps
the stop shelf under the Dec 6 low before any bounce can form.
The FOMC decision lands Dec 9 19:00 UTC, after this call's 24h
window, so the window holds pre-FOMC de-risking, not the decision.
"""

import os

RANGE_HIGH = 62.23  # 24h high: the bounce that failed
RANGE_LOW = 58.68  # 24h low: the breakdown trigger
DEC6_LOW = 56.49  # prior low whose stops sit underneath
WEEKLY_PCT = -18  # 7d return at snapshot time


def build_line() -> str:
    range_height = round(RANGE_HIGH - RANGE_LOW, 2)  # 3.55
    target = round(RANGE_LOW - range_height, 2)  # 55.13
    line = (
        f"${target:.2f} - short SOL's ${RANGE_LOW:.2f} breakdown: "
        f"failed ${RANGE_HIGH:.2f} bounce, ${range_height:.2f} measured "
        f"move sweeps Dec 6's ${DEC6_LOW:.2f} stops as {WEEKLY_PCT}% "
        f"weekly momentum meets pre-FOMC de-risking."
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
