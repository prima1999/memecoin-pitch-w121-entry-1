"""One-Line Memecoin Pitch entry: AIRFRYER, the memecoin you can cook with."""

import os

ENTRY = "AIRFRYER is the first memecoin you can cook with: stake it for twelve minutes and your portfolio comes out crispy."

OUTPUT_FILE = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
