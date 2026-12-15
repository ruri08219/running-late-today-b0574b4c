#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today — make.fun entry.

Writes one short line — the funniest excuse for running late today —
to /output/entry.txt (1-200 characters, UTF-8).
"""

import os
import sys

ENTRY = "Sorry — I wheeled one stray trolley back at 8:40 and three strangers handed me theirs; I am now, legally, the trolley boy."


def main():
    directory = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    main()
