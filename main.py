#!/usr/bin/env python3
"""Print a beginner inspired-by Black Opium DIY perfume recipe."""

import os
from pathlib import Path

RECIPE = """Inspired-by Black Opium - DIY 30g, 15% perfume oil
Batch: 25.5g perfumer's alcohol (96% ethanol) + 4.5g oils below.
Top (sparkle): 0.30g pink pepper oil, 0.45g pear fragrance oil, 0.75g coffee absolute (or strong coffee tincture).
Heart (white flowers): 0.75g jasmine absolute/oil, 0.60g orange blossom oil.
Base (warm drydown): 0.90g vanilla absolute (or 0.30g vanillin dissolved, top up with alcohol), 0.45g patchouli oil, 0.30g cedarwood oil.
Steps: 1) Weigh oils into clean glass, base to heart to top. 2) Add alcohol slowly, swirl, seal tight. 3) Macerate 3 weeks dark and cool, shake daily week 1, then every few days. 4) Cure/rest 1 more week, chill 24h, paper-filter into spray bottle. Smell weekly; adjust the next batch, not this one.
Safety: Patch-test diluted spray on inner elbow, wait 24h; stop if redness or itch. Keep at 15% max, avoid eyes, broken skin and sun on sprayed skin. Flammable: no flame, keep from kids/pets. Inspired-by only, not the original; personal use."""


def main():
    assert len(RECIPE) <= 1000, len(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "output.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
