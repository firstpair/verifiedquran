#!/usr/bin/env python3
"""Check every stored mention against the unchanged witness.

Usage: python3 scripts/check_mentions.py

For each mention the token slice, the scalar interval, the surface form and
the surrounding tokens must all agree with the verse. Entity slugs must exist.
A named mention needs an entity. An unnamed mention must have none, and may
carry proposals that each cite a basis and sources.
"""
import json
from pathlib import Path
import sys

import import_tanzil

ROOT = Path(__file__).resolve().parents[1]


def main():
    surahs = import_tanzil.read()
    slugs = {e["slug"] for e in json.loads((ROOT / "index/names.json").read_text(encoding="utf-8"))["entities"]}
    doc = json.loads((ROOT / "index/mentions.json").read_text(encoding="utf-8"))
    seen, problems = set(), []
    for m in doc["mentions"]:
        def bad(why):
            problems.append(f"{m.get('id')}: {why}")
        if m["id"] in seen:
            bad("repeated id")
        seen.add(m["id"])
        verse = surahs[m["surah"] - 1]["ayahs"][m["ayah"] - 1]
        if any(ord(c) > 0xFFFF for c in verse):
            bad("verse leaves the Basic Multilingual Plane, so UTF-16 offsets differ")
        tokens = verse.split(" ")
        i, n = m["token_start"], m["token_count"]
        if " ".join(tokens[i:i + n]) != m["surface"]:
            bad("token slice differs from the surface form")
        a, b = m["scalars"]
        if verse[a:b] != m["surface"] or (a and verse[a - 1] != " ") or (b < len(verse) and verse[b] != " "):
            bad("scalar interval differs from the surface form or cuts a token")
        if tokens[max(0, i - 2):i] != m["before"] or tokens[i + n:i + n + 2] != m["after"]:
            bad("context differs")
        if m["kind"] not in ("named", "title", "unnamed"):
            bad("unknown kind")
        if m["kind"] in ("named", "title") and (m.get("entity") not in slugs or not m.get("basis")):
            bad("named mention without a known entity and a basis")
        if m["kind"] == "unnamed" and m.get("entity") is not None:
            bad("unnamed mention with an asserted entity")
        for p in m.get("proposed", []):
            if p["entity"] not in slugs or not p.get("basis") or not p.get("sources"):
                bad("proposal without a known entity, basis and sources")
    if problems:
        raise SystemExit("\n".join(problems))
    spans = {}
    for m in doc["mentions"]:
        for t in range(m["token_start"], m["token_start"] + m["token_count"]):
            spans.setdefault((m["surah"], m["ayah"], t, m.get("entity")), []).append(m["id"])
    for k, v in spans.items():
        if len(v) > 1:
            problems.append(f"{v}: the same entity twice on one token")
    ids = json.loads((ROOT / "index/mention-ids.json").read_text())
    if {m["id"] for m in doc["mentions"]} - set(ids.values()) or len(set(ids.values())) != len(ids):
        problems.append("mention ids differ from index/mention-ids.json")
    counts = {}
    for m in doc["mentions"]:
        counts[m.get("entity")] = counts.get(m.get("entity"), 0) + 1
    for e in json.loads((ROOT / "index/names.json").read_text(encoding="utf-8"))["entities"]:
        if counts.get(e["slug"], 0) != e["mentions"]:
            problems.append(f"{e['slug']}: the register counts {e['mentions']} mentions, the list has {counts.get(e['slug'], 0)}")
    if problems:
        raise SystemExit("\n".join(problems))
    print(json.dumps({"mentions": len(doc["mentions"]), "named_entities": len(slugs),
                      "other_than_divine": sum(1 for m in doc["mentions"] if m.get("entity") != "allah"), "checked": True}))


if __name__ == "__main__":
    main()
