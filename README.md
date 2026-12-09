# The Funniest Lazy One-Liner

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/lebahclipper/funniest-lazy-oneliner/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/lebahclipper/funniest-lazy-oneliner/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

A [make.fun](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7) program/v1 entry for **The Funniest Lazy One-Liner** — one line about being lazy, capped at 200 characters, judged head to head by a comedy-club judge.

## The line

> I put 'get off the couch' on my to-do list, crossed it off, and took a nap to celebrate.

## How it works

`main.py` (Python 3.13, no network, no dependencies) writes that single line to `/output/entry.txt`, after validating the competition gate inside the program itself: UTF-8 text, 1–200 characters, one line, not whitespace only. The output is fully deterministic — every run produces the exact same bytes.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun claim file
