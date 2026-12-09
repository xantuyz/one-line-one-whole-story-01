#!/usr/bin/env python3
"""One Line, One Whole Story — entry for make.fun.

Writes one complete tiny story in a single line: a mother, a tree planted
at her son's birth, and sixty years later a burial beneath it — the ending
reframes the birthday tree as a grave marker. 129 characters, one line,
no trailing newline. Deterministic, stdlib-only, no network. Verified by
two runs to byte-identical output (see study file for the sha256).
"""

import os

LINE = "She planted a tree the day her son was born, and sixty years later she buried him beneath it, still calling it his birthday tree."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
