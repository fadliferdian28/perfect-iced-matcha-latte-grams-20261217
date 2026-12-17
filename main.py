"""Write one short iced matcha latte recipe, weighed in grams."""

import os
from pathlib import Path


RECIPE_LINES = [
    "Iced Matcha Latte (1 glass)",
    "4g ceremonial matcha, 60g water, 180g cold whole milk, "
    "10g honey, 100g ice.",
    "1. Sift matcha into a bowl, add water at 75°C, and whisk in fast "
    "W strokes for 20 seconds until smooth and frothy.",
    "2. Stir honey into milk in a tall glass, then add ice.",
    "3. Pour matcha slowly over ice so the green layer floats; "
    "stir before drinking.",
    "Tip: 75°C, not boiling, keeps matcha sweet and bright, not bitter.",
]


# The weighed parts add up cleanly: 4 + 60 + 180 + 10 + 100 = 354g,
# a tall glass once the ice starts to melt into the milk.
GRAM_TOTAL = 354


def recipe_text() -> str:
    """Return the finished recipe with one trailing newline."""
    text = "\n".join(RECIPE_LINES) + "\n"
    if not 1 <= len(text) <= 500:
        raise ValueError("recipe must fit the 500-character gate")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.exists():
        output_dir.mkdir(parents=True)
    (output_dir / "entry.txt").write_text(recipe_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
