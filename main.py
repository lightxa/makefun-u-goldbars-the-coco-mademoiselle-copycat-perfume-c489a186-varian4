"""Reverse Pyramid Citrus Rose Spray: a DIY inspired-by perfume recipe."""

import os

ENTRY = """Reverse Pyramid Citrus Rose Spray (30 ml)
A bright inspired-by spray: Sicilian orange and bergamot over May rose, jasmine and lychee, on patchouli, vetiver, vanilla and white musk.
You need a 30 ml spray bottle, pipette, and 24 ml perfumer's alcohol (or 190-proof vodka).
Build base-first, so warmth anchors before sparkle: patchouli 15 drops, vanilla 11, vetiver 5, white musk fragrance oil 5. Swirl 1 minute. Add the heart: rose 24 drops, jasmine 16, lychee fragrance oil 9. Swirl. Finish with the top: sweet orange 21 drops, bergamot FCF 14.
Top up with the alcohol, cap, and shake 30 seconds. Rest 24 hours in a dark cupboard, shake, then wear; that is about 20% oils.
Patch-test first, keep away from flame and broken skin, and follow each oil supplier's skin limits.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
