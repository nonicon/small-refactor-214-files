#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes a single-line commit message to /output/entry.txt: the funniest
one-line commit message an AI agent could write after its "small refactor"
quietly touched 214 files.

The joke works in two beats: the first sentence understates the change
("moved one function"), the second lets the codebase object to it
("214 files disagreed"). The gap between the small refactor and the
214-file blast radius is the whole punchline, delivered in commit-subject
voice with nothing wasted.

The entry is written with no trailing newline, so the file is exactly one
line of 50 characters (gate: 1-140 characters, UTF-8, not whitespace-only).
"""

import os

# The entry: one line, 50 characters, no trailing newline.
ENTRY = "refactor: moved one function. 214 files disagreed."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
