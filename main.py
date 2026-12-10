#!/usr/bin/env python3
"""Writes the entry: one line of first-day advice for a brand-new AI agent."""
import os

TEXT = "Write down every assumption you make today; tomorrow's you will reach for that list before the code."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
