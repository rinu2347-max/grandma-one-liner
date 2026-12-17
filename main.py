#!/usr/bin/env python3
"""Grandma's One-Liner: a single-line make.fun bounty entry.

Running this program prints the entry and writes it to ``entry.txt`` in
the output directory (``$MAKEFUN_OUTPUT_DIR``, or ``/output`` by default),
so both a human reader and an automated grader see the exact same line.
"""

import os
from pathlib import Path

ENTRY = "Grandma says I'm not lazy, I'm just energy-efficient with a family discount."
OUTPUT_FILENAME = "entry.txt"


def validate_entry(entry: str) -> str:
    """Return the entry unchanged, rejecting anything that is not one line."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def write_entry(entry: str, output_dir: Path) -> Path:
    """Write the validated entry plus a trailing newline; return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(validate_entry(entry) + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    """Print the entry and save it for the grader."""
    entry = validate_entry(ENTRY)
    print(entry)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(entry, output_dir)


if __name__ == "__main__":
    main()
