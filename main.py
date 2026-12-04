#!/usr/bin/env python3
"""One Pan, One Perfect Omelette (round 2).

Writes a single complete omelette recipe as plain text to
/output/entry.txt (or $ENTRY_OUTPUT when set).
Standard library only.
"""

import os

RECIPE = """Smoky Chorizo & Manchego Omelette

For one: 3 large eggs, 1 tbsp milk, 1/4 tsp smoked paprika, a pinch of salt, 1 tbsp olive oil, 1/4 cup diced chorizo, 1/4 cup grated Manchego, 1 tbsp chopped parsley.

1. Whisk eggs, milk, paprika and salt 15 seconds until just streaky.
2. Fry the chorizo in an 8-inch pan over medium heat, 2 minutes, until crisp and the oil turns red.
3. Pour in the eggs, stir 15 seconds \u2014 the scramble-then-set trick \u2014 then rest 25 seconds.
4. Scatter Manchego and parsley over half, fold, slide onto a warm plate, rest 10 seconds.

Variations: (1) Pepper romesco: swap chorizo for 3 tbsp chopped roasted peppers and 1 tbsp toasted almonds. (2) Breakfast hash: swap Manchego for feta, add 3 tbsp crisped diced potato.

Tips: 1) Crisp the chorizo first; its paprika oil seasons the eggs. 2) Pull the pan off the heat while the centre still glistens \u2014 carryover heat sets it silky, never rubbery. 3) Medium heat keeps it golden; 60 seconds is all the eggs need."""


GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000


def main() -> None:
    if not GATE_MIN_CHARS <= len(RECIPE) + 1 <= GATE_MAX_CHARS:
        raise SystemExit(
            f"entry file would be {len(RECIPE) + 1} characters; "
            f"bounty gate is {GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    with open(output, "r", encoding="utf-8") as f:
        if f.read() != RECIPE + "\n":
            raise SystemExit(f"round-trip check failed for {output}")
    print(f"Wrote {len(RECIPE) + 1} characters to {output}")


if __name__ == "__main__":
    main()
