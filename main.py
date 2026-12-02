"""One Pound, One Perfect Banana Cake -- make.fun bounty entry.

A deterministic program: it writes the winning banana cake recipe,
exactly as scored and revised in candidates.md, to /output/entry.txt.

No input, no network, no randomness, no clock. The recipe text is held
in RECIPE below and written byte-for-byte; entry.txt in this directory
is the same text, kept beside the program for review.
"""

from pathlib import Path

RECIPE = """One-Pound Banana Cake, Honey Oat Top
454g plain flour, 454g butter (softened), 454g caster sugar, 454g eggs (about 8 large, beaten), 454g very ripe bananas (about 4, mashed), 2 tsp baking powder, 1 tsp bicarbonate of soda, 1 tsp vanilla, 1/2 tsp salt; topping: 3 tbsp oats, 2 tbsp honey, 1 tbsp butter.
Heat the oven to 180C (160C fan). Grease and line two 900g loaf tins.
Beat butter and sugar 4 minutes until fluffy. Add eggs a little at a time, then vanilla and mashed banana. Fold in flour, baking powder, soda and salt until just combined.
Divide between tins, scatter oats on top. Bake 50-55 minutes, foil on top if it browns too fast, until a skewer comes out clean. While hot, brush with honey and butter warmed together. Cool 10 minutes, then on a rack.
Variations: add 100g desiccated coconut to the topping; stir 1 tsp cinnamon into the batter.
Tips: the honey glaze seals in moisture; only nearly-black bananas give a strong banana taste; weigh the eggs to exactly 454g for a level rise."""

OUTPUT_PATH = Path("/output/entry.txt")


def build() -> str:
    """Return the entry text exactly as it will be written."""
    return RECIPE


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(build(), encoding="utf-8")


if __name__ == "__main__":
    main()
