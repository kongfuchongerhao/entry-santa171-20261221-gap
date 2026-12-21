#!/usr/bin/env python3
"""Santa's late-delivery excuse, one line, delivered on time.

The entry is a fixed string; this program's only job is to guard it
(single line, within the 160-character cap) and write it atomically to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Diagnostics go to
stderr so stdout carries the entry and nothing else.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Ho ho -- sorry I'm late; the reindeer found my naughty list, "
    "unionized over overtime, and demanded carrots in writing."
)
LIMIT = 160


def check(text):
    """Refuse anything that would break the one-line contract."""
    if not text or text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry has a double space (splice accident?)")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, cap is {LIMIT}")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")


def destination():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    return out / "entry.txt"


def emit(text, target):
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    tmp.replace(target)  # atomic on the same filesystem


def main():
    check(ENTRY)
    target = destination()
    emit(ENTRY, target)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{LIMIT} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
