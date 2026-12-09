#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes exactly one line (max 200 characters) describing the cat to
/output/entry.txt. Python 3.13, standard library only — the grading
sandbox installs nothing, so this file imports nothing at all.

The line: one exact cat, one exact ritual. A one-eyed orange tabby who
wakes his human at 4 a.m. to admire a bowl that is already full — looks,
behaviour and a small crime in a single breath, and no other cat could
wear it.
"""

import os

# The entry: 162 characters, one line, no trailing newline in the file
# (the gate counts the text itself; a newline would add a character).
LINE = (
    "My one-eyed orange tabby Miko wakes me at 4 a.m. by sitting on my "
    "chest and yelling, then marches me to his food bowl \u2014 already "
    "full \u2014 just to watch me admire it."
)


def main() -> None:
    # Self-check against the gate: UTF-8 text, 1-200 characters, not
    # only whitespace, and a single line.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"

    # The sandbox hands the entry /output/entry.txt; honour an override
    # only so the file can be exercised locally without root paths.
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
