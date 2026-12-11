#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun bounty entry (program/v1).

Writes one line — the funniest excuse for being late to /output/entry.txt.
Deterministic: the same text on every run, no network, no input.
"""

import os
import stat

ENTRY = (
    "My smart lock updated overnight and now only opens for the cat, and the cat won't vouch for me."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {{len(ENTRY)}} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
