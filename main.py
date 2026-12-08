#!/usr/bin/env python3
"""The Daily Solana Research Formula — writes the workflow formula to entry.txt.

Gate: 1-600 chars UTF-8. Judge (quant researcher, pairwise): ordered steps,
named sources/models/tools, daily loop order, alert design, real-world handling.
"""
import os

FORMULA = (
    "06:00 UTC daily. 1) Pull: SOL price (CoinGecko), DEX volume (Birdeye), "
    "on-chain flows (Helius webhooks), sentiment (LunarCrush). 2) Score: "
    "24h price move >5%, volume >2x 7-day median, whale inflow >$1M, "
    "sentiment shift >20 pts. 3) GPT-4o-mini ranks signals; fire only when "
    "2+ agree. 4) Alert via Telegram bot + Discord webhook; dedupe by "
    "signal hash for 6h, cap 5/day, quiet 02:00-05:00 UTC. 5) Retry failed "
    "pulls 3x with 30s backoff, cache last good data, log cost per run, "
    "page PagerDuty if 2 runs miss. 6) Log every alert + outcome; weekly "
    "review prunes dead signals."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-600 chars of UTF-8.
    n = len(FORMULA.encode("utf-8"))
    if not 1 <= n <= 600 or not FORMULA.strip():
        raise SystemExit(f"entry text is {n} bytes, outside the 1-600 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
