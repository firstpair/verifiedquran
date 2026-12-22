#!/usr/bin/env python3
"""Write one Lean theorem per mention of index/mentions.json.

Usage: python3 scripts/build_name_proofs.py [--check]

For surah N with mentions this writes VerifiedQuran/Names/SNNN.lean and
statements/Names/SNNN.json, and the root VerifiedQuran/Names.lean. A theorem
is named by the mention's permanent id and states that the mention's words
stand at its place in the verse. Words are copied from the witness. An
unnamed participant has no entity and gets no theorem.
"""
import json
from pathlib import Path
import sys

import import_tanzil

ROOT = Path(__file__).resolve().parents[1]


def lean_string(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build():
    names = {e["slug"]: e for e in json.loads((ROOT / "index/names.json").read_text(encoding="utf-8"))["entities"]}
    mentions = json.loads((ROOT / "index/mentions.json").read_text(encoding="utf-8"))["mentions"]
    surahs = import_tanzil.read()
    by_surah = {}
    for m in mentions:
        if m.get("entity"):
            by_surah.setdefault(m["surah"], []).append(m)
    docs = {}
    for n, rows in sorted(by_surah.items()):
        label = f"S{n:03d}"
        lines = [f"import VerifiedQuran.Text.{label}", "import VerifiedQuran.Catalog", "import VerifiedQuran.Mention", "",
                 f"/-! Mentions of named entities in surah {n}, one theorem per row of index/mentions.json.",
                 "Written by scripts/build_name_proofs.py. Words are copied from the witness. -/",
                 f"namespace Quran.Names.{label}", "open Quran", ""]
        statements = []
        for m in rows:
            tokens = surahs[n - 1]["ayahs"][m["ayah"] - 1].split(" ")
            words = tokens[m["token_start"]:m["token_start"] + m["token_count"]]
            if " ".join(words) != m["surface"]:
                raise SystemExit(f"{m['id']}: the witness differs from the mention")
            e = names[m["entity"]]
            lines.append(f"theorem {m['id']} : Mention Catalog.{m['entity'].replace('-', '_')} {label}.a{m['ayah']} "
                         f"{m['token_start']} [{', '.join(lean_string(w) for w in words)}] := rfl")
            what = "is named" if m["kind"] == "named" else "is meant by a title"
            statements.append({
                "theorem": f"Quran.Names.{label}.{m['id']}", "kind": "mention",
                "title": f"{e['english']} {what} in {n}:{m['ayah']}",
                "source": f"Quran {n}:{m['ayah']}", "witness": "tanzil-uthmani-1.1", "url": f"https://tanzil.net/#{n}:{m['ayah']}",
                "span": {"surah": n, "ayah": m["ayah"], "token_start": m["token_start"], "token_count": m["token_count"],
                         "scalars": m["scalars"]},
                "mention": m["id"],
                "note": "The theorem shows that these words stand at this place in the verse. Filing them under this entity is the index's reading. Its basis: " + m["basis"] + ".",
                "entities": [m["entity"]]})
        lines += ["", f"end Quran.Names.{label}", ""]
        docs[f"VerifiedQuran/Names/{label}.lean"] = "\n".join(lines)
        docs[f"statements/Names/{label}.json"] = json.dumps(statements, ensure_ascii=False, indent=1) + "\n"
    docs["VerifiedQuran/Names.lean"] = "".join(f"import VerifiedQuran.Names.S{n:03d}\n" for n in sorted(by_surah))
    return docs, sum(len(v) for v in by_surah.values())


def main():
    docs, count = build()
    check = "--check" in sys.argv
    wanted = {ROOT / rel for rel in docs}
    for folder in ("VerifiedQuran/Names", "statements/Names"):
        for path in (ROOT / folder).glob("*"):
            if path not in wanted:
                if check:
                    raise SystemExit(f"{path} is not in the index")
                path.unlink()
    for rel, text in docs.items():
        path = ROOT / rel
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"{rel} is stale: run scripts/build_name_proofs.py")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    print(json.dumps({"modules": len(docs) // 2, "theorems": count, "written": not check}))


if __name__ == "__main__":
    main()
