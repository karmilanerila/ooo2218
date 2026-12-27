import os

ENTRY = (
    "One star. Tasting menu at 7:42: toast, oven mitt, tea towel, curtains, "
    "chicken, apology, takeaway pizza. I announced every course at full volume. Nobody clapped."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
