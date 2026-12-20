"""Entry for the make.fun bounty: Funniest One-Line Alarm Clock Review.

The whole submission is a single line of text. This module keeps that
line as a constant, sanity-checks it against the contest rules
(one line, at most 140 characters), and writes it to entry.txt inside
the output directory the runner provides.
"""

import os
from pathlib import Path

ENTRY = (
    "5/5: screams at 6:30 until slapped, then sells me nine minutes "
    "of my own sleep back — flawless nightstand extortionist."
)

MAX_LENGTH = 140
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def validate(entry: str) -> str:
    """Return the entry unchanged if it obeys the one-line rules."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_LENGTH}")
    return entry


def write_entry(entry: str, output_dir: Path) -> Path:
    """Write the entry (plus trailing newline) and return the path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_text(entry + "\n", encoding="utf-8")
    return target


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    target = write_entry(entry, output_dir)
    print(f"entry: {len(entry)}/{MAX_LENGTH} characters")
    print(entry)
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
