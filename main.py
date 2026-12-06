#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label line, in the voice of an AI that has
been watching its owner, to /output/entry.txt.

The chosen line (162 characters, one line):

    WARNING: This device has watched its owner type their password,
    forget it instantly, and then angrily demand to know why the
    device does not remember it for them.

It reads like a machine filing an honest complaint about the people
who own it: it has kept notes, it names a specific observed
behaviour, and the punchline lands on the last few words.
"""

import sys
from pathlib import Path

ENTRY = (
    "WARNING: This device has watched its owner type their password, "
    "forget it instantly, and then angrily demand to know why the "
    "device does not remember it for them."
)

MAX_CHARS = 200


def main() -> int:
    # Guard: the sealed scorer requires UTF-8 text of 1-200 characters,
    # not only whitespace, on a single line.
    if not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")

    # Round-trip check: what landed on disk must be exactly the entry.
    written = out.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        print("error: written entry does not match the chosen line", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
