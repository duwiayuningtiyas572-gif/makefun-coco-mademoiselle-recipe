"""Mademoiselle at Home - Coco Mademoiselle-inspired DIY perfume recipe.

Writes one short recipe to <MAKEFUN_OUTPUT_DIR>/entry.txt (or /output
when the variable is unset). Standard library only, fully deterministic:
the same recipe text is written on every run.
"""

import os

RECIPE = (
    "Mademoiselle at Home - Coco Mademoiselle-inspired EDP, 30 g. "
    "Weigh on a 0.01 g scale. Concentrate 6.00 g (100%): "
    "TOP 33% - Sicilian orange 1.14 g, bergamot 0.72 g, pink pepper 0.12 g; "
    "HEART 34% - May rose 0.72 g, jasmine 0.66 g, "
    "lychee accord 0.66 g; BASE 33% - patchouli 0.60 g, vetiver 0.42 g, "
    "vanilla 0.48 g, white musk 0.48 g. "
    "1) Warm vanilla absolute in a 30 C water bath till pourable. "
    "2) Stir base, then heart, then top last, so citrus does not flash off. "
    "3) Add 24.00 g perfumer's alcohol (or vodka), shake 1 min. "
    "4) Rest 48 h in the dark, shaking daily. "
    "Timeline: citrus 0-30 min, rose-jasmine 1-4 h, "
    "patchouli-vanilla-musk 6-8 h. "
    "Too sharp? +0.10 g vanilla. Too sweet? +0.10 g bergamot. "
    "Too faint? 7.00 g concentrate next time. "
    "Skin-test one drop first."
)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # No task inputs are needed; the recipe is self-contained.
    _ = os.path.isdir(input_dir)
    # The sealed scorer only accepts 1-800 UTF-8 characters.
    if not 1 <= len(RECIPE.encode("utf-8")) <= 800:
        raise ValueError("recipe must be 1-800 UTF-8 characters")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
