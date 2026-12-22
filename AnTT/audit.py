#!/usr/bin/env python3
"""Audit the published AnTT folder without running a kernel.

Usage: python3 AnTT/audit.py

Checks that
  - every stored file matches the SHA-256 it is named by,
  - every batch records both kernels passing with equal item counts, run at
    the same time, and the Lean sources it was translated from are the
    files in this checkout,
  - the registered theorems and the AnTT index name exactly the same set,
  - for every verse, the strings in the exact AnTT input the kernels read
    decode to the witness's tokens, in order, and the readable source holds
    the same tokens written out. Marks are compared scalar by scalar.
To check the proofs themselves, replay a batch with AnTT/replay.py.
"""

import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import import_tanzil  # noqa: E402

STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')


def decode(literal):
    def one(m):
        if m[1]:
            return chr(int(m[1], 16))
        return {"n": "\n", "t": "\t", "r": "\r", "0": "\0", '"': '"', "\\": "\\"}[m[2]]
    return re.sub(r"\\u\{([0-9a-fA-F]+)\}|\\(.)", one, literal)


def declaration(lines, line):
    end = line - 1
    while end < len(lines) and lines[end].strip():
        end += 1
    return "\n".join(lines[line - 1:end])


def main():
    here = ROOT / "AnTT"
    store = here / "store"
    for path in store.glob("*/*"):
        if hashlib.sha256(path.read_bytes()).hexdigest() != path.name:
            raise SystemExit(f"Damaged stored file {path}")
    batches = {p.stem: json.loads(p.read_text()) for p in (here / "batches").glob("*.json")}
    theorems = json.loads((here / "theorems.json").read_text())
    registered = set()
    for path in (ROOT / "statements").rglob("*.json"):
        registered |= {r["theorem"] for r in json.loads(path.read_text(encoding="utf-8"))}
    if registered != set(theorems):
        raise SystemExit(f"Registers and AnTT index differ: {sorted(registered ^ set(theorems))[:5]}")
    targets = 0
    for label, b in batches.items():
        k = b["kernels"]
        if set(k) != {"new", "proved"} or not b["parallel"] or any(v["exit"] for v in k.values()):
            raise SystemExit(f"{label}: both kernels must pass, run together")
        if k["new"]["items"] != k["proved"]["items"] or k["new"]["items"] != b["items"] or not b["verdict"].startswith("PASSED"):
            raise SystemExit(f"{label}: kernel counts differ")
        for rel, h in b["sources"].items():
            if hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() != h:
                raise SystemExit(f"{label}: {rel} changed since it was translated")
        if any(theorems[t]["batch"] != label for t in b["targets"]):
            raise SystemExit(f"{label}: target listed under another batch")
        targets += len(b["targets"])
    if targets != len(theorems):
        raise SystemExit("A theorem is in no batch or in two")

    def text(label, rel):
        h = batches[label]["files"][rel]
        return (store / h[:2] / h).read_text(encoding="utf-8").split("\n")

    verses = 0
    for s in import_tanzil.read():
        label = f"S{s['surah']:03d}"
        any_entry = theorems[f"Quran.{label}.v1"]
        stock, reading = text(label, any_entry["file"]), text(label, any_entry["reading"])
        for i, verse in enumerate(s["ayahs"], start=1):
            entry = theorems[f"Quran.{label}.v{i}"]
            want = verse.split(" ")
            exact = declaration(stock, entry["line"])
            statement = exact.split("\n" + entry["symbol"] + " =")[0]
            got = [decode(x) for x in STRING.findall(statement)]
            if got != want:
                raise SystemExit(f"{entry['symbol']}: the checked input does not spell the witness's tokens")
            if any(ord(c) > 0x7F for c in statement if c not in "≡◌→α⦃⦄×ℕ"):
                raise SystemExit(f"{entry['symbol']}: unexpected characters in the checked input")
            readable = declaration(reading, entry["reading_line"]).split("\n" + entry["symbol"] + " =")[0]
            if STRING.findall(readable) != want:
                raise SystemExit(f"{entry['symbol']}: the readable source differs from the witness")
            verses += 1
    print(json.dumps({"batches": len(batches), "theorems": len(theorems), "stored_files": sum(1 for _ in store.glob('*/*')),
                      "verses_spelled_as_witness": verses, "items_per_kernel": sum(b["items"] for b in batches.values())}))


if __name__ == "__main__":
    main()
