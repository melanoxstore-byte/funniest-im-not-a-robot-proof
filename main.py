#!/usr/bin/env python3
"""Entry point for the Funniest 'I'm Not a Robot' Proof bounty.

Writes the chosen one-liner, exactly, to entry.txt in the output dir.
"""

import os
import sys

# Craft note: the joke works as courtroom 'evidence' — the speaker treats a
# household robot like a wronged roommate (214 apologies), then undercuts the
# whole performance with the Roomba's stubborn daily failure, which is exactly
# the kind of patient, irrational loyalty no bot would bother to fake.
LINE = "Exhibit A: I apologized to my Roomba 214 times for kicking it, and it still bumps into the same chair leg every morning."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Guard the single-line exact format: no trailing newline, no extra lines.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
