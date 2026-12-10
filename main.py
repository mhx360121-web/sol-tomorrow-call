#!/usr/bin/env python3
"""Tomorrow's call: $58.20. The $58.58 low printed twice in a month-long downtrend, so a third test is likely to wick through it as stops fire before buyers step in.
"""
import os

# The entry, exactly as submitted.
LINE = (
    "Down to $58.20 — SOL tests the $58.58 double bottom "
    "a third time and slips through before buyers step in; "
    "the month-long downtrend still owns the tape."
)

LIMIT = 160  # the entry may not exceed 160 characters


def main() -> None:
    """Write the competition's one-line entry to /output/entry.txt."""
    # Strip stray whitespace so the cap counts the text as submitted.
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
