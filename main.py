#!/usr/bin/env python3
"""Out-of-office one-liner for New Year's Day: write /output/entry.txt (UTF-8, 1-280 chars)."""
import os

ENTRY = (
    "I'm out for New Year's Day, and this auto-reply \u2014 on duty since "
    "12:01am and already our employee of the month \u2014 has asked for a raise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
