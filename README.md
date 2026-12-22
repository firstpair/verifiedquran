# Verified Quran

Machine-checked statements about the text of the Quran, in Lean 4 and in AnTT.

The text is the [Tanzil Project](https://tanzil.net/) Uthmani edition, version 1.1, kept unchanged under [sources/tanzil](sources/tanzil). Its 114 surahs hold 6,236 numbered verses. Every verse has a theorem stating its exact wording, and every one of those theorems is checked twice: by Lean 4.35.0, and by two AnTT kernels running at the same time on a translation of the Lean proof.

| | Count |
| --- | --- |
| Verses in the witness | 6,236 |
| Verses with a wording theorem checked in Lean | 6,236 |
| Verses with that theorem accepted by both AnTT kernels | 6,236 |
| Surah verse-count theorems | 114 |
| Statements about the invocation at surah openings | 6 |
| Statements arguing about a passage (12:4) | 6 |
| Theorems in all | 6,362 |
| AnTT batches, all passed | 116 |
| Items each kernel checked | 571,942 |

A wording theorem is a transcription check. It says that verse *k* of a surah is exactly a given list of tokens. It says nothing about meaning. Arguments about meaning are separate modules, and so far there is one, on 12:4. Verses cited by an argument: 2 of 6,236. That number is the one that will grow.

## What a proof here does and does not show

A proof shows that a statement follows from its definitions and premises. It does not certify a historical event, a theological reading, which text came first, or the fidelity of a translation. Each argument labels its premises as wording of the source, a disputed reading or a modeling choice. See [JosephVision.lean](VerifiedQuran/JosephVision.lean): the verse fixes that Yusuf said he saw a vision. Two further premises are needed before the scene counts as an event, and two countermodels show that neither can be dropped.

## Layout

| Path | Contents |
| --- | --- |
| `sources/tanzil/quran-uthmani.xml` | The witness, byte for byte, with its notice. SHA-256 `c5052534…efec81244` |
| `VerifiedQuran/Text/S001.lean` … `S114.lean` | Generated. Each verse as a list of tokens and a theorem fixing it at its position |
| `VerifiedQuran/Basmala.lean` | Where the invocation stands: numbered in surah 1, absent before surah 9, inside 27:30, and spelled two ways |
| `VerifiedQuran/JosephVision.lean` | 12:4, a report of a vision, with its premises and countermodels |
| `statements/` | One row per public theorem: title, source, note, premises, names |
| `index/` | Address inventory, names, mentions with exact spans, links to Talmud.name and Bible.yachts |
| `AnTT/` | The translated sources the kernels read, a manifest per batch and the replay tools |
| `scripts/` | Importer, exporter, quotation tool and the Lean to AnTT batch runner |

## Check it yourself

Lean, natively on a Mac or Linux machine with [elan](https://github.com/leanprover/elan):

```sh
python3 scripts/import_tanzil.py --check   # the generated modules are what the witness produces
lake build                                 # Lean 4.35.0 checks all 122 modules
python3 scripts/export.py > .lake/statements.json   # every theorem is registered, axioms audited
python3 scripts/check_mentions.py          # every stored span matches the witness
python3 AnTT/audit.py                      # verses decode to the witness; short statements match the translator
```

AnTT, on Linux with `antt` and `antt-core` from [Rattle revision 3237c14](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56) on PATH:

```sh
python3 AnTT/replay.py JosephVision        # one batch, both kernels at once
python3 AnTT/replay.py --all --jobs 3 > replay.jsonl
```

[AnTT/README.md](AnTT/README.md) explains the batches, the worker image and how a new Lean module is translated and checked right after it builds.

## Quoting the text

Take quotations from `python3 scripts/quote.py 12:4 1 3`, never by typing or pasting. The witness stores some marks in an order that Unicode normalization changes. A retyped word can look identical and still differ, and the kernel will refuse it. That happened on the first day of this project and is why the tool exists.

## Terms

The Arabic text is copyright the Tanzil Project and licensed under Creative Commons Attribution 3.0, for verbatim copies only. Its notice is reproduced in every generated module. Changing the text is not allowed. Track updates at [tanzil.net/updates](http://tanzil.net/updates/).
