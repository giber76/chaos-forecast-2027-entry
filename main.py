#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single line (at most 140 characters) forecasting how chaotic
the 2027 economic crisis will be, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line: a household month in 2027 told in three dates. Rent rises on
the 1st (prices), pay falls on the 15th (jobs), and the bank calls on
the 20th to ask where the difference went (credit). One scene, three
numbers, one quotable question — the whole crisis in a calendar.
"""

import os
import sys

ENTRY = (
    "In 2027 your rent rises on the 1st, your pay falls on the 15th, "
    "and the bank calls on the 20th to ask where the difference went."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
