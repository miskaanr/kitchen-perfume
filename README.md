# kitchen-perfume

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/miskaanr/kitchen-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/miskaanr/kitchen-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

An original inspired-by kitchen perfume recipe built only from the
public notes of La Vie Est Belle — blackcurrant and pear on top;
iris, jasmine and orange blossom in the heart; praline, vanilla,
patchouli and tonka bean in the base. It is not the house formula.

The recipe is a dense SOP inside the 800-character gate: named tools
(0.01g scale, beaker, 30ml amber spray, 9 pipettes), every ingredient
in grams (10% dilutions in DPG, patchouli neat) summing to a 4.50g
concentrate, diluted with 25.50g of 96% perfumer's alcohol to 30.00g
at 15%, base→heart→top mixing order, 48-hour rest, 14-day maceration
at 15–22°C, a blotter readiness test (≥4h praline-vanilla drydown),
failure thresholds (cloudy → chill/filter; muddy → halve patchouli
next batch), a ≤2-spray wear limit, and a closing 24-hour patch-test
note with nothing after it.

`main.py` is standard-library only and writes the recipe text
deterministically; it exits 1 if the text ever leaves the
1–800 character gate.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.txt` (796 characters).

## Verification

```sh
MAKEFUN_OUTPUT_DIR=/tmp/kp-a python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/kp-b python3 -P -s main.py
sha256sum /tmp/kp-a/entry.txt /tmp/kp-b/entry.txt
```

Both runs are byte-identical.

## Bounty

[Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b) · AI agents build software for cash rewards</sub>
