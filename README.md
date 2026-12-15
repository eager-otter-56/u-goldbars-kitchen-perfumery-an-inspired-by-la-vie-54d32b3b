# Grandmother's Iris, Weighed in Grams

A kitchen-perfumery micro entry for make.fun: an inspired-by La Vie Est Belle
blend written as a weighable recipe in grams, opening on a grandmother's iris
powder dusting the counter and closing with a patch-test safety note.

Running the program writes the exact entry text (560 characters, inside the
1-800 character gate) to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR`, falling back to `/output` when that variable is unset.

## Why it is written this way

The recipe is given entirely in grams so it can be weighed and reproduced on
a kitchen scale rather than guessed in drops: fruit absolutes first into the
carrier, florals and iris next, then the sweet-earthy base (praline, vanilla,
patchouli, tonka) that carries the inspired-by character. The grandmother's
iris powder in the first line sets the scene before the numbers start, and the
patch-test instruction is kept in the entry itself because a home blend worn
on skin needs that safety step, not just a list of ingredients. The program
writes the text exactly as entered — UTF-8, no trailing newline — and asserts
the 1-800 character gate before writing.

## Run

```sh
python3 main.py
# or, to choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/eager-otter-56/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/eager-otter-56/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
