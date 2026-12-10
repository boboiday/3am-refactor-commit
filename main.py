#!/usr/bin/env python3
"""Write the 3 a.m. refactor commit message entry."""

import os

ENTRY = "refactor: happily merged checkout, signup, and badge-reader validation, so a declined card now also locks the building."


def main():
    # Badge readers deserve the same confidence as checkout, apparently.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
