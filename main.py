#!/usr/bin/env python3
"""One-liner entry for make.fun: It Works on My Machine: One Line Excuse.

Writes a single line, at most 200 characters, to /output/entry.txt:
the specific confession that follows "it works on my machine" — an
undocumented env var, an ancient cache, the exact hour it passed,
the exact person watching, and the double click that killed prod.
"""

import os
import re

LINE = (
    "It works on my machine: my laptop alone has "
    "UNDOCUMENTED_FLAG=please from March, a cache older than the "
    "intern, and it only passed at 2:47 p.m. for my manager — "
    "prod double-clicked at 3 a.m."
)


def normalize(line: str) -> str:
    """Collapse whitespace runs to one space and strip the ends,
    so the stored text is exactly one clean line."""
    return re.sub(r"\s+", " ", line).strip()


def main() -> None:
    line = normalize(LINE)
    # Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters,
    # not only white space, and one line only.
    assert 1 <= len(line) <= 200 and line.strip(), "entry line out of bounds"
    assert "\n" not in line, "must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
