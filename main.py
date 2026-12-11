"""Donut Duel R2 entry: Tangzhong Brown-Butter Espresso Donuts.

Writes one donut recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only. The tangzhong (25 g flour cooked into 125 ml milk)
is part of the dough's totals, not extra: 275 g flour and 125 ml milk
overall, for 8 donuts.
"""

import os

RECIPE = (
    "Tangzhong Brown-Butter Espresso Donuts \u2014 Makes 8.\n"
    "Tangzhong: whisk 25 g flour into 125 ml milk; cook on medium, stirring, "
    "3 minutes until 65\u00b0C and spoon lines hold. Cool 10 minutes.\n"
    "Dough: 250 g flour, 6 g instant yeast, 40 g sugar, 4 g salt, "
    "2 tsp espresso powder, 1 egg, all the tangzhong, 35 g soft brown butter. "
    "Knead 8 minutes until smooth and elastic. Cover; rise 60 minutes until doubled.\n"
    "Roll 1.5 cm thick; cut 8 rings with a 7 cm cutter. Rise 30 minutes until puffy.\n"
    "Heat 1 L oil to 175\u00b0C. No thermometer? A 2 cm bread cube browns in 60 seconds. "
    "Fry 3 at a time, 75 seconds per side, until deep gold. Drain 2 minutes.\n"
    "Glaze: whisk 120 g icing sugar, 30 ml hot espresso, 15 g brown butter "
    "and 1 g salt until smooth. Dip the top of each donut while still 40\u00b0C warm. "
    "Rest 10 minutes to set. The crumb stays soft till tomorrow \u2014 the donut "
    "you meant to save never survives the night."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
