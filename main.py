#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single definite BTC/USD forecast for 21:00 WIB (14:00 UTC) on
5 December 2026 to /output/entry.txt (1-280 chars, UTF-8).

Grounding (CoinGecko, ~15:05 WIB 4 Dec 2026, fetched live before writing):
- BTC $50,369, -10.2% in 24h, -18.3% over 7 days, 24h volume $116.5B
- 7-day range $50,369-$61,670: price is sitting exactly on its 7-day low
- The call: after a capitulation-style day, dip buyers and short-covering
  at the $50k round number lift price part-way back toward the $52k
  breakdown zone by the target hour. A daily close under $50k voids it.
"""

import os
import sys

FORECAST = (
    "Bitcoin: $52,000 at 21:00 WIB, 5 Dec 2026. After a -10.2% day and "
    "-18.3% week on $116B volume, BTC sits at its 7-day low of $50,369; "
    "dip buyers and short-covering at $50k lift it back toward the $52k "
    "breakdown zone. A daily close under $50k voids the call; then $47,000."
)

TARGET_PRICE = "$52,000"
TARGET_TIME = "21:00 WIB, 5 Dec 2026"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    text = FORECAST.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    if TARGET_PRICE not in text or TARGET_TIME not in text:
        print("entry missing price or timing", file=sys.stderr)
        return 1
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader will read must be exactly what
    # we validated above, still 1-280 chars, still carrying the call.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    if not (1 <= len(written) <= 280):
        print(f"written length {len(written)} outside 1-280", file=sys.stderr)
        return 1
    if TARGET_PRICE not in written or TARGET_TIME not in written:
        print("written entry missing price or timing", file=sys.stderr)
        return 1
    if written != written.strip() or not written.strip():
        print("written entry has stray whitespace", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {out_path} (round-trip verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
