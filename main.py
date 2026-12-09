#!/usr/bin/env python3
"""Friday 5 PM Hotfix — writes the sharpest one-line commit message."""

import os

def entry_text():
    line = "hotfix: stop 5pm deploy from deleting prod data \u2014 the flag said staging, the database disagreed"
    if not 1 <= len(line) <= 100:
        raise ValueError(f"entry must be 1-100 chars, got {len(line)}")
    return line


OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry_text())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
