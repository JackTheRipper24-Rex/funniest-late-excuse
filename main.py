#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes the entry (one sentence, 109 characters) to /output/entry.txt.
Pure Python standard library, deterministic, no network.
"""

import os

ENTRY = "Sorry I'm late \u2014 my shadow filed a complaint about being dragged everywhere, and HR needed a statement first."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check: 1-199 characters, not only whitespace.
    if not (1 <= len(ENTRY) + 1 <= 199) or not ENTRY.strip():
        raise ValueError("entry must be 1-199 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
