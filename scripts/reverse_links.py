#!/usr/bin/env python3
"""Project the reviewed link register onto each sibling site.

Usage: python3 scripts/reverse_links.py [--check] [--install SITE_DIR ...]

index/scripture-links.json is the one reviewed register. This writes
index/reverse-links.json: for Talmud.name and for Bible.yachts, each of
their profile ids with the Quran names linked to it. With --install the
matching part is written to SITE_DIR/src/quranPeople.json, for a checkout
of talmudname or bibleyachts. With --check nothing is written, and the
files, the installed copies included, must already be current.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SITES = {"talmudname": "talmud", "bibleyachts": "bible"}


def build():
    names = {e["slug"]: e for e in json.loads((ROOT / "index/names.json").read_text(encoding="utf-8"))["entities"]}
    register = json.loads((ROOT / "index/scripture-links.json").read_text(encoding="utf-8"))
    out = {"talmud": {}, "bible": {}}
    for link in register["links"]:
        e = names[link["entity"]]
        # The Tanakh view and the full Bible view share one set of profile ids.
        side = "talmud" if link["site"] == "talmud" else "bible"
        row = {"slug": e["slug"], "name": e["english"], "relation": link["relation"]}
        rows = out[side].setdefault(link["id"], [])
        if row not in rows:
            rows.append(row)
    return {side: dict(sorted(ids.items())) for side, ids in out.items()}


def text(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1) + "\n"


def main():
    args = sys.argv[1:]
    check = "--check" in args
    installs = [Path(a) for a in args[args.index("--install") + 1:]] if "--install" in args else []
    data = build()
    targets = {ROOT / "index/reverse-links.json": text(data)}
    for site in installs:
        targets[site / "src/quranPeople.json"] = text(data[SITES[site.resolve().name]])
    for path, want in targets.items():
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != want:
                raise SystemExit(f"{path} is stale: run scripts/reverse_links.py")
        else:
            path.write_text(want, encoding="utf-8")
    print(json.dumps({"talmud_profiles": len(data["talmud"]), "bible_profiles": len(data["bible"]), "written": not check,
                      "files": [str(p) for p in targets]}))


if __name__ == "__main__":
    main()
