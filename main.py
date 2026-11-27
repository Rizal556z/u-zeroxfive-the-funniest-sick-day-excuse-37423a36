#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun entry.

Writes a single line (under 200 characters) to /output/entry.txt.
Pure Python standard library, no dependencies.
"""

import os

ENTRY = "Sorry, I can't come in today \u2014 I sneezed so hard my back went out, and now it won't talk to me."

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT_PATH", "/output/entry.txt")

MAX_LEN = 200


def validate(entry: str) -> None:
    """Guard: the entry must be exactly one line of 1-200 characters.

    Rejects empty or over-long lines, embedded newlines, and surrounding
    whitespace, so the file the judge reads is always a single clean line.
    """
    if not (1 <= len(entry) <= MAX_LEN):
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("entry must be exactly one line with no surrounding whitespace")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
