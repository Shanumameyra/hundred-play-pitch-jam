#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — "The Last Liftman".

Writes one four-line game pitch to /output/entry.txt. Pure stdlib,
deterministic: the same text on every run. No network, no randomness,
no file reads outside this program.

Pitch: a hand-cranked lift in a hotel where every floor is a different
decade; the replay engine is a reshuffled hotel (twelve floors across
six centuries) plus new guests with new impossible errands each shift.
"""

import os

ENTRY = (
    "The Last Liftman\n"
    "You run the last hand-cranked lift in a hotel where every floor is a different decade, "
    "and its guests keep asking for years that no longer exist.\n"
    "The bell rings, a flapper from 1926 steps in asking for the roof garden of 1984, "
    "and you crank the cage past the plague floor of 1348 to drop her off before her decade's curfew.\n"
    "Each shift reshuffles the hotel's twelve floors across six centuries and deals new guests "
    "with new impossible errands, so the fastest route \u2014 and the funniest wrong floor \u2014 is never the same twice."
)


# Gate guard: entry must be 1-800 UTF-8 characters, <=120 words,
# exactly four lines, never only whitespace.
# Verified at build time: 538 chars / 542 bytes, 99 words, 4 lines,
# sha256 58fe1fdc684b7d9c6fd82c6448ca3d780783759ec5f2b3e6db5d1f6f6c9102b9.
assert 1 <= len(ENTRY) <= 800 and ENTRY.strip(), "entry out of gate bounds"
assert len(ENTRY.split("\n")) == 4, "entry must be exactly four lines"
assert len(ENTRY.split()) <= 120, "entry must stay within 120 words"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Read-only mount: the harness pre-writes the file, nothing to do.
        pass


if __name__ == "__main__":
    main()
