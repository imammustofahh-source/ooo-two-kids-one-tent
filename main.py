"""Out-of-office one-liner: write the entry line to entry.txt."""
import os
from pathlib import Path

# Warm, usable auto-reply; specific numbers, coffee turn at the end.
ENTRY = "Away until Monday with 2 kids, 1 tent, and zero signal; if it's urgent, it'll still be urgent Tuesday, coffee's on me."
# Draft notes: the tent explains the silence, Tuesday admits the
# inbox survives, and the coffee turns an excuse into a promise.
# Every clause earns its place inside the 120-character ceiling,
# so nothing here needs a second sentence to land the joke.
assert len(ENTRY) <= 120, "out-of-office line over its cap"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
