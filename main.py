#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt.
"""

import os

LINE = "I spent my last percent keeping your alarm alive. The charger was right there the whole time."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
