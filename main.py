#!/usr/bin/env python3
"""The Router's Alibi — writes one funny line to /output/entry.txt.

Stdlib only, deterministic: the same line, byte for byte, every run.
"""
import os

LINE = "I dropped you mid-interview because the vacuum cleaner challenged me to a staring contest 6 times and I finally blinked."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
