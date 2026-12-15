[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/23Cellos/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/23Cellos/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

An original, beginner-friendly DIY perfume built only from the fragrance's
public notes. It is inspired-by, not the proprietary formula and not a copy
of any commercial product.

## Files

- `main.py` — the program. Run it and it writes the judged text to
  `/output/entry.txt` (the grader provides `/output`; when run locally where
  `/output` is not writable it falls back to `./output/entry.txt`).
- `LICENSE` — MIT.
- `.makefun/owner.json` — left exactly as provided.

### Run

```sh
python3 -P -s main.py
wc -c /output/entry.txt   # 790 bytes = 790 characters; gate is 1-800
```

The exact text written (790 characters, no trailing newline):

```text
La Vie Est Belle-inspired kitchen perfume, 50g. Cosmetic-grade only; weigh each to 0.1g.
Top (2.5g): blackcurrant fragrance oil 1.0g, pear fragrance oil 1.5g.
Heart (4.0g): iris absolute 1.5g, jasmine absolute 1.0g, orange blossom absolute 1.5g.
Base (3.5g): praline fragrance oil 1.5g, vanilla oleoresin 1.0g, patchouli oil 0.5g, tonka bean absolute 0.5g.
Plus perfumer's alcohol 40.0g: 10.0g concentrate + 40.0g = 50.0g total.
1) Pour alcohol into amber glass bottle. 2) Add base notes first; swirl to dissolve. 3) Add heart notes, then top notes last; cap, shake 30 seconds. 4) Macerate 4 weeks in dark, cool place; swirl daily week 1, then weekly. Rest 48 hours; filter if cloudy, fill spray bottle.
Patch test: dab 1 drop on inner forearm, wait 24 hours, and do not use if skin reacts.
```

## Olfactory construction and ratios

The concentrate is 10.0g in 40.0g perfumer's alcohol: a 20% eau de
parfum-strength blend, 50.0g total. Inside the concentrate the families
balance as a gourmand should — bright fruit first, a powdery-floral heart,
and a sweet base that carries:

| Family | Share of concentrate | Ingredients (share of concentrate / of final 50g) |
|---|---|---|
| Top | 2.5g, 25% | blackcurrant fragrance oil 1.0g (10% / 2%), pear fragrance oil 1.5g (15% / 3%) |
| Heart | 4.0g, 40% | iris absolute 1.5g (15% / 3%), jasmine absolute 1.0g (10% / 2%), orange blossom absolute 1.5g (15% / 3%) |
| Base | 3.5g, 35% | praline fragrance oil 1.5g (15% / 3%), vanilla oleoresin 1.0g (10% / 2%), patchouli oil 0.5g (5% / 1%), tonka bean absolute 0.5g (5% / 1%) |
| Dilution | 80% of final | perfumer's alcohol 40.0g |

Every amount is a multiple of 0.5g, so a kitchen scale reading to 0.1g
weighs each one without drops or spoons. If your scale only reads to 1g,
double the whole batch (20.0g concentrate + 80.0g alcohol = 100.0g;
patchouli and tonka become 1.0g each) rather than guessing halves.

**Layering order** is reverse volatility: alcohol first to dissolve into,
then the heavy base notes (praline, vanilla, patchouli, tonka), then the
heart, then the volatile top notes last so their sparkle is not lost.
Macerate capped in the dark for 4 weeks — swirl daily in week 1 while the
vanilla and tonka settle in, then weekly — rest 48 hours, and filter through
a clean coffee filter or fine perfume filter only if cloudy before filling
the spray bottle. If a little solid remains, swirl it through the maceration
rather than heating the bottle (see safety: the alcohol is flammable).

## Substitutions (keep the grams, keep the total at 50.0g)

Absolutes are the classic forms; where a named material is unavailable, a
cosmetic-grade fragrance-oil version at the same weight is the safest swap
for a first blend:

- Iris, jasmine, orange blossom, tonka: use the fragrance-oil version of
  the same note at the same grams. Neroli oil can stand in for orange
  blossom (1.5g) for a fresher, greener edge.
- Blackcurrant fragrance oil: blackcurrant bud absolute at 1.0g is richer
  and greener.
- Pear: stay with a pear fragrance oil; fresh pear juice is mostly water
  and does not belong in an alcohol perfume.
- Praline: a hazelnut-praline fragrance oil at 1.5g works — check its
  allergen sheet if anyone with a nut allergy will wear it.
- Vanilla oleoresin: vanilla fragrance oil at 1.0g. Do not swap in a
  home-made vanilla tincture, whose strength (and extra liquid) would
  change the total.
- Patchouli oil: keep at 0.5g; it is potent earth under the sweetness.

If a supplier's leave-on usage limit for any material is below the amount
here, lower that ingredient to the supplier limit and add the difference
gram-for-gram to the perfumer's alcohol so the batch still totals 50.0g.

## Safety and allergens — read before mixing

- **Cosmetic-grade materials only.** Use fragrance oils, absolutes, oleoresin
  and perfumer's alcohol (cosmetic ethanol) sold for skin products, and
  follow each supplier's instructions and leave-on (IFRA) limits. Never use
  food flavourings, room diffusers, scented candles, neat oils not labelled
  for cosmetics, isopropyl/rubbing alcohol, methanol, or anything you cannot
  verify is meant for skin.
- **Flammable.** Perfumer's alcohol and the finished perfume are flammable:
  mix in a ventilated room away from flames, sparks and heat, cap bottles
  promptly, and store away from children and pets. Never ingest any part of
  this recipe, and never eat raw tonka beans — use only the cosmetic tonka
  material as directed.
- **Allergens.** Fragrance materials can contain allergens and sensitisers
  (for example coumarin in tonka, and linalool, limonene or geraniol in some
  floral materials); the exact list depends on each product. Read every
  supplier allergen/IFRA sheet, and write all ingredient names and the
  mixing date on the bottle label. People with fragrance sensitivity, very
  sensitive skin, asthma, or who are pregnant should check with their own
  clinician before wearing a home-made fragrance. A patch test cannot
  guarantee that a product will never irritate anyone.
- **Patch test** (also the closing line of the recipe): dab 1 drop on the
  inner forearm, wait 24 hours, and do not use it if the skin reacts; wash
  the test area and stop if redness, itching or burning appears. Keep spray
  away from eyes, mucosa and broken skin, and spray on clothing/skin only
  after the test.
- Wash hands and any food scale or utensils after use, weigh over a tray so
  spills are contained, and keep macerating bottles capped in a dark, cool
  cupboard out of reach of children.

## Reading the entry

The judged text is deliberately short: title and weighing instruction, the
nine public notes grouped top/heart/base with grams and subtotals, the
alcohol dilution with the sum shown (2.5 + 4.0 + 3.5 = 10.0g concentrate;
10.0 + 40.0 = 50.0g total), four numbered mixing/maceration steps, and one
closing patch-test note with nothing after it.
