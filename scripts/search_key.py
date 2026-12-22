#!/usr/bin/env python3
"""A Latin search key for a token of the witness. Version key-v1.

The key is for finding candidates only. It is never shown as the text and
never used to rebuild a quotation. Every letter maps to one or two ASCII
characters, and marks that do not change the consonant skeleton are dropped.
Because several Arabic letters and all short vowels fall together or away,
one key can stand for different words: a match nominates, and review decides.

  alif, alif wasla, dagger alif, alif with madda or hamza   A
  hamza alone or on waw or ya                                '
  ta marbuta                                                 p
  alif maqsura and ya                                        y
  small high letters and tatweel, vowels, shadda, sukun,
  pause marks                                                dropped
"""
import sys

VERSION = "key-v1"
LETTERS = {
    0x0621: "'", 0x0622: "A", 0x0623: "A", 0x0624: "'", 0x0625: "A", 0x0626: "'", 0x0627: "A", 0x0628: "b",
    0x0629: "p", 0x062A: "t", 0x062B: "v", 0x062C: "j", 0x062D: "H", 0x062E: "x", 0x062F: "d", 0x0630: "*",
    0x0631: "r", 0x0632: "z", 0x0633: "s", 0x0634: "$", 0x0635: "S", 0x0636: "D", 0x0637: "T", 0x0638: "Z",
    0x0639: "E", 0x063A: "g", 0x0641: "f", 0x0642: "q", 0x0643: "k", 0x0644: "l", 0x0645: "m", 0x0646: "n",
    0x0647: "h", 0x0648: "w", 0x0649: "y", 0x064A: "y", 0x0670: "A", 0x0671: "A",
}


def key(token):
    return "".join(LETTERS.get(ord(c), "") for c in token)


def unmapped(token):
    """Characters of a token that the key drops, for auditing the table."""
    return [c for c in token if ord(c) not in LETTERS]


if __name__ == "__main__":
    import import_tanzil
    from collections import Counter
    counts, dropped = Counter(), Counter()
    for s in import_tanzil.read():
        for verse in s["ayahs"]:
            for t in verse.split(" "):
                counts[key(t)] += 1
                dropped.update(f"U+{ord(c):04X}" for c in unmapped(t))
    if len(sys.argv) > 1:
        import re
        for k, n in sorted(counts.items()):
            if re.search(sys.argv[1], k):
                print(n, k)
    else:
        print(len(counts), "keys;", "dropped:", dict(sorted(dropped.items())))
