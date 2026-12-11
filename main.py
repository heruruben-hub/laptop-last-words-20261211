#!/usr/bin/env python3
"""Write a dying laptop's funniest last line to /output/entry.txt."""

import os
import sys

LINE = "T-tell my charger I loved him, delete my history — 1%, flickering, and you never hit save."


def main() -> None:
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    for path in (target, "./entry.txt"):
        try:
            parent = os.path.dirname(os.path.abspath(path))
            os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
