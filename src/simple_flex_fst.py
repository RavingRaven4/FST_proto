#!/usr/bin/env python3

import pynini
from flex_import import load_flextext, extract_morphemes

print("=== SIMPLE FLEXTEXT FST DEMO ===")

# Load FlexText file
root = load_flextext("data/flex/dene_flex.flextext")

# Extract (surface, gloss) morpheme pairs
morphs = extract_morphemes(root)

if not morphs:
    raise RuntimeError("No morphemes found in FlexText!")

# Keep only first 20 to keep things simple
sample = morphs[:20]

print(f"Loaded {len(morphs)} total morphs, using {len(sample)} for demo.")

# Build FST: surface → gloss
fst = pynini.string_map(sample).optimize()

# Extract just the surface forms for testing
surface_forms = [m[0] for m in sample]

def apply(fst, s):
    """Apply FST to a single surface form and return best gloss."""
    try:
        lat = pynini.compose(s, fst).optimize()
        best = pynini.shortestpath(lat, nshortest=1, unique=True)
        return best.string()
    except Exception:
        return None

print("\n=== TESTING FIRST 10 MORPHEMES FROM YOUR DATA ===")
for s in surface_forms[:10]:
    print(f"{s!r} → {apply(fst, s)!r}")

print("\n=== DONE ===")
