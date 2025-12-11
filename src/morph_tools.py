#!/usr/bin/env python3

from collections import Counter
from flex_import import load_flextext, extract_morphemes


print("\n=== FLEXTEXT MORPHOLOGY ANALYSIS ===\n")

root = load_flextext("data/flex/dene_flex.flextext")
morphs = extract_morphemes(root)

print(f"Total morphemes: {len(morphs)}\n")

# --------------------------------------------------------
# A. MORPHEME → GLOSS LOOKUP
# --------------------------------------------------------

morph_dict = dict(morphs)

def lookup(m):
    return morph_dict.get(m, None)


# --------------------------------------------------------
# B. FREQUENCY ANALYSIS
# --------------------------------------------------------

surface_counts = Counter(s for (s, g) in morphs)
gloss_counts   = Counter(g for (s, g) in morphs)

print("Top 10 surface forms:")
for surf, n in surface_counts.most_common(10):
    print(f"  {surf!r}: {n}")

print("\nTop 10 glosses:")
for gloss, n in gloss_counts.most_common(10):
    print(f"  {gloss!r}: {n}")


# --------------------------------------------------------
# C. PREFIX / SUFFIX / STEM CLASSIFICATION
# --------------------------------------------------------

prefixes = [s for (s, g) in morphs if s.endswith("-")]
suffixes = [s for (s, g) in morphs if s.startswith("-")]
stems    = [s for (s, g) in morphs if not s.startswith("-") and not s.endswith("-")]

print("\nPrefix count:", len(prefixes))
print("Suffix count:", len(suffixes))
print("Stem count:", len(stems))

print("\nSample prefixes:", prefixes[:10])
print("Sample suffixes:", suffixes[:10])
print("Sample stems:", stems[:10])

print("\n=== ANALYSIS COMPLETE ===\n")
