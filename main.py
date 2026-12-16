#!/usr/bin/env python3
"""Write a rescue plan for an oversalted vegetable soup."""

import os

PLAN = """1. Ladle out 1/3 of the soup; freeze it to season a future unsalted pot. Add 2 cups hot water plus 1 cup unsalted stock or milk. Simmer 5 minutes; taste.
2. Stir in 1 cup cooked unsalted rice or pasta, or 1 small potato in tiny dice. Simmer 8 minutes.
3. Add 1 teaspoon lemon juice or vinegar, 1 tablespoon butter or oil, and a pinch of sugar. Taste again.
4. Still salty? Add 1 more cup hot water and a handful of frozen peas or carrots; simmer 3 minutes. Serve with plain bread.
Why it works: dilution cuts the salt in every spoonful, unsalted bulk spreads it thinner, and acid and fat soften its bite."""


def main() -> None:
    text = PLAN.strip()
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) <= 120, len(text.split())
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    print(f"chars={len(text)} words={len(text.split())}")


if __name__ == "__main__":
    main()
