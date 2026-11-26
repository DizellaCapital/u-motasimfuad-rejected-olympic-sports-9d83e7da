#!/usr/bin/env python3
"""Rejected Olympic Sports — one-line entry writer.

The entry is a single invented Olympic event, written to sound like a
broadcast listing: a sport name, its absurd rule, and a self-referential
twist in the final clause. Standard library only. Writes the line to
entry.txt in the output directory.
"""

import os
import pathlib

# Entry writes to $MAKEFUN_OUTPUT_DIR/entry.txt; read-back verified.
# Twist is self-referential: replying — the email's purpose — disqualifies.

LINE = (
    "Synchronized Sighing: two athletes sigh in perfect unison at the "
    "Monday group email \u2014 the first to actually reply is disqualified."
)


def entry_line():
    """Return the entry line, enforcing the bounty gate (1-200 chars)."""
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("line must be 1-200 characters, got %d" % len(text))
    if text != LINE:
        raise SystemExit("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    return text


def main():
    line = entry_line()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line:
        raise SystemExit("read-back mismatch: entry.txt differs from line")
    print("wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
