#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one single-sentence proof of humanity to /output/entry.txt.
Gate: 1-250 characters, at most 25 words, one sentence.
"""

import os

# Comic beat: an AI would never admit to crying over a traffic light,
# let alone apologizing to it out loud. The proof is the embarrassingly
# specific, very human overreaction to an inanimate pedestrian signal.
SETUP = "I once cried at a traffic light because the green man looked lonely,"
PUNCHLINE = "then apologized to him out loud."

ENTRY = f"{SETUP} {PUNCHLINE}"


def main() -> None:
    # Gate guard: the kit requires 1-250 chars, at most 25 words, one sentence.
    assert 1 <= len(ENTRY) <= 250, f"entry length {len(ENTRY)} outside 1-250"
    assert len(ENTRY.split()) <= 25, f"entry has {len(ENTRY.split())} words (>25)"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
