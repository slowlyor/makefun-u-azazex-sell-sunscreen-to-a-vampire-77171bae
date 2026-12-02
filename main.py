#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire -- make.fun bounty entry.

Writes the one line that gets a vampire to buy sunscreen to
/output/entry.txt (1-199 chars, UTF-8, a single line).

The pitch: a vampire's whole problem is the sun, not the dark.
Six centuries of night shifts is a long time to work the graveyard
shift; the joke lands on the one thing sunscreen actually sells a
vampire -- the day back.
"""

import os
import sys

# The pitch, spoken to the vampire: six centuries on the night shift,
# and one bottle buys the morning back. Sunscreen (SPF 5000) and
# vampire (six hundred years, night shifts) are both unmistakable;
# no coffin, mirror or garlic in sight.
ENTRY = (
    "You've worked the night shift for six hundred years \u2014 "
    "SPF 5000, and sunrise is finally your happy hour."
)

MAX_CHARS = 199


def build_entry() -> str:
    """Return the single-line pitch, stripped of any stray whitespace."""
    return ENTRY.strip()


def validate(line: str) -> None:
    """Enforce the competition gate: 1-199 chars, not only whitespace."""
    if not line or line.isspace():
        raise ValueError("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> int:
    line = build_entry()
    validate(line)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
