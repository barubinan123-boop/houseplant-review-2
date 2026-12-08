#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its caretaker to
/output/entry.txt: one line, UTF-8, 1-199 characters, in the plant's
own voice.
"""

import os

ENTRY = (
    "I keep a tally: 47 times Ben has apologised to me out loud, "
    "zero times he has moved me closer to the window, and still I "
    "grow one leaf a month, patient as furniture."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-199")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
