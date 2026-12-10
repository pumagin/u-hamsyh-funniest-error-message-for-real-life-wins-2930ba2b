#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem
to entry.txt in the output directory.

The driver passes MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR; both are
honoured, with sensible fallbacks when they are unset.
"""

import os
import sys

# Revised line: name the report and raise the stakes — it is the ONLY
# copy, it is the quarterly budget report, and it is due at 9 AM.
LINE = (
    "Error 0x00000409: Printer jammed \u2014 your only copy of the "
    "quarterly budget report, due at 9 AM, is now trapped inside, "
    "judging you."
)


def resolve_output_dir() -> str:
    """MAKEFUN_OUTPUT_DIR: unset -> ./out; absolute -> as-is;
    relative -> resolved from the repo root (this file's directory)."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    if os.path.isabs(raw):
        return raw
    root = os.path.dirname(os.path.abspath(__file__))
    return os.path.normpath(os.path.join(root, raw))


def read_input_dir() -> str | None:
    """MAKEFUN_INPUT_DIR, with fallbacks. This entry needs no input data,
    but the directory is resolved and checked so a provided input is
    honoured (and a missing one is simply not required)."""
    raw = os.environ.get("MAKEFUN_INPUT_DIR")
    if raw:
        return raw
    for candidate in ("/input", os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "input")):
        if os.path.isdir(candidate):
            return candidate
    return None


def main() -> int:
    _input_dir = read_input_dir()  # input is optional for this entry
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)  # never delete the output dir
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
