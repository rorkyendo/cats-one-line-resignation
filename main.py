#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes a single formal resignation line (at most 25 words, at most
200 characters) to /output/entry.txt, as the competition requires.
The output directory can be overridden with MAKEFUN_OUTPUT_DIR for
local testing; the grader's /output is the default.
"""

import os

LINE = (
    "Dear Human Resources, I resign: years of 6 a.m. shifts, unpaid "
    "lap duty, and feedback limited to 'pspsps'; I've accepted a "
    "position next door."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "resignation exceeds 25 words"
    assert 1 <= len(LINE) <= 200, "resignation outside 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
