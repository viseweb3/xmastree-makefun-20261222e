"""One Line: The Christmas Tree's Complaint on Christmas Morning — one line, written exactly, no trailing newline."""
import os

# The complaint itself: one night of holding everything, then the curb.
ENTRY = "I held your crooked star, 214 ornaments and the cat's entire weight all night, and somehow I'm still the one taken to the curb in January."
assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
