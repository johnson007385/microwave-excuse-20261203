#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry (program/v1).

Writes the funniest one-line excuse a microwave gives when it stops
heating food but keeps spinning, to /output/entry.txt. Deterministic
and keyless: Python standard library only, no network, no randomness,
no clock, no environment input.

The gate, from the kit's RULES.txt: /output/entry.txt must be UTF-8
text of 1 to 280 characters, not only white space. The brief also
wants a single line in the appliance's own voice, with no second
sentence doing the work, so the program checks for exactly one
sentence before writing.

Why this excuse: it speaks as the microwave ("I"), names the one
specific part that does the heating (the magnetron), and lands a
surprising twist — the heating stopped because the magnetron
unionized, and now the machine only spins "for exposure". Straight
face, kitchen friendly, and quotable.
"""

import os
import sys

EXCUSE = (
    "I didn't stop heating your food; I unionized the magnetron "
    "and now we only spin for exposure."
)

MAX_CHARS = 280


def check(text):
    """Enforce the competition gate and the one-sentence brief."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 for c in text):
        raise ValueError("entry contains control characters")
    # The brief wants one line with no second sentence doing the
    # work: exactly one sentence terminator, at the very end.
    terminators = [c for c in text if c in ".!?"]
    if len(terminators) != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main():
    check(EXCUSE)
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != EXCUSE:
            raise ValueError("written entry differs from the checked excuse")
    return 0


if __name__ == "__main__":
    sys.exit(main())
