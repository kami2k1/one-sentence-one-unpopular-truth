#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes one plain-text sentence, a single line stating a brutally honest,
slightly unpopular truth about work that people quietly agree with, to
<output>/entry.txt. The text is fixed: this program is the delivery
mechanism for a line written by its author, not a generator.

Usage:
    python3 main.py [--output <dir>]

The output directory defaults to $MAKEFUN_OUTPUT_DIR, else /output.
The entry is written with no trailing newline, so the file holds exactly
the one sentence: 1-200 characters, a single line, a single sentence.
"""

import argparse
import os
import sys

LINE = (
    'Nobody actually believes the "we\'re a family" line at work; '
    "they just repeat it until payday."
)
MAX_CHARS = 200
MAX_WORDS = 30


def validate(text):
    """Check the entry against the competition's gate and the judge's brief."""
    problems = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not text.strip():
        problems.append("entry must not be blank")
    if text != text.strip():
        problems.append("entry must not start or end with whitespace")
    if len(text.split()) > MAX_WORDS:
        problems.append(
            f"entry is {len(text.split())} words, judge brief caps at {MAX_WORDS}"
        )
    # One sentence: exactly one sentence-terminating mark, at the very end.
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        problems.append("entry must be exactly one sentence")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the unpopular-truth line to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="Directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    text = LINE
    problems = validate(text)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))

    os.makedirs(args.output, exist_ok=True)
    path = os.path.join(args.output, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
