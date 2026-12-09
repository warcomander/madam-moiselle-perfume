#!/usr/bin/env python3
"""Madam Moiselle Perfume — make.fun entry program.

Writes the one-line DIY recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), validating the 1-280 char gate.
"""
import os
import sys

ENTRY = ("Madam Moiselle EDP, 10ml: 2ml oils in 8ml alcohol. "
         "Top: orange, mandarin, bergamot, orange blossom. "
         "Heart: Turkish rose, jasmine, ylang-ylang, mimosa. "
         "Base: patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
         "Macerate 4 wks dark, filter, patch-test; bergamot phototoxic.")

# All 14 notes from the brief must appear; guard against accidental loss.
NOTES = ("orange", "mandarin", "bergamot", "orange blossom",
         "Turkish rose", "jasmine", "ylang-ylang", "mimosa",
         "patchouli", "white musk", "vanilla", "vetiver", "tonka",
         "opoponax")


def main():
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        print(f"entry length {len(ENTRY)} outside 1-280 gate", file=sys.stderr)
        return 1
    missing = [n for n in NOTES if n.lower() not in ENTRY.lower()]
    if missing:
        print(f"entry missing notes: {missing}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
