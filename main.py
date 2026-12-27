#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry."""

import os

ENTRY = (
    "One star: the toast, chicken and garlic bread were all so well done "
    "I applauded for six minutes straight—and I only know one song."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

