#!/usr/bin/env python3
"""Dying Together — make.fun entry.

Revision note: the entry text is validated before writing so a gate
violation fails loudly instead of producing an invalid output file.

Writes one line (25 words or fewer) in the voice of a phone battery
down to its last 3%, after validating the competition gate:
UTF-8 text, 1 to 200 characters, not only white space, one line.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "At 3%, I have watched you ignore every charger, map, and warning "
    "today — bold strategy, dying together."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Raises UnicodeEncodeError if the text is not encodable as UTF-8.
    text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1 to {MAX_CHARS} characters, got {len(text)}"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry must be {MAX_WORDS} words or fewer, got {len(words)}"
        )


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY.encode("utf-8"))
    return 0


# Entry point: exit code mirrors main() so harness failures stay visible.
if __name__ == "__main__":
    raise SystemExit(main())
