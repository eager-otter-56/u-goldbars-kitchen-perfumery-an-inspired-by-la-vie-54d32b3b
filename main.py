"""Grandmother's Iris, Weighed in Grams

make.fun entry for u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.
Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
Gate: 1-800 characters. The text is 560 characters (562 UTF-8 bytes,
the curly apostrophe accounts for the difference) and is written
exactly, with no trailing newline added.
"""

import os

TEXT = 'My grandmother’s iris powder dusts the counter. Weigh 0.5g blackcurrant and 0.5g pear absolutes into 15g grape seed carrier. Stir, then add 1g jasmine, 1g orange blossom, and 2g iris absolute. Let sit 24h. Finally, blend in 3g praline, 2g vanilla, 1.5g patchouli, and 1.5g tonka bean absolutes. Mix gently for 2 min. Rest in a dark bottle for 7 days, shaking daily. Patch test: apply 1 drop to inner wrist, wait 24h; discard if redness or itch occurs. This inspired-by blend captures the sweet-earthy balance of La Vie Est Belle in a jar you can actually make.'


def main() -> None:
    # Gate self-check: fail loudly rather than emit an invalid entry.
    assert 1 <= len(TEXT) <= 800, f"entry text is {len(TEXT)} chars, gate is 1-800"
    # `or` (not a .get default) so an empty MAKEFUN_OUTPUT_DIR also
    # falls back to /output instead of crashing in makedirs("").
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
