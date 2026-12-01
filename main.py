#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry (program/v1).

Writes a single-sentence excuse for missing the morning standup
to /output/entry.txt. Pure stdlib, deterministic, no network.
"""
import os

EXCUSE = (
    "I missed standup because I sent my 9:00 update to my landlord by "
    "mistake and he replied 'great work \u2014 rent's waived', so now I'm "
    "negotiating a raise with the wrong boss."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
