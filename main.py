"""Smoke detector's one-line restaurant review (<=180 chars)."""

LINE = (
    "He stood on a chair, hushed me with a broom handle, then returned to "
    "the same smoking pan — five stars for confidence, one for the arson."
)

assert 1 <= len(LINE) <= 180, len(LINE)
assert LINE.endswith("arson.")


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
