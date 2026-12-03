#!/usr/bin/env python3
"""The Router's Alibi — writes one funny line to /output/entry.txt.

Stdlib only, deterministic: the same line, byte for byte, every run.
"""
import os

LINE = "I dropped you mid-interview because the vacuum cleaner challenged me to a staring contest 6 times and I finally blinked."


def main() -> None:
    # Gate guard: the line must be a non-empty UTF-8 string of 1-140
    # characters. Rejects bad constants before anything is written.
    if not isinstance(LINE, str):
        raise SystemExit(f"LINE must be a str, got {type(LINE).__name__}")
    LINE.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 data
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(
            f"LINE must be 1-140 characters, got {len(LINE)}"
        )
    if not LINE.strip():
        raise SystemExit("LINE must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
