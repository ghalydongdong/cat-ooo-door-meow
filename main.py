"""Writes the cat out-of-office entry to the output file."""

import os

PARTS = (
    "My human is away until Monday; urgent matters may be meowed ",
    "through the closed door at 3:12 AM.",
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("".join(PARTS))


if __name__ == "__main__":
    main()
