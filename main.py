#!/usr/bin/env python3
"""The clock retired: an alarm clock pleads its own case."""
import os
from pathlib import Path

plea = ("I rang once, saw your face, and quietly retired: nobody "
        "should have to meet a 7 a.m. that determined, least of "
        "all me.")
assert plea.startswith("I rang"), "first person, the clock confesses"
assert "quietly retired" in plea, "retirement is the twist"
assert "7 a.m." in plea, "the dreaded hour must be named"
assert len(plea) <= 200, "one line, under the cap"
assert plea.count(".") >= 2, "the plea needs its pauses"
clock_out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
clock_out.mkdir(parents=True, exist_ok=True)
(clock_out / "entry.txt").write_text(plea + "\n", encoding="utf-8")
# Revised compact: rang once, saw the face, retired quietly.
print("alarm clock retired with honours; snooze is now eternal")
