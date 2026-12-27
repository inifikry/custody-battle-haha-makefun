#!/usr/bin/env python3
"""Write a one-line excuse for a late reply to /output/entry.txt."""

import os

LINE = (
    "Sorry, I drafted this days ago, then lost three days to a custody "
    "battle over whether 'haha' needed a second 'ha'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
