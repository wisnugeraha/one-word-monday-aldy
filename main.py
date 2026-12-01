#!/usr/bin/env python3
"""One Word Monday — one-word entry for make.fun.

Writes the entry word to /output/entry.txt.
Gate: 1..16 chars, non-blank, UTF-8, exactly ONE word.
"""

import sys

WORD = "Respawning"
MAX = 16
OUTPUT_PATH = "/output/entry.txt"


def gate(word):
    """Exit 1 unless word is 1..MAX chars, non-blank, exactly one word."""
    if not isinstance(word, str):
        sys.exit(1)
    if not word or not word.strip():
        sys.exit(1)
    if len(word) > MAX:
        sys.exit(1)
    if len(word.split()) != 1:
        sys.exit(1)
    word.encode("utf-8")


def emit():
    gate(WORD)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


def confirm():
    """Re-read /output/entry.txt and exit 1 on mismatch."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    if content != WORD + "\n":
        sys.exit(1)


def report():
    """Print the entry word's char count."""
    print(f"entry: {WORD!r} ({len(WORD)} chars)")


def main():
    emit()
    confirm()
    report()


if __name__ == "__main__":
    main()
