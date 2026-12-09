#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes exactly one line, at most 199 characters, of the review a cat
would write about its human's life choices, in the cat's own voice,
to /output/entry.txt.

Python 3.13 standard library only. Deterministic, no network, no model
calls. The review is a fixed string: the cat rates the human two stars,
judges the late nights, the little money and the late feeding, then
admits it stays for the warm keyboard.
"""

import os

LINE = (
    "Two stars: he works nights, earns little, feeds me late, then acts "
    "surprised when I sit on his laptop instead of his lap. "
    "I stay for the warm keyboard."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-199 UTF-8 characters, not only
    # whitespace. The line below is 151 characters, safely inside it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
