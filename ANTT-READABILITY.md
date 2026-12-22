# Making translated AnTT readable

Notes from two projects that translate Lean proofs into AnTT and publish the result for people to read: [Verified Talmud](https://github.com/firstpair/verifiedtalmud) with its reader at [talmud.name](https://talmud.name/), and this repository with its reader at [quran.town](https://quran.town/). Both use `lean-to-antt` and the stock `antt` and `antt-core` at [Rattle revision 3237c14](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56).

The same verse, as the translator writes it and as this repository publishes it:

```
pub Quran-S001-v2 : ◌≡◌ {0} {A = Option {0} (List {0} String)} (List-get?internal {0} {α = List {0} String}
    ⦃cα = List-coded {0} {α = String} ⦃cα = String-coded⦄⦄ ayahs 1) (Option-some-con [ … ])
```

```
pub Quran-S001-v2 : get? ayahs 1 ≡ some [ "ٱلْحَمْدُ", "لِلَّهِ", "رَبِّ", "ٱلْعَـٰلَمِينَ" ]
Quran-S001-v2 = rfl
```

## Where the noise comes from

| What you see | Why the translator writes it |
| --- | --- |
| `{0}`, `{0, 0}` | Every universe level is explicit |
| `{α = String}`, `{A = …}` | Every implicit argument is named and given |
| `⦃cα = String-coded⦄`, `List-coded …` | Each Lean type gets a code, an embedding into iterative sets, and polymorphic functions take it as an instance argument |
| `⦃i1 = inst_lt_nat⦄` | Lean's own type class instances, passed by name |
| `let s1 = … in let s2 = … in` | Shared subterms are named once and reused |
| `Char-of_nat 1488`, `String-of_list (List-cons-con …)` | A string is a list of characters, each a number |
| `"\u{5d0}"`, `"\u{671}"` | Stock AnTT refuses right-to-left letters in its input, even inside quotes |
| `◌≡◌ a b`, `List-cons-con a b`, `Nat-add a b` | Operators and constructors are written prefix, under their generated names |
| `Option-some-con`, `List-get?internal` | Generated names for constructors and internal functions |
| `Talmud-WorldAsALidForGehenna-consequence` | Names carry their whole module path |

## Two ways to remove it

**Rewrite for display only.** The Talmud reader does this in the browser, in [`anttReading.js`](https://github.com/firstpair/talmudname). The checked file is untouched. The reading is a view of it, and nothing checks the view. It is cheap and needs no second kernel run. The reader must be able to reach the checked source at any time.

**Rewrite the source and check it again.** This repository does that in [`AnTT/readable.py`](AnTT/readable.py). The short file is what the kernels read. It costs a second elaboration and kernel run per batch, and it needs proof that the short statement means the same as the translator's.

The Talmud project later did a limited version of the second, for strings only (its `readable-antt-1` tag): quoted words and bracketed lists became the checked input, and the rest of the notation stayed a display view.

## Display tricks from the Talmud reader

1. **Fold characters into text.** `Char-of_nat n` becomes a character, a list of characters becomes a string, `String-of_list` of that becomes a quoted word. Only a known constructor with the expected number and shape of arguments is folded. An open list, a variable or another function stays as written.
2. **Lists in brackets.** A closed `List-cons-con` chain becomes `[ "a", "b" ]`. A list with a shared tail stays visible as `("one" ∷ "two" ∷ s3)`.
3. **Infix operators from a fixed table.** `◌≡◌`, `◌<◌`, `◌≤◌`, `◌↔◌`, `Nat-add`, `Nat-mul`, `Nat-pow`, `Bool-and`, `Andᵖ` and a few more. `Eqᵖ A a b` drops its type and reads `a ≡ᵖ b`.
4. **Drop levels and safe implicits.** A brace group of digits goes. `{α = …}` goes only after a head from the operator table or a `List-` or `Nat-` function, and only for a short list of argument names. A declaration's own `{x : A}` binders and record fields stay. Every `⦃name = …⦄` goes.
5. **Inline only trivial bindings.** An `sN` that names a word, a character, a short word list, a list type or a bare operator is substituted. Any binding that names a real computation stays as a `let`, even when it is called `s1`.
6. **Shorten the module's own prefix.** `Talmud-Module-name` reads `name` inside that module, unless the short form would collide with another token or a keyword.
7. **Short names for four functions.** `some`, `length`, `take`, `drop`.
8. **Wrap between clauses.** Lines break between clauses, never inside a name, a quotation or an escape.
9. **Summarize quotation proofs.** A long product of evidence is shown by naming the lemmas it uses, as Lean does. The full term stays one click away.
10. **Isolate right-to-left text.** Each quoted string is its own node with its own direction, so Hebrew cannot reorder the code around it. Controls, bidirectional overrides and separators stay visible as escapes. Combining marks and final letters keep their order.
11. **Fail closed.** If the parser meets a shape it does not know, a comment, or an overlong term, the reader shows the checked source. Copy takes the text in view, and Source always gives the archived declaration.
12. **Keep line links honest.** Quoting changes line numbers, so a line map from every public declaration in the quoted files to the archive is built and checked.

For strings as checked input, the Talmud project added:

13. **Editable `.antt.in` files with raw Hebrew.** A bridge turns them into stock `.antt` files where each letter is a `\u{…}` escape. The two differ in nothing else.
14. **`LeanText`.** Transparent definitions that convert a native AnTT string literal into Lean's translated `String`, using the stock `nat`, `char` and `string` extensions. The axiom allowlist does not change.
15. **Two independent comparisons.** One expands the abbreviations and compares tokens with the archive. The other decodes both spellings and checks every Unicode scalar in order.

## What this repository adds

16. **Let AnTT infer what the translator spells out.** Levels, named implicits and instance arguments are removed from the source itself, and `antt check` elaborates the result. If it elaborates, the kernel sees the full term again. Nothing is hidden from the checker.
17. **Declare the type codes as instances.** `String-coded` and `List-coded` appear because they are passed by name. Declared once as `instance abbrev` in [`AnTT/Notation.antt`](AnTT/Notation.antt) and named on the `use` line, they are found by AnTT and need not be written.
18. **Declare library instances locally.** Where the translator passes `inst_lt_nat` or `inst_decidable_eq_string` by name, the batch gets an `Instances.antt` that declares it as an instance. This also gives `x ∈ xs` for a word and a list of words. Only the instances a batch uses are declared.
19. **One bracket notation for two list types.** A single `Listing` record with an `Item` field serves lists of words and lists of verses, so `[ a, b ]` works for both. Two separate classes did not work: AnTT could not choose between them.
20. **Inline every `sN`.** All bindings go back in place. A binding that names a function is applied where it is used, by beta reduction.
21. **Alias on the `use` line.** `from M use Option-some-con as some` gives `some`, `none`, `get?`, `length`, `take`, `drop` with no new definitions.
22. **Prove each short statement against the translator's.** Beside each module is a companion under `Translated/` with the translator's statements byte for byte, each defined as the short theorem of the same name. Both kernels check the companion. A short statement that said something else would be refused. `AnTT/audit.py` checks that each companion statement is the translator's.
23. **Settle per declaration.** The tool first tries every rewrite at once. If the batch does not elaborate, it goes declaration by declaration and keeps the shortest form that does. No rewrite is assumed safe.
24. **Shape the Lean so the AnTT comes out short.** A statement built from polymorphic `List.take` and `List.drop` could not have its implicits inferred. Stated through a helper on `List String`, `wordsAt verse start words`, the same theorem reads `Mention harun Quran-S019-a28 1 [ … ]` and elaborates on the first try. Keeping each verse as a named definition (`ayahs`, `a28`) keeps long literals out of every statement that uses them.
25. **Three forms, one click apart.** The reader shows the readable source with Arabic written out, the exact input with escapes, and the translator's statement. The audit checks that the first two differ only in the escapes.

## Things that went wrong

- A printer bug put a space before `.field` after a parenthesis. AnTT then refused the term, and the tool wrongly concluded that a `let` and a level were needed. A projection must directly follow a name or `)`.
- An instance is found only if it is named on the `use` line. Importing its module is not enough.
- A file is a module only if its parent has `pub mod Name`.
- Wrapping must run on the decoded text and keep the leading indent. Wrapped escaped text broke lines inside escapes.
- Checking whether a library name exists by looking for its declaration missed `ℕ`. Checking for the token works.

## What is still not clean here

- Record declarations keep their levels: `pub record Mention (a : Entity) (verse : List {0} String) …`. The tool does not touch binders of a record.
- Every Lean proposition comes as a pair, `Fooᵖ : … → Ω` and a record `Foo` with one field `out : El (Fooᵖ …)`. Both are shown.
- Arithmetic stays prefix: `Nat-add (Nat-add stars 1) 1`.
- A mention's proof repeats its term: `≡ᵖ_intro (List String) (words_at …) (words_at …) (rfl)`.
- Two proofs by `decide` each pass one decidability instance that depends on the terms compared (`⦃dp = …⦄`).
- A single word outside a list is written `strLit "…"`.
- Module `use` lines are long.

## Rules worth keeping

- Never rebuild a quotation from a normalized or folded string. Every character shown comes from the checked file.
- Say which text the reader is looking at: readable, exact input, or the translator's.
- A readable form is either unchecked and labeled as a view, or checked and proved equal to the original. Do not publish one that is neither.
- Both kernels accepting a short statement says nothing about whether the Lean model reads the passage correctly.
