# solana-research-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Kyamii21/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Kyamii21/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun bounty "The Daily Solana Research Formula" —
a practical AI workflow formula that automates daily Solana market
research and alerting.

## The formula

`main.py` writes one 596-character formula to `/output/entry.txt`:

> DAILY SOL RESEARCH LOOP — 06:00 UTC. 1) PULL CoinGecko (SOL price, 24h volume), Helius (whales, new mints, DEX volume), Dune (TVL, fees), Santiment (social volume). 2) SCORE 0-100: 24h price change, volume z>2, whale inflow >$500k, sentiment >3 sigma; gpt-4o-mini lists top 3 drivers. 3) ALERT if score>=70 or SOL +-5%/1h: Telegram #sol-alerts + PagerDuty sev-2; dedup key=signal+symbol, 4h window, 6h cooldown, max 3/day. 4) QUIET DAY (score<30): log only; Sun 18:00 digest. 5) GUARDS: 60s timeout, 3 retries exp backoff, stale>15m flagged, missing feed triggers DATA GAP alert, cost cap $5/day.

The formula names its data sources, runs its daily checks in order,
sets real alert thresholds with routing and deduplication, and guards
the loop against rate limits, stale or missing data, and runaway cost —
so it survives a quiet Sunday as well as a violent one.

## How it works

`main.py` writes that single text to `/output/entry.txt`. Nothing
else: no network, no input, no dependencies beyond the Python
standard library.

Run it with:

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=noble-badger-70&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
