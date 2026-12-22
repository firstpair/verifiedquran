# AnTT proofs for Verified Quran

All 6,362 registered theorems passed both AnTT kernels in 116 batches, one batch per Lean module. [theorems.json](theorems.json) maps each Lean name to its batch, AnTT file, line and reported axioms. [summary.json](summary.json) has the totals and [replay.jsonl](replay.jsonl) the record of the translating run. [store-replay.jsonl](store-replay.jsonl) is a second, clean run made with `AnTT/replay.py --all` from the files published here: 116 of 116 batches passed again, with the same item counts.

## How a batch is checked

A batch follows directly after its Lean module builds. `scripts/antt_batch.py` does four things.

1. `lean-dump` writes the compiled declarations of the module and what they depend on.
2. `lean-to-antt` translates them to AnTT.
3. `antt` elaborates the project once into an empty, private cache.
4. The cache is made read-only. `antt-core --kernel new` and `antt-core --kernel proved` then run as two processes at the same time on that cache, with the same limits, extensions and allowed axioms. Both must exit successfully with the same item count and nothing left out, their running times must overlap, and the cache must be unchanged afterwards.

`scripts/antt_all.py` runs every module this way, several batches at once, and reuses a receipt only when the sources, targets and tools are unchanged.

## Reading the AnTT

Each batch manifest under [batches](batches) lists its files by SHA-256, and the files are in [store](store) under those names. Two files matter for reading a module.

- `reading/src/VerifiedQuran/….antt.in` is the readable source. Arabic is written out in quoted strings and word lists are bracketed.
- `src/VerifiedQuran/….antt` is the exact input the kernels read. Stock AnTT refuses right-to-left letters in its input, as it does for Hebrew, so each Arabic letter and mark is spelled as a `\u{…}` escape. The two files differ only in that spelling.

`python3 AnTT/audit.py` decodes the escapes for all 6,236 verses and compares them, scalar by scalar, with the witness.

## Trust

Kernel acceptance establishes the translated statements under the listed axioms and native extensions (`nat`, `char`, `string`). Every theorem here reports `Prim.Axiom.lem` and no other axiom. That the AnTT statement says what the Lean statement says rests on the translator. The reading of a verse rests on the premises its statement row lists.

## Tools and pins

| Tool | Pin |
| --- | --- |
| Lean | 4.35.0, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc` |
| Translator and AnTT library | Rattle revision `3237c1496bb7566637d2bacf51c67d8c984d4e56` |
| `antt` | SHA-256 `61008ed2c260628a2a73fdce1643d9cdcaeb02d94f9e0acd66c128da80c577f8` |
| `antt-core` | SHA-256 `388fc89b22a125f72d275cb5bb737d1a2d8ff206ea02c2fe69ac8119aa8a3be7` |
| Worker base image | `debian:13.8@sha256:a6a49c76a9f57125e5351d1fabd20e68b6ee5a0d4a2346dc95e793f240f081c9`, linux/amd64 |

The two binaries are the same files used by the Verified Bible and Verified Talmud workers. [Dockerfile](Dockerfile) builds the worker image from a context holding the Lean release archive, the `antt` folder of the Rattle checkout (`lib` and `mathlib/tools`) and a `bin` folder with the two binaries. Each batch manifest records the SHA-256 of every tool it used.

The layout driver (`check_parallel.py`, `kernel_pair.py`, `quoted_check.py`, `lean_strings.py`, `quote_project.py`) is the one the Verified Bible and Verified Talmud workers use. It derives from Rattle's `mathlib/tools/check.py` and is not vendored here. Put those five files in `AnTT/worker` to translate new modules. Each batch manifest records their SHA-256. `AnTT/replay.py` needs none of them.

## Translate a new module

```sh
scripts/worker.sh up          # create the local worker container
scripts/worker.sh sync        # copy the working tree in
scripts/worker.sh run sh -c 'lake build && python3 scripts/export.py > .lake/statements.json'
scripts/worker.sh run python3 scripts/antt_batch.py MyModule VerifiedQuran.MyModule
scripts/worker.sh run python3 AnTT/collect.py
```
