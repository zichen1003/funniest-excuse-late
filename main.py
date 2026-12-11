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


def _write_atomic(path: str, text: str) -> None:
    """Write text to path atomically: temp file, fsync, chmod, rename.

    A reader never sees a half-written entry.txt, and a crash mid-write
    leaves the previous complete file in place. The grader collects the
    output as another user, so the file stays world-readable.
    (Never chmod /output itself: the grader mounts it owned by root and a
    chmod of it fails with EPERM, which exits the run with code 1.)
    """
    tmp_path = path + ".tmp"
    try:
        with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {{len(ENTRY)}} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    _write_atomic(OUTPUT_PATH, ENTRY + "\n")


if __name__ == "__main__":
    main()
