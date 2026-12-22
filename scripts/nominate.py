#!/usr/bin/env python3
"""Nominate every occurrence of a named entity in the witness, for review.

Usage: python3 scripts/nominate.py [--site ../quran] [--report]

Reads the unchanged witness, the inventory in scripts/name_forms.py and the
decisions in index/name-review.json. Writes index/name-candidates.json: one
row per token span whose search key fits a form, with the evidence found.
A candidate is
  accepted    the form is distinctive, or the English witness names the
              entity in the same verse, or a reviewer accepted it,
  rejected    a reviewer decided it is another word,
  unresolved  the skeleton fits and nothing else decides.
Nothing here asserts an identity. scripts/build_names.py turns accepted
candidates into mentions.
"""
import json
from pathlib import Path
import re
import sys

import import_tanzil
import name_forms
import search_key

ROOT = Path(__file__).resolve().parents[1]
PREFIX = r"(?:[wf])?(?:yA|[blk])?"


def english(site):
    """Verse texts and footnotes of the English witness as the reader site
    built them, or {} when that checkout is absent."""
    out = {}
    for path in sorted((site / "public/data/surah").glob("*.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        for a in doc["ayahs"]:
            notes = a.get("en_notes") or a.get("notes", {}).get("en") or ""
            out[(doc["surah"], a["n"])] = a["en"] + " " + (notes if isinstance(notes, str) else json.dumps(notes, ensure_ascii=False))
    return out


def main():
    site = Path(sys.argv[sys.argv.index("--site") + 1]) if "--site" in sys.argv else ROOT.parent / "quran"
    en = english(site)
    review_path = ROOT / "index/name-review.json"
    review = json.loads(review_path.read_text(encoding="utf-8"))["decisions"] if review_path.exists() else {}
    surahs = import_tanzil.read()
    out, seen = [], {}
    for slug, kind, name, translated, russian, forms, evidence in name_forms.ROWS:
        for form_type, certain, *keys in forms:
            raw = form_type == "raw"
            patterns = [re.compile(("" if raw or i else PREFIX) + "(?:" + k + ")") for i, k in enumerate(keys)]
            for s in surahs:
                for a, verse in enumerate(s["ayahs"], start=1):
                    tokens = verse.split(" ")
                    ks = [search_key.key(t) for t in tokens]
                    for i in range(len(tokens) - len(keys) + 1):
                        if all(p.fullmatch(ks[i + j]) for j, p in enumerate(patterns)):
                            ref = f"{s['surah']}:{a}:{i}:{len(keys)}:{slug}"
                            text = en.get((s["surah"], a), "")
                            named = bool(text and re.search(evidence, text))
                            decision = review.get(ref)
                            if decision:
                                status, basis = decision["status"], "review: " + decision["reason"]
                            elif certain:
                                status, basis = "accepted", "distinctive form"
                            elif named:
                                status, basis = "accepted", "the English witness names the entity in this verse"
                            elif text:
                                status, basis = "rejected", "the skeleton fits, and the English witness reads another word here"
                            else:
                                status, basis = "unresolved", "skeleton only"
                            out.append({"ref": ref, "surah": s["surah"], "ayah": a, "token_start": i, "token_count": len(keys),
                                        "surface": " ".join(tokens[i:i + len(keys)]), "key": " ".join(ks[i:i + len(keys)]),
                                        "entity": slug, "type": "named" if raw else form_type, "certain": certain,
                                        "english_names_it": named, "status": status, "basis": basis})
    # A name inside a longer accepted name is part of it: Israil in Bani Israil.
    spans = [(c["surah"], c["ayah"], c["token_start"], c["token_start"] + c["token_count"]) for c in out
             if c["token_count"] > 1 and c["status"] == "accepted"]
    inner = lambda c: any(c["surah"] == s and c["ayah"] == a and lo <= c["token_start"] and
                          c["token_start"] + c["token_count"] <= hi and c["token_count"] < hi - lo for s, a, lo, hi in spans)
    kept_refs = {c["ref"] for c in out}
    out = [c for c in out if not (inner(c) and c["ref"] not in review)]
    stale = sorted(set(review) - kept_refs)
    if stale:
        raise SystemExit("Review decisions with no candidate: " + ", ".join(stale[:10]))
    out.sort(key=lambda c: (c["surah"], c["ayah"], c["token_start"], c["entity"]))
    doc = {"key": search_key.VERSION, "witness": "tanzil-uthmani-1.1",
           "evidence": "quranenc-english-rwwad-1.0.22" if en else None, "candidates": out}
    (ROOT / "index/name-candidates.json").write_text(json.dumps(doc, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    counts = {}
    for c in out:
        e = counts.setdefault(c["entity"], {"accepted": 0, "rejected": 0, "unresolved": 0})
        e[c["status"]] += 1
    if "--report" in sys.argv:
        for slug, *_ in name_forms.ROWS:
            c = counts.get(slug, {})
            print(f"{slug:14} {c.get('accepted', 0):5} {c.get('unresolved', 0):4} {c.get('rejected', 0):4}  " +
                  " ".join(sorted({x['key'] for x in out if x['entity'] == slug}))[:150])
    print(json.dumps({"candidates": len(out), "accepted": sum(c["status"] == "accepted" for c in out),
                      "unresolved": sum(c["status"] == "unresolved" for c in out),
                      "rejected": sum(c["status"] == "rejected" for c in out),
                      "entities_with_none": [r[0] for r in name_forms.ROWS if r[0] not in counts]}))


if __name__ == "__main__":
    main()
