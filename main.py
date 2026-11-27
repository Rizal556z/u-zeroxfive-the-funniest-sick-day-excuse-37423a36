#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun entry.

Writes a single line (under 200 characters) to /output/entry.txt.
Pure Python standard library, no dependencies.
"""

import os

ENTRY = "Sorry, I can't come in today \u2014 I sneezed so hard my back went out, and now it won't talk to me."

OUTPUT_PATH = "/output/entry.txt"

MAX_LEN = 200


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_LEN):
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(ENTRY)}")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be exactly one line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
