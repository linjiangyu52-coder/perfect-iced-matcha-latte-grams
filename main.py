"""Write the perfect iced matcha latte recipe, in grams, to /output/entry.txt.

One glass, four weighed ingredients plus ice: ceremonial matcha whisked
with warm (never boiling) water, layered over sweetened cold milk.
"""

from pathlib import Path

# Balanced for ice dilution: 4g matcha stays vivid against 180g milk,
# 50g water (1:12.5) whiskes to a pourable, foamy concentrate, and
# 12g honey sweetens without hiding the matcha.
RECIPE = (
    "Iced Matcha Latte (1 glass): Sift 4g ceremonial matcha into a bowl. "
    "Add 50g water at 75°C and whisk briskly in a W motion for 20 seconds "
    "until smooth and lightly foamy. Stir 12g honey into 180g cold whole "
    "milk, pour over 120g ice in a tall glass, then slowly pour the matcha "
    "over the back of a spoon so it layers on top. Stir once, then drink. "
    "Tip: 75°C water, never boiling, keeps the matcha sweet and vivid "
    "instead of bitter."
)

REQUIRED = (
    "4g ceremonial matcha",
    "50g water",
    "180g cold whole milk",
    "12g honey",
    "whisk",
    "layers",
    "75°C",
)


def check(recipe: str) -> None:
    """Fail loudly if the entry would miss the gate or the brief."""
    assert 1 <= len(recipe) <= 500, f"entry is {len(recipe)} characters"
    for token in REQUIRED:
        assert token in recipe, f"missing: {token}"


def main() -> None:
    check(RECIPE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)
    print(f"{len(RECIPE)} characters written to {output}")


if __name__ == "__main__":
    main()
