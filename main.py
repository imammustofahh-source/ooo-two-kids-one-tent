"""Out-of-office one-liner: write the entry line to entry.txt."""
import os
from pathlib import Path

# Warm, usable auto-reply; specific numbers, turn in the last clause.
ENTRY = "Away until Monday with 2 kids, 1 tent, and zero signal; if it's urgent, it'll still be urgent Tuesday, coffee's on me."
assert len(ENTRY) <= 120

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
