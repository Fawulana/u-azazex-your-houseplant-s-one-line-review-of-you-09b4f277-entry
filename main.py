#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. Deterministic, offline, stdlib-only: the same
bytes on every run.
"""

import os

LINE = (
    # Plant's own voice throughout: it asks, it photosynthesizes, it
    # withholds praise. The north-facing window is the concrete neglect
    # detail; the pep talk is the comic beat; the final sentence is the
    # punch, reframing survival as a rebuke rather than gratitude.
    "I asked for light. You gave me a north-facing window and a pep talk. "
    "I photosynthesized anyway. This is not praise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
