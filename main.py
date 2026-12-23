#!/usr/bin/env python3
"""Validate and print the one-line cheeseburger entry.

Stdlib only. Reads ``entry.txt`` next to this file; if that file is
missing, falls back to the embedded copy of the entry so the runner
still works from a bare checkout of just this script. Validation
enforces the bounty rules: exactly one line, at most 160 characters,
the named ingredients present, and exactly one cooking verb.

When ``$MAKEFUN_OUTPUT_DIR`` is set, ``entry.txt`` is copied there;
copying to ``/output`` is attempted best-effort. Exits 0 on success.
"""

import os
import re
import shutil
import sys
from pathlib import Path

MAX_CHARS = 160

FALLBACK_ENTRY = (
    "Grill a beef patty, double cheddar, crispy bacon, pickles and hot "
    "honey between two glazed donuts, then eat it over the sink like a "
    "raccoon with a mortgage."
)

INGREDIENTS = (
    "beef patty",
    "double cheddar",
    "crispy bacon",
    "pickles",
    "hot honey",
    "glazed donuts",
)

# Cooking verbs that would count against the one-verb rule. The entry
# uses exactly one of these ("Grill"); "eat" is deliberately absent,
# because eating is not cooking.
COOKING_VERBS = (
    "grill", "fry", "bake", "roast", "sear", "toast", "melt", "boil",
    "steam", "smoke", "broil", "saute", "sauté", "simmer", "poach",
    "braise", "char", "microwave", "air-fry", "deep-fry",
)


def validate(text):
    """Return the single entry line, or raise ValueError with the reason."""
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) != 1:
        raise ValueError(f"entry must be exactly one line, got {len(lines)}")
    line = lines[0].strip()
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    lowered = line.lower()
    missing = [item for item in INGREDIENTS if item not in lowered]
    if missing:
        raise ValueError(f"entry is missing ingredients: {', '.join(missing)}")
    # Match inflected forms too ("grilled", "toasting"), so a second
    # cooking verb cannot sneak in disguised as an adjective.
    verbs = [
        verb
        for verb in COOKING_VERBS
        if re.search(rf"\b{re.escape(verb)}(?:e|ed|es|ing|s)?\b", lowered)
    ]
    if len(verbs) != 1:
        raise ValueError(
            f"entry must use exactly one cooking verb, found {verbs or 'none'}"
        )
    return line


def copy_entry(src_text, dest_dir):
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.txt"
    dest.write_text(src_text.rstrip("\n") + "\n", encoding="utf-8")
    return dest


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    if src.is_file():
        raw = src.read_text(encoding="utf-8")
        source = "entry.txt"
    else:
        raw = FALLBACK_ENTRY
        source = "embedded fallback (entry.txt not found)"
    try:
        line = validate(raw)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    print(line)
    print(
        f"entry.txt OK: one line, {len(line)}/{MAX_CHARS} characters, "
        f"one cooking verb, source: {source}"
    )
    out_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_env:
        try:
            print(f"copied to {copy_entry(line, Path(out_env))}")
        except OSError as exc:
            print(f"could not copy to {out_env}: {exc}", file=sys.stderr)
            return 1
    try:
        print(f"copied to {copy_entry(line, Path('/output'))}")
    except OSError as exc:
        print(f"/output not writable, skipped: {exc}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
