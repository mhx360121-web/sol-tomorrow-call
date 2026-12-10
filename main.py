#!/usr/bin/env python3
"""The call for tomorrow: $58.20. The $58.58 low printed on both Dec 8 and Dec 9, inside a month-long downtrend, so a third test tends to wick through the level as stops fire before buyers step in.
"""
import os

LINE = "Down to $58.20 — SOL tests the $58.58 double bottom a third time and slips through before buyers step in; the month-long downtrend still owns the tape."

LIMIT = 160  # the competition caps the entry at 160 characters


def main() -> None:
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
