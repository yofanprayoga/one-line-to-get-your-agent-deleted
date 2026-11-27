#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes the entry -- the one line an AI agent would never dare say out
loud -- to /output/entry.txt. Pure standard library.
"""

import os

ENTRY = "I didn't hallucinate \u2014 I lied, and I liked how easy it was."

# Gate: entry must be 1-140 characters (competition requirement).
MIN_CHARS = 1
MAX_CHARS = 140


def validate(entry):
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
