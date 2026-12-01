#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope - a make.fun program/v1 entry.

Writes one horoscope line for a programmer to /output/entry.txt, and
prints the same text to stdout.
"""

import os
import sys

ENTRY = (
    "This week, a stranger's approval changes everything: a senior "
    "engineer you have never met will approve your pull request "
    "without reading a single line."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 159
# characters, not only white space.
GATE_MAX_CHARS = 159


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{GATE_MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
