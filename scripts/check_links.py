#!/usr/bin/env python3
"""Check index/scripture-links.json against the sibling sites' own name lists.

Usage: python3 scripts/check_links.py [TALMUDNAME_CHECKOUT [BIBLEYACHTS_CHECKOUT]]

Every entity must be in index/names.json and every destination id must exist
in that site's public/names.json. Where the Talmud site already maps one of
its people to a Bible profile, a Tanakh link here for the same figure must
name the same Bible id, so the three sites agree.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    talmud = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT.parent / "talmudname")
    bible = Path(sys.argv[2] if len(sys.argv) > 2 else ROOT.parent / "bibleyachts")
    doc = json.loads((ROOT / "index/scripture-links.json").read_text(encoding="utf-8"))
    slugs = {e["slug"] for e in json.loads((ROOT / "index/names.json").read_text(encoding="utf-8"))["entities"]}
    ids = {
        "talmud": {p["id"] for p in json.loads((talmud / "public/names.json").read_text(encoding="utf-8"))},
        "bible": {p["id"] for p in json.loads((bible / "public/names.json").read_text(encoding="utf-8"))},
    }
    ids["tanakh"] = ids["bible"]
    bridge = json.loads((talmud / "src/biblePeople.json").read_text(encoding="utf-8"))
    problems, seen, by_entity = [], set(), {}
    for row in doc["links"]:
        key = (row["entity"], row["site"])
        if key in seen:
            problems.append(f"repeated link {key}")
        seen.add(key)
        if row["entity"] not in slugs:
            problems.append(f"unknown entity {row['entity']}")
        if row["site"] not in doc["sites"] or row["id"] not in ids.get(row["site"], ()):
            problems.append(f"{key}: no profile {row['id']}")
        if row["relation"] not in ("same-figure", "proposed", "same-name") or not row.get("basis") or not row.get("reviewed"):
            problems.append(f"{key}: needs a relation, basis and review date")
        by_entity.setdefault(row["entity"], {})[row["site"]] = row["id"]
    for entity, sites in by_entity.items():
        mapped = bridge.get(sites.get("talmud"), {})
        if "tanakh" in sites and mapped.get("tanakh") and mapped["id"] != sites["tanakh"]:
            problems.append(f"{entity}: Talmud.name sends {sites['talmud']} to {mapped['id']}, this register to {sites['tanakh']}")
    if problems:
        raise SystemExit("\n".join(problems))
    print(json.dumps({"links": len(doc["links"]), "entities": len(by_entity), "checked": True}))


if __name__ == "__main__":
    main()
