#!/usr/bin/env python3
"""The alarm clock's own excuse, at most 200 characters.

It rang once, saw the face, and retired. Standard library
only, deterministic, no network.
Revised after gate check: clock speaks for itself.
"""

import os
from pathlib import Path

LINE = (
    "I rang once, saw your face, and quietly retired: nobody "
    "should have to meet a 7 a.m. that determined, least of "
    "all me."
)
MAX_CHARS = 200
ANCHORS = ("rang once", "retired", "7 a.m.")


def validate(line):
    """Gate: single trimmed line, cap held, clock voice kept."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "your face" not in lowered:
        raise ValueError("the clock lost its witness")
    # The clock must confess in first person: rang, saw,
    # retired. Third person would make it a report, not a plea.
    assert line.startswith("I rang"), "first person, clock voice"
    assert "quietly" in lowered and "determined" in lowered
    assert len(line.split()) >= 18, "the plea needs its build"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"clock retired, {len(line)} chars, snooze eternal")


if __name__ == "__main__":
    main()
