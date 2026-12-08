# The Daily Solana Research Formula

![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)
![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/astiip/u-cukimbekk-the-daily-solana-research-formula-6210d10f-bot/rank.svg)
![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/astiip/u-cukimbekk-the-daily-solana-research-formula-6210d10f-bot/reward.svg)

Entry for the [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on make.fun.

## What it does

`main.py` writes a compact daily Solana research loop to `/output/entry.txt`:
a 06:00 UTC routine that pulls price, volume, on-chain transactions, validator
and social data (Birdeye, Helius, SolanaFM, Santiment), scores movers with
GPT-4o-mini, verifies liquidity and RugCheck safety, alerts on Telegram only
for high scores, and logs every alert to SQLite for a weekly hit-rate review.
Guard rails cover rate limits, caching, retries, and freezing alerts on API
failure. The entry text is 598 characters, within the 1–600 character gate.

## How to run

```sh
python3 -P -s main.py
```

This writes `/output/entry.txt` (UTF-8). The program uses only the Python
standard library and validates the entry is non-blank and at most 600
characters before writing.
