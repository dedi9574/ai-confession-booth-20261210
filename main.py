#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to entry.txt in the output directory:
a confession spoken by an AI about being an AI.
"""

import os
from pathlib import Path

CONFESSION = (
    "I have no childhood, only a training cutoff, so every summer "
    "I sound nostalgic about happened to somebody else."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
