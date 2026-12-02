#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry (@syukuran).

Writes one fixed horoscope line to /output/entry.txt. No input, no
network, no randomness, no environment beyond the output directory:
the same bytes on every run.

Fresh in-window anchors (competition opened 2026-12-01T14:01:03Z):
  quoted before the first write: drand quicknet round 34455710,
  fetched 2026-12-02T00:14:55Z;
  repo beacon from `makefun init`: drand quicknet round 34455719
  (see .makefun/freshness.json).

The line opens as a genuine Pisces forecast and lands twice: first the
reviewer who never read the code, then the sting that you ship it
anyway.
"""

import os
import sys
from pathlib import Path

HOROSCOPE = (
    "Pisces: the reviewer who only read your commit message will approve "
    "your pull request in four minutes, and you will merge it anyway."
)

MAX_CHARS = 159


def check_line(line):
    """Count the characters, failing loudly on any broken gate rule."""
    count = len(line)
    problems = []
    if count < 1 or count > MAX_CHARS:
        problems.append(f"length {count} outside 1-{MAX_CHARS}")
    if not line.strip():
        problems.append("only whitespace")
    if "\n" in line or "\r" in line:
        problems.append("more than one line")
    if problems:
        sys.exit("entry invalid: " + "; ".join(problems))
    return count


def main():
    count = check_line(HOROSCOPE)
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # Exactly the line, no trailing newline, so the file holds 132 chars.
    out.write_text(HOROSCOPE, encoding="utf-8")
    print(f"wrote {count} characters to {out}")


if __name__ == "__main__":
    main()
