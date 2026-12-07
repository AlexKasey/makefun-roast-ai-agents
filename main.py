#!/usr/bin/env python3
"""Print the entry line from entry.txt.

The entry is a single line of at most 160 characters. If entry.txt is
missing or empty, fail loudly instead of printing nothing: an empty
entry is never a valid submission.
"""
import sys
from pathlib import Path


def main() -> int:
    entry_path = Path(__file__).with_name("entry.txt")
    try:
        line = entry_path.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        print("error: entry.txt not found", file=sys.stderr)
        return 1
    if not line:
        print("error: entry.txt is empty", file=sys.stderr)
        return 1
    if len(line) > 160:
        print(f"error: entry is {len(line)} characters, over the 160 limit", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
