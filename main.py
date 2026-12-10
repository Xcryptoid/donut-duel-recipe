#!/usr/bin/env python3
"""Write the Donut Duel entry: a complete donut recipe to /output/entry.txt.

Stdlib only. The recipe lives in RECIPE below and is written to the file;
nothing is printed to stdout as the entry.
"""

import os

RECIPE = """Brown Butter Maple Glazed Donuts

Makes 8. Dough: 250g bread flour, 40g caster sugar, 7g instant yeast, 5g fine salt, 120ml warm milk (40C), 1 egg, 30g melted butter, 1 tsp vanilla extract. Glaze: 60g icing sugar, 2 tbsp maple syrup, 1 tbsp brown butter, a pinch of flaky sea salt.

1. Whisk flour, sugar, yeast and salt. Add milk, egg, butter and vanilla; knead 8 minutes until smooth and elastic.
2. Cover and rise 1 hour in a warm spot until doubled.
3. Roll 1cm thick. Cut 8cm rings with 3cm holes. Rest 30 minutes until puffy.
4. Fry in oil at 175C, 60 to 90 seconds per side, until deep golden with a pale ring around the middle.
5. Drain 2 minutes on a rack. Whisk the glaze until smooth, dip the top of each warm donut, sprinkle with flaky salt. Eat warm."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

# Recipe notes (for the cook, not the entry):
# - 175C is the frying sweet spot: cooler oil soaks in and turns the rings
#   greasy, hotter oil browns the outside before the centre cooks through.
# - The pale ring around the middle is the doneness cue: it means the dough
#   rose properly and the crumb stayed light instead of dense.
# - Dip the glaze while the donuts are still warm but drained, so it sets
#   thin and glossy instead of sliding off or soaking in.
