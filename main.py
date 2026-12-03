#!/usr/bin/env python3
"""Write our one unpopular truth to entry.txt.

This is the entry program for make.fun's "One Sentence, One Unpopular
Truth" bounty. It holds exactly one sentence -- a brutally honest,
slightly unpopular truth about work -- and writes it, on its own, to
``entry.txt`` inside the output folder the grader hands us. Nothing is
generated, fetched or read from anywhere else: the sentence below is the
whole entry, and this script is only the envelope that delivers it.

Run it with:

    python3 main.py

or point it at another folder with ``--output <dir>``. The folder is
``$MAKEFUN_OUTPUT_DIR`` when that is set, and ``/output`` otherwise.
The file is written without a trailing newline, so it holds exactly the
sentence and nothing after it.
"""

import os
import sys

SENTENCE = (
    'Nobody actually believes the "we\'re a family" line at work; '
    "they just repeat it until payday."
)

CHAR_LIMIT = 200
WORD_LIMIT = 30


def faults(sentence):
    """List every way this sentence would fail the competition's gate."""
    found = []
    if len(sentence) < 1 or len(sentence) > CHAR_LIMIT:
        found.append(
            "length is %d characters, the gate allows 1 to %d"
            % (len(sentence), CHAR_LIMIT)
        )
    if sentence != sentence.strip():
        found.append("the sentence starts or ends with whitespace")
    if not sentence.strip():
        found.append("the sentence is blank")
    if "\n" in sentence or "\r" in sentence:
        found.append("the sentence spans more than one line")
    words = sentence.split()
    if len(words) > WORD_LIMIT:
        found.append("the sentence runs to %d words" % len(words))
    closers = sum(sentence.count(mark) for mark in ".!?")
    if closers != 1:
        found.append("the sentence must end with exactly one closing mark")
    elif sentence[-1] not in ".!?":
        found.append("the closing mark must sit at the very end")
    return found


def pick_output_folder(argv):
    """Decide where entry.txt goes: --output, the env var, or /output."""
    if len(argv) >= 3 and argv[1] == "--output":
        return argv[2]
    if len(argv) != 1:
        raise SystemExit("usage: python3 main.py [--output <dir>]")
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main(argv=None):
    folder = pick_output_folder(list(sys.argv if argv is None else argv))
    bad = faults(SENTENCE)
    if bad:
        raise SystemExit("entry fails the gate: " + "; ".join(bad))
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    print("wrote %s (%d chars, %d words)" % (target, len(SENTENCE), len(SENTENCE.split())))
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
