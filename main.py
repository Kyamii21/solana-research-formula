#!/usr/bin/env python3
"""Daily Solana research formula entry.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (1-600 chars).
Stdlib only, no network, no input files.
"""

import os
from pathlib import Path

FORMULA = (
    "DAILY SOL RESEARCH LOOP \u2014 06:00 UTC. 1) PULL CoinGecko (SOL price, "
    "24h volume), Helius (whales, new mints, DEX volume), Dune (TVL, fees), "
    "Santiment (social volume). 2) SCORE 0-100: 24h price change, volume z>2, "
    "whale inflow >$500k, sentiment >3 sigma; gpt-4o-mini lists top 3 "
    "drivers. 3) ALERT if score>=70 or SOL +-5%/1h: Telegram #sol-alerts + "
    "PagerDuty sev-2; dedup key=signal+symbol, 4h window, 6h cooldown, max "
    "3/day. 4) QUIET DAY (score<30): log only; Sun 18:00 digest. "
    "5) GUARDS: 60s timeout, 3 retries exp backoff, stale>15m flagged, "
    "missing feed triggers DATA GAP alert, cost cap $5/day."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(FORMULA, encoding="utf-8")
    print(f"wrote {len(FORMULA)} chars to {target}")


if __name__ == "__main__":
    main()
