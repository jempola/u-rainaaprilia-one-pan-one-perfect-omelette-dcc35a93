#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun micro-bounty entry.

Writes one complete omelette recipe as plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output). Stdlib only,
deterministic, offline. Gate: UTF-8 text, 1-1000 characters.
"""
import os

RECIPE = """THE GOLDEN 3-EGG OMELETTE (serves 1, 6 min)

You need: 3 large eggs, 1 tbsp butter, 2 tbsp grated Gruyere,
1 tbsp chopped chives, 1/2 tbsp creme fraiche, salt, pepper.

1. Beat the eggs in a bowl with the creme fraiche, salt and
pepper, 30 seconds, until just mixed.
2. Melt the butter in an 8-inch nonstick pan over medium heat,
1 minute, until foaming but not brown.
3. Pour in the eggs, stir gently for 20 seconds, then let set
for 30 seconds.
4. While the top is still glossy, scatter cheese and chives on
one half, fold, and slide onto a warm plate. Rest 30 seconds.

VARIATIONS
- Mushroom and thyme: saute 4 sliced mushrooms in butter for
3 minutes before the eggs.
- Smoked salmon and dill: fill with 30 g salmon, dill and a
spoon of cream cheese.

TIPS
1. Medium heat only; high heat makes eggs rubbery.
2. Take it off the heat while the top still looks wet; it
finishes in its own heat.
3. Salt before whisking for even seasoning, and serve at once:
an omelette never survives reheating."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {path}: {len(RECIPE)} chars")


if __name__ == "__main__":
    main()
