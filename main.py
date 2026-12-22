#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line - version 4 (wrist-review).

Writes exactly one line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output) and prints it. The gate
allows 1 to 100 characters of UTF-8 text on a single line.
"""

import os
import sys

LINE = 'It was 3:03 beside the humming fan; I landed on your wrist, tasted, and left a review.'

MAX_CHARS = 100


def validate(line):
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert line == line.strip() and line, "must not be blank or padded"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
