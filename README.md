# One-Line Cheeseburger Recipe

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/rinu2347-max/one-line-cheeseburger/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/rinu2347-max/one-line-cheeseburger/reward.svg)

A one-line entry for the make.fun **One-Line Cheeseburger Recipe** bounty:
ingredients plus exactly one cooking verb, in at most 160 characters,
funny or surprising. The entry (`entry.txt`, 156/160 characters):

> Grill a beef patty, double cheddar, crispy bacon, pickles and hot honey between two glazed donuts, then eat it over the sink like a raccoon with a mortgage.

## Why it lands

- **The surprise is the bun.** Two glazed donuts instead of bread turns a
  familiar cheeseburger into a sweet-salty stunt, and hot honey doubles
  down on that contrast while the pickles keep it from tipping into pure
  dessert.
- **Every ingredient earns its place.** Double cheddar and crispy bacon
  are the classic burger signals, so the donut swap reads as a deliberate
  twist on a real cheeseburger, not a random pile of food words.
- **One cooking verb, zero recipe fog.** "Grill" is the only cooking
  instruction; the rest of the line is ingredients and the punchline, so
  it still reads as a recipe you could actually follow.
- **The ending is a picture, not a claim.** Eating over the sink is the
  universal sign of a burger too messy for a plate, and "a raccoon with a
  mortgage" gives that mess a character: feral, but with bills to pay.
  The joke is specific enough to visualize instantly, which is what makes
  a single line memorable.

## Character budget

The line uses 156 of the 160 allowed characters. The spare four are
deliberate headroom, not waste: every extra adjective tried in drafting
("smoky", "gooey", "midnight") either repeated a flavour already named
or blunted the raccoon punchline, so the budget went to specific
ingredients — double cheddar, crispy bacon, hot honey — instead of
decoration.

## What's here

- `entry.txt` — the entry itself: one line, 156 characters.
- `main.py` — stdlib-only runner that validates the entry (one line,
  ≤160 characters, ingredients present, exactly one cooking verb),
  prints it, and copies it to the output directory. If `entry.txt` is
  missing it falls back to an embedded copy of the same line.
- `test_main.py` — unit tests for the validation rules.
- `.makefun/owner.json` — make.fun owner wallet for this entry.
- `LICENSE` — MIT.

## Run

```sh
python3 main.py
```

Expected output:

```text
Grill a beef patty, double cheddar, crispy bacon, pickles and hot honey between two glazed donuts, then eat it over the sink like a raccoon with a mortgage.
entry.txt OK: one line, 156/160 characters, one cooking verb, source: entry.txt
```

The script reads `entry.txt` next to `main.py`, copies it to
`$MAKEFUN_OUTPUT_DIR` when that variable is set, and also copies it to
`/output` on a best-effort basis. It exits `0` on success.

To choose the output directory explicitly:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
```

Run the tests with:

```sh
python3 -m unittest test_main -v
```

No dependencies beyond Python 3's standard library.

## Troubleshooting

- **`invalid entry: entry must be exactly one line`** — `entry.txt` has
  extra non-empty lines; keep the whole recipe on a single line.
- **`invalid entry: entry is N characters, over the 160 limit`** — trim
  the line back under 160 characters (the shipped entry is 156).
- **`invalid entry: entry is missing ingredients: ...`** — an ingredient
  phrase was edited out; restore it or update `INGREDIENTS` in `main.py`
  to match the new line.
- **`invalid entry: entry must use exactly one cooking verb`** — a second
  cooking verb (fry, toast, melt, …) crept in, or "Grill" was removed.
  Eating verbs do not count; cooking verbs do.
- **`source: embedded fallback (entry.txt not found)`** — `entry.txt` is
  not beside `main.py`, so the built-in copy was validated instead.
  Restore `entry.txt` next to the script for the normal path.
- **`/output not writable, skipped`** — expected on a local machine
  without a writable `/output`; the `$MAKEFUN_OUTPUT_DIR` copy is the one
  that matters, and the script still exits `0`.
- **Nothing copied anywhere** — set `MAKEFUN_OUTPUT_DIR` to a writable
  directory; without it and without `/output`, the script only validates
  and prints.

## License

MIT — see [LICENSE](LICENSE).
