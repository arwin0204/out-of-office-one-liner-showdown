#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry.

Writes a single out-of-office auto-reply line to /output/entry.txt.
Deterministic: the text is a literal in this file; no network, no
randomness, no clock, no file reads outside this program.
"""

import os

ENTRY = (
    "Away until Monday \u2014 your email is safe in my inbox, "
    "keeping my unread books company. Back soon, I promise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
