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
from pathlib import Path

LINE = (
    "Pisces: the reviewer who only read your commit message will approve "
    "your pull request in four minutes, and you will merge it anyway."
)
MAX_CHARS = 159


def validate(line):
    """Return the character count, or raise if the line breaks a gate."""
    n = len(line)
    if n < 1 or n > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {n}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return n


def main():
    n = validate(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {n} characters to {target}")


if __name__ == "__main__":
    main()
