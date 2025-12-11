#!/usr/bin/env python3

import pynini
from flex_import import load_flextext, extract_morphemes

print("\n=== REAL MORPHEME FST DEMO ===\n")

# Load the real data
root = load_flextext("data/flex/dene_flex.flextext")
morphemes = extract_morphemes(root)

print(f"Total morphemes extracted: {len(morphemes)}")

# Just take the first 15 for a clear demo
sample = morphemes[:15]

print("\nSample morphemes (surface → gloss):")
for surf, gloss in sample:
    print(f"  {surf!r} → {gloss!r}")

# Build an FST from these real morphemes
fst = pynini.string_map(sample).optimize()

def apply_fst(s):
    """Apply FST to a single surface form."""
    try:
        lat = pynini.compose(s, fst).optimize()
        best = pynini.shortestpath(lat, unique=True)
        return best.string()
    except Exception:
        return None

print("\n=== APPLYING FST TO MORPHEMES ===")
for surf, gloss in sample:
    output = apply_fst(surf)
    print(f"{surf!r} → {output!r}")

print("\n=== DEMO COMPLETE ===\n")
