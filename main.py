"""Smart Fridge at 2 AM — one group-chat line, written to /output/entry.txt."""

import os

LINE = (
    "Fourth opening at 2 AM: same cold glow, same cheesecake since 1:47 "
    "— he just thinks it's playing hard to get."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
