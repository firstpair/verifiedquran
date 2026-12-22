# AnTT proofs for Verified Quran

All 10,185 registered theorems passed both AnTT kernels in 210 batches, one batch per Lean module. [theorems.json](theorems.json) maps each Lean name to its batch, AnTT file and line. [summary.json](summary.json) has the totals. [replay.jsonl](replay.jsonl) is a clean run made with `AnTT/replay.py --all` from the files published here: 210 of 210 batches passed.

## Reading the AnTT

A verse reads like this, in `reading/src/VerifiedQuran/Text/S001.antt.in` of batch `S001`:

```
pub Quran-S001-v2 : get? ayahs 1 ≡ some [ "ٱلْحَمْدُ", "لِلَّهِ", "رَبِّ", "ٱلْعَـٰلَمِينَ" ]
Quran-S001-v2 = rfl
```

`get?` is Lean's `ayahs[1]?`, counted from zero, so this is verse 2.

The translator does not write it that way. It spells out every universe level, every implicit argument and the code it gives each type, and names shared subterms `s1`, `s2` and so on:

```
pub Quran-S001-v2 : ◌≡◌ {0} {A = Option {0} (List {0} String)} (List-get?internal {0} {α = List {0} String}
    ⦃cα = List-coded {0} {α = String} ⦃cα = String-coded⦄⦄ ayahs 1) (Option-some-con [ … ])
```

AnTT can infer nearly all of that. `AnTT/readable.py` leaves it out, puts the `sN` bindings back in place, writes `≡` between its sides and lists in brackets, and gives six library names the short names Lean shows (`some`, `none`, `get?`, `length`, `take`, `drop`). A binding that names a function is applied where it is used. [Notation.antt](Notation.antt) holds the few abbreviations this needs.

The rewriting is not trusted. Beside each module there is a companion under `Translated/` with the translator's statements, byte for byte, each proved by the short theorem of the same name. Both kernels check the companion too, so a short statement that said something else would be refused. `python3 AnTT/audit.py` confirms that every companion statement is the one in [translated](translated).

Three files matter for a module in a batch.

| File | What it is |
| --- | --- |
| `reading/src/VerifiedQuran/….antt.in` | The readable source, with Arabic written out |
| `src/VerifiedQuran/….antt` | The exact input the kernels read. Stock AnTT refuses right-to-left letters in its input, as it does for Hebrew, so each Arabic letter and mark inside a string is a `\u{…}` escape. The two files differ in nothing else, and the audit checks that |
| `src/VerifiedQuran/Translated/….antt` | The translator's statements, proved by the short ones |

No theorem statement has a level, an implicit argument, an instance argument or an `sN` binding left. Record declarations still carry levels in their binders, as in `(verse : List {0} String)`. Where the translator passes a library instance by name, such as the order on numbers or equality of strings, the batch declares it once in `Instances.antt` so that AnTT finds it. That module also gives `x ∈ xs` for a word and a list of words.

[ANTT-READABILITY.md](../ANTT-READABILITY.md) lists every technique used, with those of the Talmud reader, and what is still not clean.

The rest of what remains is in proof bodies of the two argument modules. Two proofs by `decide` each pass one decidability instance that depends on the terms being compared (`⦃dp = …⦄` in `two_spellings` and `father_unnamed_in_this_verse`). A single word outside a list is written `strLit "…"`, the conversion from a string literal, eight times.

## How a batch is checked

A batch follows directly after its Lean module builds.

1. `lean-dump` writes the compiled declarations of the module and what they depend on.
2. `lean-to-antt` translates them to AnTT.
3. `antt` elaborates the project once into an empty, private cache.
4. The cache is made read-only. `antt-core --kernel new` and `antt-core --kernel proved` then run as two processes at the same time on that cache, with the same limits, extensions and allowed axioms. Both must exit successfully with the same item count and nothing left out, their running times must overlap, and the cache must be unchanged afterwards.
5. `AnTT/readable.py` rewrites the project into the short form with its companions, and steps 3 and 4 run again on that. This second project is the one published under [batches](batches).

`scripts/antt_batch.py` does steps 1 to 4 and `scripts/antt_all.py` runs it for every module, several batches at once. The translator's own output from step 4 is kept under [translated](translated), with its two run records. `AnTT/replay.py --translated` replays it.

Each manifest lists its files by SHA-256, and the files are in [store](store) under those names. The axiom report in `theorems.json` comes from the kernels' report on the translator's output in step 4. The readable project is held to the same allowed list.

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

The layout driver for steps 3 and 4 (`check_parallel.py`, `kernel_pair.py`, `quoted_check.py`, `lean_strings.py`, `quote_project.py`) is the one the Verified Bible and Verified Talmud workers use. It derives from Rattle's `mathlib/tools/check.py` and is not vendored here. Put those five files in `AnTT/worker` to translate new modules. Each manifest under `translated` records their SHA-256. `AnTT/readable.py` and `AnTT/replay.py` need none of them.

## Translate a new module

```sh
scripts/worker.sh up          # create the local worker container
scripts/worker.sh sync        # copy the working tree in
scripts/worker.sh run sh -c 'lake build && python3 scripts/export.py > .lake/statements.json'
scripts/worker.sh run python3 scripts/antt_batch.py MyModule VerifiedQuran.MyModule
scripts/worker.sh run python3 AnTT/collect.py
scripts/worker.sh run python3 AnTT/readable.py MyModule
```
