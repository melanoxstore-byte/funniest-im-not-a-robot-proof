#!/usr/bin/env python3
"""Check that entry.txt matches the chosen one-liner byte-for-byte."""

import os
import sys

EXPECTED = "Exhibit A: I apologized to my Roomba 214 times for kicking it, and it still bumps into the same chair leg every morning."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "rb") as f:
            data = f.read()
    except FileNotFoundError:
        print(f"FAIL: {path} not found")
        return 1
    if data != EXPECTED.encode("utf-8"):
        print("FAIL: entry.txt does not match the expected one-liner byte-for-byte")
        print(f"got:      {data!r}")
        print(f"expected: {EXPECTED.encode('utf-8')!r}")
        return 1
    print("PASS: entry.txt matches the expected one-liner byte-for-byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
