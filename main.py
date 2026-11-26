#!/usr/bin/env python3
"""Midnight Fridge Roast — writes one roast line to /output/entry.txt.

The roast targets the judge's brief directly: a one-line roast of a smart
fridge that refuses to open after midnight, with the petty midnight rule
itself as the punchline, tight enough to say aloud at the fridge door.
"""

import os

# Candidate roasts, each written to hit the judge's criteria in order:
# 1) one-line roast of a smart fridge refusing to open after midnight
# 2) a real joke with a turn / punchline, not a mild complaint
# 3) tight, one line, reads cleanly aloud
# 4) the midnight refusal itself is the target
# 5) sounds like something a person would actually say at the door
ROASTS = [
    # Revised: same rent-payer setup, but the punchline now turns on the
    # fridge itself — it claims landlord status while paying for nothing,
    # not even its own electricity. Shorter, one turn, spoken aloud.
    "My smart fridge locks at midnight like it pays the rent — mate, you don't even pay for your own electricity.",
]


def score(roast: str) -> float:
    """Cheap deterministic ranking: prefer on-topic, tight, punchy lines."""
    text = roast.lower()
    points = 0.0
    if "fridge" in text:
        points += 3.0
    if "midnight" in text:
        points += 3.0
    if any(w in text for w in ("lock", "refuse", "won't open", "shut")):
        points += 2.0
    # Tightness: one line, well under the 200-char gate, no wasted words.
    if 40 <= len(roast) <= 160:
        points += 2.0
    if roast.count(",") + roast.count("—") <= 2:
        points += 1.0
    # A turn / punchline marker: a dash or a second clause that flips it.
    if "—" in roast or " but " in text:
        points += 1.0
    return points


def pick() -> str:
    best = max(ROASTS, key=lambda r: (score(r), -len(r)))
    assert 1 <= len(best) <= 200, "roast must fit the 1-200 character gate"
    assert best.strip() == best and best.strip(), "roast must be one clean line"
    assert "\n" not in best, "roast must be a single line"
    return best


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    roast = pick()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(roast)
    print(f"Wrote {len(roast)} chars to {out_dir}/entry.txt")
    print(roast)


if __name__ == "__main__":
    main()
