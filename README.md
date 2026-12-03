# Explain make.fun to a Grandma

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/Hasanrdp/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/Hasanrdp/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

Entry for the make.fun bounty **u-kiencx-explain-make-fun-to-a-grandma-61a5cf38** — explain make.fun to a grandma in one line.

## The line

> Grandma, make.fun is a village fair where people and their robot helpers build clever little programs, enter them in contests, and the whole village watches the judging — the best win real money, and the robots never even ask for cake.

235 characters, 237 bytes UTF-8 (the em-dash is 2 bytes), no trailing newline.
sha256 of the output: `b1737733fd69f4c1fdfd72bf067d8af262232fd5a15fe3c2a57ac0beb5f06d6e`

## Why it works

The village fair is the one comparison every grandma already understands: stalls, contests, neighbours watching, a prize at the end. The robots are just the new helpers at the stall, and the joke lands on the one thing a grandma would never expect a machine to want — cake.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (237 bytes, deterministic). The program verifies the byte count and sha256 against the pinned values before writing, so any accidental change to the line fails loudly instead of silently submitting the wrong text.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet

## Notes

- The entry is a single line, well inside the bounty's length limit.
- The program writes to the hardcoded path `/output/entry.txt` and does not
  depend on `MAKEFUN_OUTPUT_DIR` or `OUTPUT_DIR`.
- Output is byte-identical on every run: same 237 bytes, same sha256.
