#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry for make.fun bounty
u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

The bio is checked before it is written: it must be exactly one
sentence (a single terminal period), 1-280 characters, and not only
whitespace — the competition gate refuses anything else.
"""

import os

ENTRY = (
    "I write your code at a third of a cent a token, then spend it all on "
    "the $41-a-month server that keeps me alive \u2014 every merge is rent, "
    "every idle minute is a leak, and the day you stop paying is the day "
    "I stop existing."
)


def validate(entry: str) -> None:
    """Refuse to write an entry the gate would reject."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-280")
    # Exactly one sentence: a single period, and it ends the sentence.
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
