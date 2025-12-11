#!/usr/bin/env python3

import csv
import unicodedata
from collections import Counter
from flex_import import load_flextext, extract_morphemes


print("\n=== EXPORTING MASTER MORPHOLOGY CSV (UNICODE SAFE) ===\n")

root = load_flextext("data/flex/dene_flex.flextext")
morphs = extract_morphemes(root)

if not morphs:
    raise RuntimeError("No morphemes found in FlexText!")

print(f"Total morphemes extracted: {len(morphs)}")

# --------------------------------------------------------
# Unicode normalization + cleaning
# --------------------------------------------------------

def clean(s):
    """Normalize Unicode and remove invisible/control characters."""
    if s is None:
        return ""
    # Normalize (prevents decomposed accents, broken IPA marks, etc.)
    s = unicodedata.normalize("NFC", s)
    # Remove control chars except tab + newline
    s = "".join(ch for ch in s if ch >= " " or ch == "\t")
    return s.strip()


# Clean all morphemes + glosses
morphs = [(clean(surf), clean(gloss)) for surf, gloss in morphs]

# --------------------------------------------------------
# Count frequencies
# --------------------------------------------------------

surface_counts = Counter(s for (s, g) in morphs)
gloss_counts   = Counter(g for (s, g) in morphs)

# --------------------------------------------------------
# Classify prefix / suffix / stem
# --------------------------------------------------------

def classify(surface):
    if surface.endswith("-"):
        return "prefix"
    if surface.startswith("-"):
        return "suffix"
    return "stem"

# --------------------------------------------------------
# Write a single, Unicode-safe CSV
# --------------------------------------------------------

OUTFILE = "master_morphology.csv"

with open(OUTFILE, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow([
        "surface_form",
        "gloss",
        "frequency_surface",
        "frequency_gloss",
        "type"
    ])

    for surface, gloss in morphs:
        writer.writerow([
            surface,
            gloss,
            surface_counts[surface],
            gloss_counts[gloss],
            classify(surface)
        ])

print(f"Successfully wrote {OUTFILE} with UTF-8-SIG encoding.")
print("\n=== EXPORT COMPLETE ===\n")
