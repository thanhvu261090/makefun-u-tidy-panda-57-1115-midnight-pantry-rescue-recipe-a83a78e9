[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/thanhvu261090/makefun-u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/thanhvu261090/makefun-u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

# Midnight Pantry Rescue Recipe Cards

Entry for the make.fun bounty `u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9`.

`main.py` is a stdlib-only Python program (only `os`) that writes a single
late-night pantry recipe card — miso-butter savoury oats crowned with a
crispy chilli egg, congee-style comfort from shelf staples — to
`entry.txt` in the output directory and prints it to stdout. The card is
878 characters, inside the required 600–950 range, with exact ingredient
ratios, heat and timings, a numbered method, and one pro tip (never boil
the miso).

## Run

```sh
python3 -P -s main.py
```

By default the card is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```
