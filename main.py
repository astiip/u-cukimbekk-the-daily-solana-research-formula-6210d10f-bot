#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the daily Solana research loop formula to /output/entry.txt.
Standard library only.
"""

import os

ENTRY_TEXT = """SOLANA DAILY RESEARCH LOOP — 06:00 UTC.
1) PULL: Birdeye price+volume, Helius on-chain txns, SolanaFM validators, Santiment social volume.
2) SCORE: GPT-4o-mini ranks movers; flag SOL +/-5% in 24h, volume 3x 30-day avg, new mints over 50/day.
3) VERIFY: Dexscreener liquidity over $100k; RugCheck under 30 means skip.
4) ALERT: Telegram only for score 7/10+; dedupe token+signal 12h; 00-06 UTC digest only.
5) LOG: every alert to SQLite; weekly review kills signals under 40% hit rate.
GUARDS: Helius 10 req/s with backoff, 5-min cache; on API failure retry 3x, then page on-call and freeze alerts."""


def validate_entry(text):
    """Entry must be non-blank and 1-600 characters (competition gate)."""
    if not text or not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > 600:
        raise ValueError(f"entry text is {len(text)} chars, over the 600-char limit")
    return True


def main():
    validate_entry(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
