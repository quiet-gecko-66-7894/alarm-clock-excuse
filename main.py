#!/usr/bin/env python3
"""One-line alarm-clock excuse for make.fun's
'The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You'.

Writes the line to /output/entry.txt. Deterministic: the same bytes on every run.
No network, no input, no randomness.
"""

import os

LINE = "You hit snooze fourteen times yesterday, so this morning I hit snooze on myself \u2014 and honestly, best sleep I've had in years."

OUTPUT_PATH = "/output/entry.txt"

# Create the output directory if it is missing, so the entry works on a
# fresh machine instead of failing on the first write.
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(OUTPUT_PATH, 0o644)
