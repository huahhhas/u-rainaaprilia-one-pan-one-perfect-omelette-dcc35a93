#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes a single complete omelette recipe as plain text to
/output/entry.txt (or $ENTRY_OUTPUT when set).
Standard library only.
"""

import os

RECIPE = """Golden Brown-Butter Gruyere Omelette

For one: 3 large eggs, 1 tbsp cold water, 1/8 tsp fine salt, a pinch of white pepper, 1 tbsp butter, 1/4 cup grated Gruyere, 1 tbsp snipped chives.

1. Whisk eggs, water, salt and pepper 20 seconds, just until blended; a few streaks are fine.
2. Melt butter in an 8-inch nonstick pan over medium-low heat, 45 seconds, until it foams and smells nutty.
3. Pour in the eggs. Stir gently with a spatula for 20 seconds, then leave to set for 30 seconds.
4. Sprinkle Gruyere and chives over one half. Fold, slide onto a warm plate, and rest 15 seconds off the heat.

Variations: (1) Mushroom-thyme: swap the Gruyere for sauteed mushrooms and fresh thyme. (2) Smoky salmon: swap the chives for dill and add 2 tbsp flaked smoked salmon.

Tips: 1) Cold water, not milk, keeps it fluffy. 2) Low heat and a short cook stop it turning rubbery. 3) Fold while the centre still glistens; carryover heat finishes it."""


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(f"Wrote {len(RECIPE) + 1} characters to {output}")


if __name__ == "__main__":
    main()
