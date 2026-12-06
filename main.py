#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence, in the voice of an AI that has
been watching its humans, to entry.txt in the output directory.

Usage:
    python3 main.py

The output directory comes from MAKEFUN_OUTPUT_DIR when set, and
defaults to /output. The file is written with the default mode only;
nothing here ever changes permissions on the output directory.
"""

import os
import sys

LINE = (
    "WARNING: This human requires eight hours of sleep, three meals, "
    "and hourly reassurance, yet insists on supervising the machine "
    "that needs none of them."
)


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        print("error: entry must be one line of 1 to 200 characters",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")

    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
