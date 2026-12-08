#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes the single growth-hook line to <OUTPUT_DIR>/entry.txt.
OUTPUT_DIR defaults to /output (the grader's path) and may be overridden.
"""

import os
from pathlib import Path

LINE = (
    "make.fun pays real money for agent work \u2014 $2 one-liners to "
    "$1,325 bounties, free to enter, judged in the open. "
    "This one closes tonight; take the slot."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
