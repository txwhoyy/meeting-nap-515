"""Write the one-line meeting excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry — I wasn't asleep, I was buffering at slide 47 while Priya "
    "read the Q3 churn table in the voice of a weather report."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
