#!/usr/bin/env python3
"""3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes the single recipe line to /output/entry.txt and asserts the
competition gate (UTF-8 text, 1-160 chars, not only whitespace).
"""
import os
import sys

# The entry: one line, 154 chars. Transformation verb + sensory cue first
# (blister till they burst and jam), three named ingredients (cherry
# tomatoes, burrata, crusty bread), exact quantity (300g), price contrast
# ($4 of shopping vs $38 antipasto) as the "tastes expensive" proof.
# Density check: every clause carries a number or a sensory change —
# 300g, burst-and-jam, $4 vs $38; no filler adjective survives alone.
RECIPE = (
    "Blister 300g cherry tomatoes till they burst and jam, tear in burrata, "
    "drag crusty bread through the juices \u2014 $4 of shopping, tastes like "
    "a $38 antipasto."
)


def main() -> int:
    text = RECIPE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-160 chars, not only
    # whitespace. Assert it here so a bad line fails loudly, never silently.
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text) <= 160, f"entry is {len(text)} chars, gate max is 160"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")  # raises if not valid UTF-8
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
