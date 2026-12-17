#!/usr/bin/env python3
"""Write the competition artifact: one three-word production outage alert.

Exactly three words precede the parenthesis; the whole line is 49 characters
of UTF-8, well inside the 1-140 gate. ALERT is a constant and nothing here
reads the clock, the filesystem or the environment beyond the output path,
so every run writes byte-identical output.

Destination: $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output.
"""

import os
import sys

ALERT = "Database Accepting Writes (nowhere in particular)"


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main() -> int:
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ALERT + "\n")
    print(ALERT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
