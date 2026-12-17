#!/usr/bin/env python3
"""Entry: The Perfect Iced Matcha Latte in Grams.

Writes one short recipe in grams to /output/entry.txt for the judge.
The whole recipe is a module constant so the deliverable reads cleanly.
"""
import os

RECIPE = """2 g ceremonial matcha
15 g hot water at 80 C
150 g cold milk
10 g simple syrup (1:1 sugar:water)

Sift the matcha into a bowl, add the 80 C water and whisk fast in a W until a thin green foam forms with no lumps. Fill a glass with ice, pour in milk and syrup, then slowly pour the matcha over a spoon so it layers on top.

Tip: whisk at 80 C, never boiling - hotter water scorches ceremonial matcha and turns it bitter. For a cleaner layer, pour the matcha last over cold, dense milk."""

OUTPUT_FILE = "entry.txt"
VERSION = "1.0.0"


def compose_line():
    """Return the trimmed recipe as plain text.

    A single helper keeps the ratios and the temperature tip in one place.
    """
    return RECIPE.strip()


def char_count():
    """Expose the length so the 500-character cap can be checked locally."""
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, OUTPUT_FILE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
