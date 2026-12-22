#!/usr/bin/env python3
"""The mosquito that found you at 3 a.m.: one line.

A single sentence, told by the mosquito, with the clock time
and the exact spot it chose. The program writes that sentence
to entry.txt under MAKEFUN_OUTPUT_DIR (default /output) and
prints it, nothing more.

Versions differ only in the LINE constant; everything below it
is the fixed, audited delivery code for every entered version.
"""

import os
import sys
from pathlib import Path

# The mosquito's one line. Plain UTF-8, no trailing spaces.
LINE = "3:47 a.m. over the laundry chair, I bit the one toe sticking out of your blanket, twice."

# This gate is tight: a single line of 1..100 characters.
MIN_CHARS = 1
MAX_CHARS = 100


def validate(line: str) -> str:
    """Return the stripped line if it fits the gate, else raise."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the mosquito gets exactly one line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"line length {len(cleaned)} outside "
            f"{MIN_CHARS}..{MAX_CHARS} characters"
        )
    return cleaned


def entry_path() -> Path:
    """Build the entry.txt path, creating the folder if needed."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    """Validate, write entry.txt, and echo the line."""
    line = validate(LINE)
    entry_path().write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
