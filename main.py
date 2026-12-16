#!/usr/bin/env python3
"""snooze-excuse — one-line entry."""
import os
from pathlib import Path
# The joke turns a fixed nine-minute delay into a court-mandated separation.
# Giving the snooze button legal agency makes the sleeper a bystander, not a slacker.
# "Legally I have to" is funnier than wanting more sleep because it pretends obedience.
LINE = "The snooze button filed a restraining order against my alarm, and legally I have to give them nine minutes apart."
# Gate: exactly one non-empty line, within the limit, no stray padding.
assert 0 < len(LINE) <= 120 and "\n" not in LINE
assert LINE == LINE.strip() and LINE.endswith(".")
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
