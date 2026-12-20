"""Funniest One-Line Alarm Clock Review — make.fun entry.

Writes the one-line review to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "5/5: screams at 6:30 until slapped, then sells me nine minutes "
    "of my own sleep back — flawless nightstand extortionist."
)


assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 140


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
