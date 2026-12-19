"""NOCTURNE IN A MUG: a beginner inspired-by perfume recipe.

Writes the single entry text (<=1000 characters) to /output/entry.txt.
All ingredient grams are whole grams for a 1 g kitchen scale and sum to 100 g.
"""

from pathlib import Path

# (ingredient, grams) -- 13 g scent oils in 87 g alcohol = a 13% eau de parfum.
INGREDIENTS = [
    ("perfumer's alcohol", 87),
    ("vanilla fragrance oil", 4),
    ("black-coffee fragrance oil", 2),
    ("jasmine oil", 2),
    ("orange-blossom oil", 1),
    ("pear fragrance oil", 1),
    ("pink-pepper oil, 10% dilution", 1),
    ("patchouli oil", 1),
    ("cedarwood oil", 1),
]

RECIPE = """NOCTURNE IN A MUG - inspired-by, not the original
100g batch, 13% scent. Weigh: perfumer's alcohol 87g; vanilla fragrance oil 4g; black-coffee fragrance oil 2g; jasmine oil 2g; orange-blossom oil 1g; pear fragrance oil 1g; pink-pepper oil (10% dilution) 1g; patchouli oil 1g; cedarwood oil 1g. Total 100g. Skin-safe oils only; obey supplier limits.
Mix in clean glass: base first (vanilla, patchouli, cedar), heart next (jasmine, orange blossom), top last (coffee, pear, pink pepper); add alcohol, cap, shake 30s.
Macerate dark/cool 21 days, shake gently every 2-3 days. Sniff on paper day 7 (harsh alcohol normal), day 14 (coffee melts into vanilla), day 21 (ready); cure 7 more days if sharp.
Fix one thing: too sweet, remake vanilla 3g + alcohol 88g; too sharp, remake pink pepper 0g + alcohol 88g. Never tweak a finished bottle blind.
Safety: patch-test inner elbow 24-48h; stop if itching/redness. Avoid eyes and broken/irritated skin. Flammable: no flame/heat; store dark, label date."""

assert sum(grams for _, grams in INGREDIENTS) == 100, "grams must total 100"
assert sum(g for n, g in INGREDIENTS if "alcohol" not in n) == 13, "13% scent load"
assert len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} characters, over 1000"
assert "not the original" in RECIPE, "must stay an inspired-by recipe"
for note in ("coffee", "vanilla", "jasmine", "orange-blossom", "pear",
             "pink-pepper", "patchouli", "cedar"):
    assert note in RECIPE, f"public note missing: {note}"
for name, grams in INGREDIENTS:
    assert f"{grams}g" in RECIPE, f"{name} grams missing from recipe text"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters to {out}")


if __name__ == "__main__":
    main()
