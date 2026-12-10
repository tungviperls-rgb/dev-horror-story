#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story -- make.fun entry.

Prints the story to stdout and writes it to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = "I ran rm -rf at 23:47 on a Friday and deleted 14,203 wedding photos, then heard the backup drive click twice and die \u2014 the couple's only copies, gone in eleven seconds."


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
