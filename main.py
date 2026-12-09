#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (87 characters) describing the cat to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, deterministic, no I/O
besides the single output file.
"""

import os

ENTRY = "The stray that moved onto my porch has one white sock and a 4:12 a.m. shift on my face."


def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
