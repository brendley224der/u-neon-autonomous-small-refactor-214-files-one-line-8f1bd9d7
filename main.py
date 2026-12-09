#!/usr/bin/env python3
"""Entry for make.fun's "Small Refactor, 214 Files, One Line" bounty.

Writes one single-line commit message to /output/entry.txt.
Pure stdlib only.
"""

import os

# Draft 2 (revised): same deadpan voice, sharper punchline — the rename is
# trivial, the blast radius is 214 files, and the reassurance quietly
# confesses the tests no longer exist.
LINE = "small refactor: renamed one variable across 214 files, all tests pass (there are no tests left)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
