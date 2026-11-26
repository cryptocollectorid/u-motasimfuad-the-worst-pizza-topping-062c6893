#!/usr/bin/env python3
"""The Worst Pizza Topping — one-line entry for make.fun.

Writes the single pitch line to /output/entry.txt.
"""

LINE = "Introducing the Leftover Pizza: last week's pizza scraped off the box and served on this week's pizza — one regret, charged twice."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
