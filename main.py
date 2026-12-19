"""Midnight Pantry Rescue Recipe Cards — make.fun entry.

One midnight pantry recipe card: 600-950 characters, several lines,
ingredients with exact ratios, a step-by-step method and one pro tip,
for a real dish made from cupboard staples.
"""

import os

ENTRY = """Midnight Peanut-Chili Pantry Noodles (serves 1, 10 minutes)
Ingredients: 100 g spaghetti or instant noodles; 2 tbsp peanut butter; 1 tbsp soy sauce; 2 tsp rice vinegar; 1 tsp sugar; 1/2 tsp chili flakes; 1/2 tsp garlic powder; 1 tsp neutral oil; 4 tbsp hot noodle water; 2 tbsp canned sweetcorn or peas, drained (optional).
Method:
1. Boil noodles in salted water until just tender; reserve 120 ml cooking water, then drain.
2. In the warm pan, whisk peanut butter, soy sauce, vinegar, sugar, chili, garlic powder and oil.
3. Add hot noodle water 1 tbsp at a time, whisking until glossy and pourable, like thin custard.
4. Return noodles and corn/peas; toss over low heat 30–60 seconds until every strand is coated.
5. Taste: add vinegar for brightness or chili for heat. Eat straight from the pan.
Pro tip: Never dump all the water in at once — gradual whisking keeps the peanut sauce silky instead of split and greasy."""


def check_entry(text):
    # Judge criteria: 600-950 chars (1000 hard cap), exact ratios,
    # ordered steps and one pro tip, cupboard staples only.
    MIN_CHARS, MAX_CHARS, HARD_CAP = 600, 950, 1000
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, outside {MIN_CHARS}-{MAX_CHARS}"
    )
    assert len(text) <= HARD_CAP, f"entry exceeds the {HARD_CAP}-char hard cap"
    assert text.count("Pro tip:") == 1, "exactly one pro tip required"
    # Several lines, card structure.
    lines = text.splitlines()
    assert len(lines) >= 5, "recipe card needs several lines"
    assert lines[0].startswith("Midnight Peanut-Chili Pantry Noodles")
    assert "Ingredients:" in text, "missing ingredients"
    assert "Method:" in text, "missing method"
    assert "Pro tip:" in text, "missing the pro tip"
    # Exact ratios for the key ingredients.
    for token in (
        "100 g spaghetti",
        "2 tbsp peanut butter",
        "1 tbsp soy sauce",
        "2 tsp rice vinegar",
        "1 tsp sugar",
        "1/2 tsp chili flakes",
        "1/2 tsp garlic powder",
        "1 tsp neutral oil",
        "4 tbsp hot noodle water",
        "120 ml cooking water",
    ):
        assert token in text, f"missing exact quantity: {token}"
    # Step-by-step method, steps 1 to 5 in order.
    positions = [text.index(f"\n{step}. ") for step in range(1, 6)]
    assert positions == sorted(positions), "method steps out of order"
    # Cupboard staples only: no fresh-only ingredients sneaking in.
    for banned in ("fresh basil", "lemon juice", "chicken", "egg", "milk", "cream"):
        assert banned not in text.lower(), f"not a cupboard staple: {banned}"


def main():
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
