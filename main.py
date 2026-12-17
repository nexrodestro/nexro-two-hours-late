#!/usr/bin/env python3
import os
import sys

TEXT = "Sorry, two hours late: I dreamed I asked for the morning off, you said yes, and dream-you was extremely convincing."


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
