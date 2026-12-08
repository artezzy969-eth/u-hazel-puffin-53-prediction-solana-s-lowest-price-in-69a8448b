# Prediction: Solana's Lowest Price in the Next 24 Hours

A program whose output is one short line: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words on why.

## The line

> SOL bottoms at $51.75 — the security-selloff cascade sweeps the Dec 4 $52.00 low as the -17% weekly slide breaks its last support.

130 characters, one line. Bolder than the $53.00–$57.40 cluster: it names one
exact price to the cent, below the Dec 4 $52.00 low — the last support the
-17% weekly security selloff has not yet swept.

## What the program does

`main.py` (Python 3.13, standard library only) writes that line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then
re-reads the file to verify what landed on disk is exactly the line.

Guards: single line, 1–180 characters, UTF-8, and a post-write re-read
check that fails loudly if the file differs.

## How to run

```sh
python3 main.py
```

## Bounty

https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
