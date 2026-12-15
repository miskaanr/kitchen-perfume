#!/usr/bin/env python3
"""Kitchen-perfumery entry: original inspired-by blend from public notes.

Stdlib only, deterministic. Writes the recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), gated to
1-800 characters, ending with the patch-test note.
"""
import os
import sys

RECIPE = """INSPIRED-BY LA VIE EST BELLE — original, not house formula. 30g, 15%.
Tools: 0.01g scale, beaker, 30ml amber spray, 9 pipettes. Tare+weigh (10% in DPG unless neat):
TOP blackcurrant bud 0.30g, pear accord 0.45g; HEART iris butter 0.75g, jasmine abs. 0.45g, orange blossom abs. 0.45g; BASE praline accord 0.75g, vanilla abs. 0.60g, patchouli neat 0.30g, tonka abs. 0.45g. Sum 4.50g.
Mix base→heart→top, swirl 60s, cap, rest 48h dark. Add 25.50g 96% perfumer's alcohol (=30.00g), shake 10s.
Macerate 14d dark 15–22°C, shake 10s daily. Blotter days 7+14; ready if pear/blackcurrant → iris florals → praline-vanilla ≥4h. Cloudy: chill 24h, filter once. Muddy: next patchouli 0.15g, vanilla +0.15g. Wear ≤2 sprays.
Patch-test: 1 spray elbow, wait 24h; wear only if no redness/itching, else don't use."""


def validate(text: str) -> bool:
    """Gate: UTF-8 text of 1-800 chars, not only whitespace."""
    return 1 <= len(text) <= 800 and bool(text.strip())


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE + "\n"
    if not validate(text):
        print(f"entry.txt would be {len(text)} chars, gate is 1-800", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
