"""Bitcoin closing-price call for 7 December (make.fun entry)."""

import os

PREDICTION = "$47,200. Bitcoin gives back a little of its bounce and settles right on the Dec 6 close of $47,201, after recovering from the $42,000 Dec 5 low."

if len(PREDICTION) < 1 or len(PREDICTION) > 240 or not PREDICTION.strip():
    raise SystemExit("prediction must be 1-240 non-blank characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as target:
    target.write(PREDICTION)

# Read back what was written so a truncated or mangled write fails loudly.
with open("/output/entry.txt", encoding="utf-8") as target:
    assert target.read() == PREDICTION
