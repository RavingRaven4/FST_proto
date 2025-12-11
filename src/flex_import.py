#!/usr/bin/env python3
"""
flex_import.py
---------------
Extract tokens, morphemes, and glosses from a FLEx .flextext file.
Matches FLEx's <item type="txt"> and <item type="gls"> structure.
"""

import xml.etree.ElementTree as ET
from pathlib import Path
import sys


def load_flextext(path):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"FlexText file not found: {path}")
    return ET.parse(path).getroot()


def iter_items(root, item_type):
    """
    Generic iterator for FLEx <item type="..."> elements.
    """
    for node in root.iter():
        if node.tag.endswith("item") and node.get("type") == item_type:
            text = (node.text or "").strip()
            if text:
                yield text


def extract_wordforms(root):
    """
    Extract word-level text items from <item type="txt">,
    but exclude morphemes by ensuring we are under a <word> element.
    """
    words = []
    for word_node in root.iter():
        if word_node.tag.endswith("word"):
            # find item children with type="txt"
            for item in word_node.findall(".//item[@type='txt']"):
                text = (item.text or "").strip()
                if text:
                    words.append(text)
    return words


def extract_morphemes(root):
    """
    Extract morpheme text from <morph> blocks.
    """
    morphemes = []
    for morph_node in root.iter():
        if morph_node.tag.endswith("morph"):
            txt = morph_node.find(".//item[@type='txt']")
            gls = morph_node.find(".//item[@type='gls']")
            if txt is not None and gls is not None:
                morphemes.append((txt.text.strip(), gls.text.strip()))
    return morphemes


def summary(path):
    root = load_flextext(path)

    words = extract_wordforms(root)
    morphs = extract_morphemes(root)
    glosses = list(iter_items(root, "gls"))

    print("=== FLEXTEXT SUMMARY ===")
    print("File:", path)
    print("Words found:", len(words))
    print("Morphemes found:", len(morphs))
    print("Glosses found:", len(glosses))
    print("\nSample words:", words[:10])
    print("Sample morphemes:", morphs[:5])
    print("Sample glosses:", glosses[:10])
    print("========================")

    return words, morphs, glosses


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python flex_import.py <file.flextext>")
        sys.exit(1)

    summary(sys.argv[1])
