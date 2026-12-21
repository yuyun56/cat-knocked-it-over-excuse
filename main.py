#!/usr/bin/env python3
"""Write the cat's one-line excuse to entry.txt."""

import os
from pathlib import Path


LINE = (
    "It blocked my sunbeam and smelled like your favorite mug, so gravity "
    "and I reached an agreement—you're welcome."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
