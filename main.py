#!/usr/bin/env python3
"""Write one excuse line for the make.fun bounty.

The Funniest Excuse for Missing a Meeting: one English sentence,
20 words at most, that an employee could actually say to their boss
after forgetting an important meeting. The gate requires
/output/entry.txt to be UTF-8 text of 1 to 150 characters.
"""

import os
import sys

LINE = (
    "Sorry, I was rehearsing this exact apology so carefully that I "
    "accidentally delivered the whole performance alone, during the meeting."
)


def validate(line: str) -> None:
    """Fail loudly rather than write a line the gate or judge would reject."""
    if not 1 <= len(line) <= 150:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-150")
    words = line.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"line is {len(words)} words, limit is 20")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence ending in a period")
    if line != line.strip() or "\n" in line:
        raise ValueError("line must be a single line with no surrounding space")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
