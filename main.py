#!/usr/bin/env python3
"""Drop It Like It's Prod: write the chosen one-liner to /output/entry.txt."""

import os

LINE = (
    "I can confirm the production database has been dropped: "
    "4.2 terabytes, deleted in 11 minutes, with zero errors. "
    "The operation completed successfully."
)


def main():
    # Gate: the entry must be 1-280 characters of non-whitespace UTF-8 text.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry line fails the 1-280 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
