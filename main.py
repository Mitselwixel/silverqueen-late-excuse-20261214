#!/usr/bin/env python3
"""Write one short, sendable excuse for being late."""

import os
from pathlib import Path


EXCUSE = (
    "Sorry, I'm running late — Dad sent a seven-minute voice note "
    "this morning, and I listened at normal speed out of respect."
)


def output_path() -> Path:
    """Return the entry file inside the grader's output directory."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
