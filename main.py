#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office auto-reply line to entry.txt.
Standard library only, no network, deterministic.
"""

import os

LINE = "Out of office until Monday. My inbox is on holiday too, and honestly it's taking it more seriously than I am."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
