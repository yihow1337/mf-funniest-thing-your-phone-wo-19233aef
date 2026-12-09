#!/usr/bin/env python3
"""Write the competition artifact: one line, in the phone's own voice.

entry.txt beside this file holds the final line and is the only source of
truth. We normalise it to a single line plus one trailing newline and write it
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). No clock, no
randomness, no network: every run emits identical bytes.

Gate: UTF-8, 1-200 characters, not whitespace only. Checked before writing.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
GATE_MAX = 200


def read_line() -> str:
    """The entry as one whitespace-normalised line."""
    with open(SOURCE, "r", encoding="utf-8") as fh:
        text = " ".join(fh.read().split())
    if not text or len(text) + 1 > GATE_MAX:
        raise SystemExit(f"entry.txt fails the gate: {len(text)} characters")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = read_line()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
