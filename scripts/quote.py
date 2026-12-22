#!/usr/bin/env python3
"""Print tokens of the witness as a Lean list, copied and never retyped.

Usage: python3 scripts/quote.py SURAH:AYAH [START [COUNT]]
       python3 scripts/quote.py --invocation SURAH

START counts tokens from zero. The witness stores some marks in an order that
Unicode normalization would change, so a quotation typed or pasted through
another program may differ from it. Take quotations from this command.
"""
import json
import sys

import import_tanzil


def main():
    args = sys.argv[1:]
    surahs = import_tanzil.read()
    if args[:1] == ["--invocation"]:
        tokens = (surahs[int(args[1]) - 1]["invocation"] or "").split(" ")
    else:
        s, a = map(int, args[0].split(":"))
        tokens = surahs[s - 1]["ayahs"][a - 1].split(" ")
        start = int(args[1]) if len(args) > 1 else 0
        count = int(args[2]) if len(args) > 2 else len(tokens) - start
        tokens = tokens[start:start + count]
    print("[" + ", ".join(json.dumps(t, ensure_ascii=False) for t in tokens) + "]")


if __name__ == "__main__":
    main()
