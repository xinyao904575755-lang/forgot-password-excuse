#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Writes exactly one funny excuse line (max 140 characters) to
/output/entry.txt, the path the competition harness reads.
Deterministic: the same line every run.
"""

import os

LINE = (
    "My password is my dog's birthday, but I keep typing my ex's birthday "
    "instead \u2014 apparently my fingers haven't moved on either."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Verify what actually landed on disk, not just what we intended to write.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written content differs from LINE"
    assert 1 <= len(written) <= 140
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
