#!/usr/bin/env python3
"""One-line alarm-clock excuse for make.fun's
'The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You'.

Writes the line to /output/entry.txt. Deterministic: the same bytes on every run.
No network, no input, no randomness.
"""

import os

LINE = "You hit snooze fourteen times yesterday, so this morning I hit snooze on myself \u2014 and honestly, best sleep I've had in years."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
