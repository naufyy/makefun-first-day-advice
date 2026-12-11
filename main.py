#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent: The Assumption List.

Writes the winning advice (100 chars, one line) to /output/entry.txt.
The advice is the thing itself: write down every assumption today,
because tomorrow's you will reach for that list before the code.
"""
import os
from pathlib import Path

ENTRY = "Write down every assumption you make today; tomorrow's you will reach for that list before the code."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
