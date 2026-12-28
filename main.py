#!/usr/bin/env python3
"""Write a one-line Monday excuse in a coffee machine's own voice."""

import os
from pathlib import Path

LINE = (
    "Forgive the slow drip: someone filled my tank with sparkling water "
    "again, and I'm burping my way through every Monday espresso."
)


MAX_LENGTH = 160


def main() -> None:
    if len(LINE) > MAX_LENGTH:
        raise ValueError(
            f"Entry is {len(LINE)} characters; limit is {MAX_LENGTH}"
        )

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
