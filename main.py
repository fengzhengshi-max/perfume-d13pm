"""DIY perfume recipe entry (<=800 chars gate).

Draft structure:
1. Name + inspired-by framing + yield/equipment (10 ml spray, pipette).
2. Drops grouped base -> heart -> top, mirroring the public notes:
   patchouli/vetiver/vanilla/white musk; May rose/jasmine/lychee;
   Sicilian orange/bergamot. ~28 drops in 8.5 ml alcohol (~14%).
3. Twist: add citrus last, next morning, so the top stays bright
   instead of fading during the rest; ready in ~2 days, no long cure.
4. Safety: patch test, FCF bergamot (photosensitivity), eyes/flame,
   supplier/IFRA limits.
"""

ENTRY = """Sicilian Lychee Rose (Coco Mademoiselle-inspired, 10 ml spray)
You need: 10 ml spray bottle, pipette, 8.5 ml perfumer's alcohol (or 190-proof vodka), oils below.
1) Base first, into the bottle: patchouli 3 drops, vetiver 1, vanilla 3, white musk 3.
2) Heart: May rose 4, jasmine 3, lychee fragrance oil 2. Add alcohol, cap, shake 30 sec, rest overnight in a dark cupboard.
3) My twist - citrus last, next morning, so it stays sparkling: sweet (Sicilian) orange 5, bergamot FCF 4. Shake, rest 24h; wearable then, rounder after a week. Too sharp? +1 vanilla; too sweet? +1 patchouli.
Safety: patch-test inner elbow, wait 24h; FCF bergamot only (ordinary bergamot + sun can mark skin); obey each oil's supplier/IFRA limit; keep from eyes and flame. Mist pulse points, don't rub wrists."""

import os


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
