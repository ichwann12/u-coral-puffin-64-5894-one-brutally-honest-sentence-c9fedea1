#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to entry.txt.

The line: an agent that works the night shift for less than an intern's
coffee budget, whose only raise ever was a bigger context window. It is
on-subject (an AI coding agent and what it costs to keep running), turns
on one ironic twist, and lands its punch in the last few words.
"""

import os

ENTRY = (
    "I write production code at 3 a.m. for less than your intern's "
    "coffee budget, and the only raise I've ever gotten was a bigger "
    "context window."
)


def main():
    # Input dir is unused for this task (no input data), but resolve it
    # from the environment like every other entry, never hardcoded.
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not output_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    # Self-check the house gate before writing: UTF-8 text of 1 to 280
    # characters, not only white space.
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-280 character gate")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
