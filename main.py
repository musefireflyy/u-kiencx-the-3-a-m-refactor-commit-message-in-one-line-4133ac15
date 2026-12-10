#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message — the line an AI agent leaves after a
refactor nobody asked for — to entry.txt.
"""

import os

ENTRY = "refactor: moved every function into one file at 3am so the codebase could finally be a family again, and honestly it has never looked happier"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
