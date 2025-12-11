#!/usr/bin/env python3

import pynini
from flex_import import load_flextext, extract_morphemes

# Load FlexText
root = load_flextext("data/flex/dene_flex.flextext")

# Extract (surface, gloss) pairs
pairs = extract_morphemes(root)

# Build a string_map FST from them
morph_lexicon = pynini.string_map(pairs).optimize()

# Save it
morph_lexicon.write("build/morph_lexicon.fst")

print("Wrote build/morph_lexicon.fst")
print(f"Total morphemes: {len(pairs)}")
