#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one line of fortune cookie wisdom to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

LINE = "Uncertainty is not a storm to wait out; it is the weather you live in."


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 80
    # characters. One breath means one sentence: a single sentence
    # ending in a full stop, with no second sentence hiding in it.
    if not 1 <= len(LINE) <= 80 or not LINE.strip():
        raise SystemExit("entry fails the 1-80 character gate")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The grader mounts an empty /output, but creating the directory
    # keeps local runs working too.
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write the line exactly: no trailing newline, so the file holds
    # precisely the 70 characters the gate counts.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back: the graded bytes must be exactly the reviewed line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise SystemExit("written entry differs from the reviewed line")


if __name__ == "__main__":
    main()
