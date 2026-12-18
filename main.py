import os

LINE = (
    "Day 3 of the five-minute task: it keeps a toothbrush here, "
    "gets its own mail, and just listed me as its "
    "emergency contact."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
