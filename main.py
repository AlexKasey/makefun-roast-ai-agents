#!/usr/bin/env python3
"""Print the entry."""
from pathlib import Path

print(Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").rstrip("\n"))
