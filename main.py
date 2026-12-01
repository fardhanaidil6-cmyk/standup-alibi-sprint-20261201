#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

A tiny deterministic generator: it assembles one fixed excuse for
missing the morning standup and stores it in /output/entry.txt.
Only the Python standard library is used and there is no randomness,
no clock and no network access, so every run produces exactly the
same bytes.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The excuse is kept as sentence fragments and joined with single
# spaces, which keeps the wording easy to read and tweak.
FRAGMENTS = [
    "I missed standup because I sent my 9:00 update to my landlord by",
    "mistake and he replied 'great work \u2014 rent's waived', so now I'm",
    "negotiating a raise with the wrong boss.",
]


def build_excuse() -> str:
    """Join the fragments into the single-line excuse."""
    return " ".join(FRAGMENTS)


def write_entry() -> Path:
    """Write the excuse to the output file and return its path."""
    payload = build_excuse().encode("utf-8")
    # The entry is defined by its exact bytes; refuse to write
    # anything else if the fragments are ever edited by accident.
    if len(payload) != 171:
        raise ValueError(f"excuse drifted: {len(payload)} bytes, expected 171")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)
    return OUTPUT_PATH


if __name__ == "__main__":
    write_entry()
