#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

The call: SOL bottoms at $51.75. The security-selloff cascade sweeps the
Dec 4 $52.00 low as the -17% weekly slide breaks its last support.

Market facts behind the call (2026-12-08, ~22:15 WIB):
  * SOL ~$59.69-59.90, 24h range $58.62-$62.20, today's low $58.68
  * Dec 7 low $58.94, Dec 6 low $56.49, Dec 5 low $53.02, Dec 4 low $52.00
  * Down 17% over 7 days in a crypto security selloff, below all daily
    moving averages; competitor entries cluster $53.00-$57.40.
  * $51.75 sits below the whole cluster and below the Dec 4 $52.00 low,
    the last support the slide has not yet swept.
"""

import os
import sys

ENTRY = (
    "SOL bottoms at $51.75 \u2014 the security-selloff cascade sweeps "
    "the Dec 4 $52.00 low as the -17% weekly slide breaks its last support."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)

    line = ENTRY.strip()
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        print(
            f"error: entry is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    # Post-write re-read guard: what lands on disk must be exactly the
    # line, one line, within the gate's 1-180 character window.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line + "\n":
        print("error: re-read guard failed", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(written.rstrip("\n")) <= MAX_CHARS:
        print("error: re-read length guard failed", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
