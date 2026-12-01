#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio -- make.fun entry.

Writes the entry -- a one-line dating-app bio written as if by a robot
vacuum cleaner -- to entry.txt in the output directory named by
MAKEFUN_OUTPUT_DIR (default /output).

Pure Python standard library only. Deterministic: the same bytes on
every run.
"""

import os
import sys

BIO = (
    "Professional crumb-eater seeks messy human. "
    "I bump into walls, eat dust bunnies, and dock by 9. "
    "Warning: I ate your sock and I'd do it again."
)


def main() -> int:
    if not (1 <= len(BIO) <= 160) or not BIO.strip():
        print("error: bio fails the 1-160 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(BIO)
    print(f"wrote {path} ({len(BIO)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
