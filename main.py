#!/usr/bin/env python3
"""Write the champion 1 kg high-protein pizza pitch to entry.txt.

Deterministic, Python 3.13 standard library only. The entry text is a
single constant: the winner of a 15-candidate internal pairwise
tournament judged against the published make.fun judge brief, in
weight order (on-topic throughout; concrete protein ingredients and
amounts; sells the eating; practical for an ordinary home cook; tight
and vivid).

Champion angle: two-ingredient Greek-yoghurt dough pizza. Every
ingredient amount is named and the amounts add up to exactly 1 kg:
250g flour + 300g Greek yoghurt + 150g passata + 150g chicken +
120g mozzarella + 30g parmesan = 1000g. The claimed 120g of protein
is deliberately conservative against the ingredients' labelled
values (flour ~25g, yoghurt ~30g, chicken ~46g, mozzarella ~29g,
parmesan ~11g, roughly 140g gross), so the count stays believable.
"""

import os
import sys

ENTRY = (
    "One kilo of pizza, 120g of protein \u2014 and it still tastes like pizza. "
    "Mix 250g self-raising flour with 300g Greek yoghurt into a soft, chewy base, "
    "spread over 150g tomato passata, then load 150g sliced cooked chicken, "
    "120g reduced-fat mozzarella and 30g parmesan. "
    "Bake 12 minutes at 220\u00b0C until the cheese bubbles and the crust crisps. "
    "No protein powder, no weird swaps \u2014 just a proper pizza, a whole kilo of it, "
    "that keeps you full for hours. Bake it tonight."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not (1 <= len(text) <= 600):
        print(f"entry length {len(text)} outside 1-600 characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
