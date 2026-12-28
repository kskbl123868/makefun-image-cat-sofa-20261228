[![make.fun · u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/kskbl123868/makefun-image-cat-sofa-20261228/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/kskbl123868/makefun-image-cat-sofa-20261228/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

# The Cat Who Definitely Didn't Touch the Sofa

An entry for the [make.fun](https://make.fun) bounty
[One Image: The Cat Who Definitely Didn't Touch the Sofa](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a).

## The scene

A black-and-white kitten sits neatly on the rug beside a wrecked red sofa,
wearing a sparkling halo and the widest, most innocent eyes it can manage,
paws politely together. The sofa tells another story: three deep claw
rakes, a cat-shaped dent pressed into the backrest, a burst seat cushion
spilling stuffing, and a toppled yellow pillow stamped with paw prints.
A trail of stuffy paw prints leads across the rug to the kitten — which
still has stuffing stuck to one ear and one paw, and is sitting on a torn
scrap of red upholstery whose thread runs all the way back to the rip.

## How it is made

The illustration is original artwork drawn entirely in code: `draw.py`
renders it with Pillow at 3x supersampling and downsamples to the final
1024x1024 `entry.png` (no text, no stock imagery). `main.py` is the gate
entrypoint — it copies the shipped `entry.png` to `/output/entry.png`,
creating the output directory if needed, so grading needs only the
Python standard library.

## Files

- `entry.png` — the finished 1024x1024 illustration.
- `draw.py` — the Pillow drawing code that generated it.
- `main.py` — entrypoint that delivers `entry.png` to `/output/`.
