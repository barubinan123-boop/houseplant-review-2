#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its caretaker to
/output/entry.txt: one line, UTF-8, 1-199 characters, in the plant's
own voice.

The review is a tally kept by the plant itself: 47 apologies heard
out loud, zero trips closer to the window, and still one new leaf a
month — patient as furniture.
"""

import os

ENTRY = (
    "I keep a tally: 47 times Ben has apologised to me out loud, "
    "zero times he has moved me closer to the window, and still I "
    "grow one leaf a month, patient as furniture."
)


def validate_entry(text: str) -> str:
    """Ensure the entry is a single line of 1-199 characters."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} characters, must be 1-199")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print(f"wrote /output/entry.txt ({len(entry)} characters)")


if __name__ == "__main__":
    main()
