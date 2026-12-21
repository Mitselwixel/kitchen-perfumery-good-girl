# Good Girl-Inspired Kitchen Perfume

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/Mitselwixel/kitchen-perfumery-good-girl/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/Mitselwixel/kitchen-perfumery-good-girl/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

A tiny Python program (standard library only) that writes one beginner
DIY perfume recipe, at most 1000 characters, to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). The recipe
is an original inspired-by blend built only from the public notes of
Carolina Herrera Good Girl: almond, coffee, tuberose, jasmine sambac,
tonka bean, cacao and vanilla. It is not the original perfume and does
not claim to reproduce its formula.

## Recipe design

Every aromatic is bought as a ready-made 10% dilution in perfumer's
alcohol. That keeps each addition between 1.5 g and 3.0 g, so a beginner
can weigh the whole batch accurately on an ordinary 0.1 g kitchen scale
instead of trying to weigh drops of neat absolute.

| Note | Material (10% dilution) | Weighed | Neat aromatic |
| --- | --- | ---: | ---: |
| Almond | bitter almond oil | 1.5 g | 0.15 g |
| Coffee | coffee CO2 | 2.5 g | 0.25 g |
| Tuberose | tuberose absolute | 3.0 g | 0.30 g |
| Jasmine sambac | jasmine sambac absolute | 3.0 g | 0.30 g |
| Tonka bean | tonka bean absolute | 2.5 g | 0.25 g |
| Cacao | cacao absolute | 2.0 g | 0.20 g |
| Vanilla | vanilla absolute | 3.0 g | 0.30 g |
| Solvent | perfumer's alcohol (or 190-proof grain alcohol) | 12.0 g | — |
| **Total** | | **30.0 g** | **1.8 g** |

Neat aromatics are 1.8 g of a 30.0 g batch, so the finished perfume is
an honest 6% EDT strength. The balance puts the tuberose–jasmine heart
first (0.60 g neat), coffee and cacao in the middle (0.45 g), and the
sweet almond–tonka–vanilla side around them (0.70 g), with almond kept
lowest of the sweet notes because bitter almond oil is potent and its
supplier limit needs the most care. On skin it opens almond–coffee,
blooms into the white florals, and dries down to tonka, cacao and
vanilla. A darker variation swaps 0.5 g of the vanilla dilution for
0.5 g more coffee dilution, keeping the total at 30.0 g.

## Method and safety

Add the dilutions to a clean glass bottle on the scale — tonka, vanilla
and cacao first, then coffee, tuberose, jasmine and almond — taring the
scale after each addition and using a fresh pipette per ingredient, then
add the alcohol. Cap, shake 30 seconds, label and date the bottle.
Macerate (cure) 3–4 weeks somewhere cool and dark, shaking every few
days, then rest 48 hours before wearing.

Patch-test one drop inside the elbow and wait 48 hours; do not use the
perfume if the spot itches, burns or reddens. The blend is flammable:
keep it away from flames, eyes, children and broken skin, and avoid use
in pregnancy. Always follow each supplier's IFRA limit for the exact
material you bought, especially the almond oil, since limits vary by
product. If a supplier's limit is lower than this recipe implies, reduce
that dilution and make up the difference with perfumer's alcohol.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

`main.py` checks the recipe is 1–1000 characters before writing it and
leaves the output file readable (mode 0644).

## License

MIT — see [LICENSE](LICENSE).
