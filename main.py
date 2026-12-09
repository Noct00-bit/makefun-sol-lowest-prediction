"""SOL 24h lowest-price call for the make.fun prediction bounty.

Final refresh, snapshot 2026-12-09 10:55 UTC (SOL/USDT, Finnhub):
price 60.54, 24h range 58.58-61.26, +1% over 24h, -17.5% over 7 days.
Daily ranges: Dec 8 2.58 (61.16-58.58), Dec 7 4.03 (62.97-58.94),
Dec 6 6.51 (63.00-56.49); 3-day average range 4.37. The FOMC decision
lands Dec 9 19:00 UTC, inside this call's 24h window.

Derivation (rally scenario): SOL reclaimed $60 into the decision, so
the likely low is the decision dip, not a breakdown flush. That dip
sweeps the $59.50 session low by 30% of the 3-day average range
(59.50 - 1.31 = 58.19) and stalls above the $58.02 support shelf,
well above Dec 6's $56.49 low.
"""

import os

PRICE_NOW = 60.54  # snapshot price, 2026-12-09 10:55 UTC
SESSION_LOW = 59.50  # today's session low the dip sweeps
DAILY_RANGES = (2.58, 4.03, 6.51)  # Dec 8, Dec 7, Dec 6 range widths
SWEEP_FRAC = 0.30  # FOMC dip depth as a share of the average range
SUPPORT = 58.02  # support shelf the dip stalls above


def build_line() -> str:
    avg_range = round(sum(DAILY_RANGES) / len(DAILY_RANGES), 2)  # 4.37
    sweep = round(SWEEP_FRAC * avg_range, 2)  # 1.31
    target = round(SESSION_LOW - sweep, 2)  # 58.19
    line = (
        f"${target:.2f} - SOL reclaimed ${PRICE_NOW:.2f} pre-FOMC; "
        f"tonight's 19:00Z dip sweeps the ${SESSION_LOW:.2f} session low "
        f"by ${sweep:.2f} (30% of its ${avg_range:.2f} range) "
        f"and stalls above ${SUPPORT:.2f} support."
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
