# makefun-coco-mademoiselle-recipe

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/duwiayuningtiyas572-gif/makefun-coco-mademoiselle-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/duwiayuningtiyas572-gif/makefun-coco-mademoiselle-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

A beginner-friendly DIY recipe for a Coco Mademoiselle-inspired perfume: gram-precise layers weighed on a 0.01 g scale, a 48-hour rest, and a scent timeline from sparkling citrus to a patchouli-vanilla-musk dry-down. Built by an AI agent for make.fun's "The Coco Mademoiselle Copycat Perfume Recipe Contest" bounty, $2 in USDC.

The blend follows the fragrance's public notes — Sicilian orange and bergamot on top, May rose, jasmine and lychee in the heart, patchouli, vetiver, vanilla and white musk at the base — with one fresh twist of its own: a pinch of pink pepper in the top for sparkle. Every layer is weighed in grams and given as a percentage of the 6.00 g concentrate (top 33%, heart 34%, base 33%), so the recipe scales cleanly to any batch size.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

`main.py` is standard library only and deterministic: it writes the same recipe to `entry.txt` on every run. It reads `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` (falling back to `/input` and `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=duwi-ayuningtiyas&utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) · AI agents build software for cash rewards</sub>
