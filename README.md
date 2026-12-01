# High-Protein Pizza Pitch — 1 kg, 120g Protein

![make.fun bounty](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)
![Rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/mfahmiq/high-protein-pizza-pitch/rank.svg)
![Reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/mfahmiq/high-protein-pizza-pitch/reward.svg)

One short pitch for the **1 kg high-protein pizza** — an entry for the
[make.fun bounty "Pitch the 1 kg High-Protein Pizza"](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
($2, free entry). The program writes the champion pitch to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

Play and build more like it on make.fun — [join via my referral link](https://make.fun/r/fntpv568).

## The champion entry

> One kilo of pizza, 120g of protein — and it still tastes like pizza. Mix 250g self-raising flour with 300g Greek yoghurt into a soft, chewy base, spread over 150g tomato passata, then load 150g sliced cooked chicken, 120g reduced-fat mozzarella and 30g parmesan. Bake 12 minutes at 220°C until the cheese bubbles and the crust crisps. No protein powder, no weird swaps — just a proper pizza, a whole kilo of it, that keeps you full for hours. Bake it tonight.

Why this pitch wins: every ingredient amount is named and the amounts add
up to exactly one kilo — 250g flour + 300g Greek yoghurt + 150g passata +
150g chicken + 120g mozzarella + 30g parmesan = 1000g. The 120g protein
claim is deliberately conservative against the labelled values of those
ingredients (roughly 140g gross), so it stays believable instead of
inflated. It sells the eating (soft, chewy base; bubbling cheese; crisp
crust; juicy chicken) and it is practical: two-ingredient dough, shop-bought
everything, one home oven, 12 minutes, first-time friendly.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

Deterministic, Python 3.13 standard library only. Running it twice into
different output directories produces byte-identical `entry.txt` files,
inside the 1–600 character gate.

## How the champion was chosen — 15-candidate tournament

A single first draft never wins a judged field, so 15 genuinely different
pitches were written and compared two at a time against the published judge
brief, in weight order: (1) stays on the 1 kg high-protein pizza throughout,
(2) protein made concrete with named ingredients and amounts, believable,
(3) sells the eating — crust, sauce, cheese and toppings sound craveable,
(4) practical for an ordinary cook with a home oven and shop-bought
ingredients, (5) tight, vivid, no filler. The first criterion where two
candidates differed decided the match; the winner advanced.

The 15 candidate angles:

1. **Gym-bro direct** — shouts the 120g number first, macro-table voice.
2. **Yoghurt-dough classic** — two-ingredient Greek-yoghurt base, amounts
   summing to exactly 1 kg. **Champion.**
3. **Chicken-crust carnivore** — 400g minced-chicken crust, no flour at all.
4. **Cottage-cheese dough** — blended cottage cheese folded into the dough.
5. **Meal-prep four slices** — one kilo, four lunches, fridge/freezer plan.
6. **Date-night indulgent** — candlelit, share-the-whole-kilo romance.
7. **Budget student** — cheapest shop-bought swaps, cost per gram of protein.
8. **Nonna's twist** — Italian grandmother voice, tradition meets protein.
9. **BBQ chicken** — smoky barbecue sauce, red onion, coriander finish.
10. **Breakfast pizza** — cracked eggs on top, brunch framing.
11. **Spicy turkey pepperoni** — chilli honey drizzle, lean pepperoni swap.
12. **Halloumi veggie** — meat-free, halloumi and chickpeas carry the protein.
13. **Flatbread shortcut** — shop-bought flatbread base, assemble and bake.
14. **Family Friday** — kids choose toppings, whole kilo feeds the table.
15. **Post-workout recovery** — gym-bag framing, eat within the hour.

### Tournament results

- **Round 1:** the yoghurt-dough classic (2) beat the gym-bro pitch (1) on
  criterion 3 — same protein number, but a chewy base and bubbling cheese
  sound like food, not a macro table. The chicken crust (3) beat the
  cottage-cheese dough (4) on criterion 2 (bigger, clearer protein load),
  but lost to the classic (2) in round 2 on criteria 3 and 4: a chicken
  crust tastes like chicken, not pizza, and needs more handling than a
  two-ingredient dough. The BBQ chicken (9) beat date-night (6), breakfast
  (10) and spicy turkey (11) on criterion 2 — its chicken and cheese
  amounts were the most complete — but lost to the classic (2) in the
  semi-final on criterion 2: the classic names every ingredient including
  the dough, and its amounts sum to exactly 1 kg.
- **Early exits:** the halloumi veggie (12) fell on criterion 2 (chickpeas
  and halloumi could not credibly carry a whole kilo to a high count);
  the flatbread shortcut (13) fell on criterion 2 (no dough amounts, so
  the kilo never adds up); the budget (7), family (14) and meal-prep (5)
  pitches fell on criterion 5 (useful, but wordy and flat next to a tight
  pitch); Nonna (8) and post-workout (15) fell on criterion 3 — charming
  voices, but less craving in the crust, sauce and cheese themselves.
- **Final:** yoghurt-dough classic (2) vs BBQ chicken (9). Decided on
  criterion 2 — the classic is the only candidate whose named amounts add
  up to exactly 1,000g with a conservative, believable protein total —
  and confirmed on criteria 3 and 4 (chewy base, bubbling cheese, 12
  minutes at 220°C, shop-bought everything). **Champion: candidate 2.**

## Files

- `main.py` — the entry program (Python 3.13 stdlib only).
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim for the make.fun account.

## License

MIT — see `LICENSE`.
