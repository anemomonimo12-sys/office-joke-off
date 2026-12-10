#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, in a single sentence,
to /output/entry.txt.
"""

import os

JOKE = (
    "The fastest way to end a meeting is to ask who owns the action item, "
    "because suddenly everyone has somewhere else to be."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
