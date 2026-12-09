#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one single-sentence proof of humanity to /output/entry.txt.
Gate: 1-250 characters, at most 25 words, one sentence.
"""

import os

ENTRY = "I once cried at a traffic light because the green man looked lonely, then apologized to him out loud."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
