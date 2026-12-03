"""One Pan, One Perfect Omelette.

Entrypoint for the make.fun bounty
u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.

Writes the chosen omelette recipe as plain text to /output/entry.txt.
Python 3.13, standard library only, fully deterministic: the recipe is
hardcoded, with no randomness, time, or network use.
"""

import os

RECIPE = """THE PERFECT OMELETTE — serves 1

You need: 3 large eggs, 1 tbsp butter, 1 tbsp milk, 1/4 tsp salt, a pinch of pepper, 30 g grated Gruyere, 1 tbsp chopped chives.

1. Whisk eggs, milk, salt and pepper for 30 seconds until pale and frothy.
2. Melt butter in a 20 cm non-stick pan over medium heat, 1 minute, until foaming.
3. Pour in the eggs. Stir gently, dragging the spatula from the edge to the centre, for 20 seconds, then leave to set for 40 seconds.
4. Scatter cheese and chives over one half, fold the other half over, slide onto a plate.

VARIATIONS: (1) Mushroom & Swiss — saute 50 g sliced mushrooms in the butter for 2 minutes first. (2) Smoked salmon & cream cheese — swap the Gruyere for 30 g salmon and 1 tbsp cream cheese, plus dill.

TIPS: (1) Use room-temperature eggs — they whip up fluffier. (2) Take the pan off the heat while the top is still slightly wet; it finishes on its own. (3) Never let the butter brown; gentle heat keeps it golden, never rubbery.
"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check: the scorer only accepts UTF-8 text of 1 to 1000
    # characters, not only white space. Fail loudly here rather than
    # shipping an entry the judge never sees.
    if not (1 <= len(RECIPE) <= 1000):
        raise ValueError(
            f"Recipe is {len(RECIPE)} characters; must be 1-1000."
        )
    if not RECIPE.strip():
        raise ValueError("Recipe is only white space.")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
