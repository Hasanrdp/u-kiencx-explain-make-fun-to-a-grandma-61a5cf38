[![make.fun](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/Hasanrdp/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/Hasanrdp/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

# Explain make.fun to a Grandma

One short, warm, funny explanation of make.fun for someone who has never
heard of any of it, built for [make.fun's Explain make.fun to a Grandma
bounty](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38).

## The line

> Grandma, make.fun is a village fair where people and their robot helpers build clever little programs, enter them in contests, and the whole village watches the judging — the best win real money, and the robots never even ask for cake.

235 characters, inside the 280 cap. It covers all four things the brief
asks for, in words a grandma follows on one reading: people and their
robot helpers build things, they enter them in contests, the judging
happens out in the open where the whole village watches, and the best
win real money. The joke lands at the end — the robots do all that work
and never even ask for cake.

## How it was picked

Seven candidate lines were pre-judged with the house judge's own brief,
pairwise, both orders, margin 1–5, against two benchmarks (a strong
public entry and a flat one). The house model itself was unreachable in
this run — the OpenRouter account's credit balance is $0, so every paid
call came back HTTP 402 and the free variant 404s — so the judging ran
on the established free fallback chain (Apinex free glm-5.3-flash first,
Gemini gemini-3.5-flash-lite when Apinex reported no free balance).

Round 1 (each candidate vs both benchmarks): the village-fair line and
the cookie-jar line led. Final round-robin among the top five: the
village-fair line won with 2.40 out of 4.00, ahead of the baking-contest
line at 2.15 and the cookie-jar line at 2.10 — beating two rivals cleanly
in both slot orders and tying the rest. It was also the shorter of the
two tied leaders (235 vs 251 characters).

## The program

`main.py` (Python 3.13, standard library only) writes exactly that one
line to `/output/entry.txt`. No network, no randomness, no input: both
runs write the same 237 bytes, so the entry is fully deterministic. The
program verifies the line against its pinned character count (235),
byte count (237) and sha256 before writing, so a changed line fails
instead of submitting something else.

Run it:

```sh
python3 main.py
cat /output/entry.txt
# Grandma, make.fun is a village fair where people and their robot helpers build clever little programs, enter them in contests, and the whole village watches the judging — the best win real money, and the robots never even ask for cake.
```

## Layout

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet
