#!/usr/bin/env python3
"""Build the name registers from the reviewed candidates.

Usage: python3 scripts/build_names.py [--check]

Run scripts/nominate.py first. Writes
  index/names.json        one entity per row of scripts/name_forms.py
  index/mentions.json     one mention per accepted candidate, plus the
                          unnamed participants of index/manual-mentions.json
  index/mention-ids.json  the permanent id of every mention ever issued
  VerifiedQuran/Catalog.lean  one constant per entity
Arabic shown for an entity is copied from the witness: the commonest form
that carries no prefix. Ids are never reused. A mention that is withdrawn
keeps its id in mention-ids.json and leaves mentions.json.
"""
from collections import Counter
import json
from pathlib import Path
import re
import sys

import import_tanzil
import name_forms
import search_key

ROOT = Path(__file__).resolve().parents[1]
FIXED_ENTITY_IDS = {"yusuf": "QE000001", "yaqub": "QE000002", "sulayman": "QE000003"}
FIXED_MENTION_IDS = {"12:4:2:1:yusuf": "QM000001", "12:4:3:1:unnamed": "QM000002",
                     "12:6:12:1:yaqub": "QM000003", "27:30:2:1:sulayman": "QM000004"}


def ident(slug):
    return slug.replace("-", "_")


def build():
    surahs = import_tanzil.read()
    cands = json.loads((ROOT / "index/name-candidates.json").read_text(encoding="utf-8"))
    review = json.loads((ROOT / "index/name-review.json").read_text(encoding="utf-8"))
    manual = json.loads((ROOT / "index/manual-mentions.json").read_text(encoding="utf-8"))["mentions"]
    accepted = [c for c in cands["candidates"] if c["status"] == "accepted"]
    refs = {c["ref"] for c in cands["candidates"]}
    lost = sorted(set(review["notes"]) - {c["ref"] for c in accepted})
    if lost:
        raise SystemExit("Notes on candidates that are not accepted: " + ", ".join(lost))

    ids_path = ROOT / "index/mention-ids.json"
    ids = json.loads(ids_path.read_text()) if ids_path.exists() else dict(FIXED_MENTION_IDS)
    rows = accepted + manual
    rows.sort(key=lambda c: (c["surah"], c["ayah"], c["token_start"], c.get("entity") or ""))
    nxt = max(int(v[2:]) for v in ids.values()) + 1
    for c in rows:
        if c["ref"] not in ids:
            ids[c["ref"]] = f"QM{nxt:06d}"
            nxt += 1

    mentions = []
    for c in rows:
        verse = surahs[c["surah"] - 1]["ayahs"][c["ayah"] - 1]
        tokens = verse.split(" ")
        i, n = c["token_start"], c["token_count"]
        start = len(" ".join(tokens[:i])) + (1 if i else 0)
        surface = " ".join(tokens[i:i + n])
        m = {"id": ids[c["ref"]], "witness": "tanzil-uthmani-1.1", "surah": c["surah"], "ayah": c["ayah"],
             "token_start": i, "token_count": n, "scalars": [start, start + len(surface)], "surface": surface,
             "before": tokens[max(0, i - 2):i], "after": tokens[i + n:i + n + 2]}
        if c.get("kind") == "unnamed":
            m |= {"kind": "unnamed", "entity": None, "proposed": c["proposed"]}
            if c.get("note"):
                m["note"] = c["note"]
        else:
            m |= {"kind": c["type"], "entity": c["entity"], "basis": c["basis"]}
            if c["ref"] in review["notes"]:
                m["note"] = review["notes"][c["ref"]]
        mentions.append(m)

    entities = []
    eids_path = ROOT / "index/entity-ids.json"
    eids = json.loads(eids_path.read_text()) if eids_path.exists() else dict(FIXED_ENTITY_IDS)
    nxt = max(int(v[2:]) for v in eids.values()) + 1
    for slug, kind, name, translated, russian, forms, evidence in name_forms.ROWS:
        mine = [c for c in accepted if c["entity"] == slug]
        if not mine:
            raise SystemExit(f"{slug} has no accepted mention")
        bare = [re.compile("|".join("(?:" + " ".join(keys) + ")" for t, cert, *keys in forms if t in ("named", "raw"))
                           or "(?:" + " ".join(forms[0][2:]) + ")")]
        plain = Counter(c["surface"] for c in mine if bare[0].fullmatch(c["key"]))
        shown = (plain or Counter(c["surface"] for c in mine)).most_common(1)[0][0]
        if slug not in eids:
            eids[slug] = f"QE{nxt:06d}"
            nxt += 1
        eid = eids[slug]
        entities.append({"id": eid, "slug": slug, "kind": kind, "arabic": shown, "english": name,
                         "translated": translated, "russian": russian, "redirects": [],
                         "mentions": len(mine), "verses": len({(c["surah"], c["ayah"]) for c in mine}),
                         "forms": len({c["surface"] for c in mine})})
    names = {
        "policy": {
            "kinds": sorted({r[1] for r in name_forms.ROWS}),
            "counting": "A mention is one token span in one verse of one witness. The divine name is kept under the kind divine and left out of every other total. Epithets of God, pronouns and unnamed participants are not counted as names. An unnamed participant gets a mention with no entity until a cited reading proposes one. A name match nominates an identity for review and establishes none.",
            "ids": "The id never changes. A slug may gain a redirect.",
            "arabic": "Copied from the witness, with its case ending as printed: the commonest form of the name that carries no prefix, or the commonest form of all when the name always carries one.",
            "names": "English and Russian names and the transliteration are editorial.",
            "not_covered": "Not indexed yet: the epithets of God, the other names of the Quran such as the Criterion, the rivers and springs of the hereafter, pronouns, and most participants a verse leaves unnamed.",
        },
        "entities": entities,
    }
    docs = {
        "index/names.json": json.dumps(names, ensure_ascii=False, indent=1) + "\n",
        "index/mentions.json": json.dumps({
            "conventions": {
                "tokens": "token_start counts the verse's space-separated tokens from zero; token_count tokens are covered.",
                "scalars": "Zero-based half-open interval of Unicode scalar values into the unchanged verse string. JavaScript strings count UTF-16 units; every character of this witness is in the Basic Multilingual Plane, and the check confirms it, so the two counts agree here.",
                "kinds": "named: the surface form is a proper name, possibly with a prefix. title: a title or by-name standing for the entity. unnamed: a participant the verse refers to without a name. A proposed referent on an unnamed mention is a cited reading, never a fact of the verse.",
                "basis": "Why the candidate was accepted: a distinctive form, the English witness naming the entity in the same verse, or a reviewer's decision.",
            },
            "mentions": mentions}, ensure_ascii=False, indent=0) + "\n",
        "index/entity-ids.json": json.dumps(eids, indent=0) + "\n",
        "index/mention-ids.json": json.dumps(dict(sorted(ids.items(), key=lambda kv: kv[1])), indent=0) + "\n",
        "VerifiedQuran/Catalog.lean": "import VerifiedQuran.Entity\n\n/-! One constant per entry of index/names.json, under the same slug.\n"
        "Written by scripts/build_names.py. -/\nnamespace Quran.Catalog\n\n"
        + "".join(f'def {ident(e["slug"])} : Entity := ⟨"{e["slug"]}"⟩\n' for e in entities)
        + "\nend Quran.Catalog\n",
    }
    return docs, entities, mentions


def main():
    docs, entities, mentions = build()
    check = "--check" in sys.argv
    for rel, text in docs.items():
        path = ROOT / rel
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"{rel} is stale: run scripts/nominate.py and scripts/build_names.py")
        else:
            path.write_text(text, encoding="utf-8")
    by_kind = Counter()
    for e in entities:
        by_kind[e["kind"]] += e["mentions"]
    print(json.dumps({"entities": len(entities), "mentions": len(mentions), "by_kind": dict(sorted(by_kind.items())),
                      "verses_with_a_name": len({(m["surah"], m["ayah"]) for m in mentions if m.get("entity") != "allah"}),
                      "written": not check}, ensure_ascii=False))


if __name__ == "__main__":
    main()
