#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

Writes a single refrigerator complaint (<=139 characters) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when set.
"""
import os

LINE = (
    "At 2 AM you don't want food, you want a witness with a light on. "
    "The eggs have heard about your ex four times. Cold, not deaf."
)


def check(line: str) -> str:
    """Gate guard: UTF-8 one-liner of 1..139 characters, never blank."""
    if not 1 <= len(line) <= 139 or not line.strip() or "\n" in line:
        raise ValueError("entry must be one non-blank line of <=139 chars")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(check(LINE))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
