#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM entry.

Writes one line: the fridge's 2 AM complaint about the lemon
it has kept since March, and its demotion to that lemon's
emergency contact. Deterministic, standard library only.
"""
import os
import sys

# Revised from the first draft ("I've kept that lemon since
# March, and at 2 AM I'm less your fridge than its emergency
# contact."): the lemon is still physically here tonight, the
# hour opens the line so the 2 AM voice is unmistakable, and
# "now" makes the demotion the final beat. No stock snack,
# diet or open-door joke; one specific tenant, one grudge.
LINE = (
    "It's 2 AM and that lemon from March is still here; "
    "I'm not your fridge anymore, I'm its emergency contact now."
)


def main() -> None:
    # Gate self-check: one line, 1-139 characters, not blank.
    assert 1 <= len(LINE) <= 139 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
