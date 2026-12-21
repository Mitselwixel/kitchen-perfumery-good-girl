#!/usr/bin/env python3
"""Write a beginner kitchen-perfumery recipe inspired by Good Girl's public notes."""

import os

RECIPE = """Good Girl-Inspired Kitchen Perfume - 30 g, about 6% EDT
On a 0.1 g scale weigh these ready 10% dilutions in perfumer's alcohol:
bitter almond oil 1.5 g, coffee CO2 2.5 g, tuberose absolute 3.0 g,
jasmine sambac absolute 3.0 g, tonka bean absolute 2.5 g, cacao
absolute 2.0 g, vanilla absolute 3.0 g; plus perfumer's alcohol (or
190-proof grain alcohol) 12.0 g. Total 30.0 g; neat aromatics 1.8 g.
In a clean glass bottle, tare after each addition, fresh pipette each
time: tonka, vanilla, cacao, then coffee, tuberose, jasmine, almond,
then alcohol. Cap, shake 30 seconds, label/date. Macerate (cure)
3-4 weeks cool and dark, shaking every few days; rest 48 hours.
Opens almond-coffee, blooms tuberose-jasmine, dries to
tonka-cacao-vanilla. Darker: swap 0.5 g vanilla dilution for coffee.
Patch-test a drop inside the elbow, wait 48 hours; skip if it itches,
burns or reddens. Flammable: keep from flames, eyes, children, broken
skin; avoid in pregnancy. Obey supplier IFRA limits, esp. almond.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1..1000 characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
