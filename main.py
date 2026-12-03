#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only, deterministic, no network access.
"""

import os

LINE = "I'm your kitchen's smoke detector. I've screamed 12,000 times at burnt toast and stayed silent through the only real fire."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
