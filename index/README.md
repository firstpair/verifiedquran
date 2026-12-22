# The name index

Every word of the witness that names a person, an angel, a people, a place, a scripture, an idol or a place of the hereafter, with its exact place in the verse. The divine name is indexed too and counted apart.

| File | Contents |
| --- | --- |
| `names.json` | One row per name: permanent id, slug, kind, Arabic copied from the witness, English and Russian names, counts |
| `mentions.json` | One row per mention: permanent id, verse, token span, scalar interval, the words, two words of context each side, the basis |
| `mention-ids.json`, `entity-ids.json` | Every id ever issued. An id is never reused |
| `name-candidates.json` | Every candidate the nominator found, with its status and basis, the rejected ones included |
| `name-review.json` | Decisions and notes made by hand, each with its reason |
| `manual-mentions.json` | Participants a verse leaves unnamed, with a cited proposal for who is meant |
| `scripture-links.json` | Reviewed links from a name here to a profile on Talmud.name or Bible.yachts |
| `inventory.json` | The addresses of the witness: 114 surahs, 6,236 verses |

## What is counted

A mention is one span of tokens in one verse. `ٱللَّهِ` in 1:1 is a mention, and so is the two-token `بَنِىٓ إِسْرَٰٓءِيلَ` in 2:40. A name inside a longer name belongs to the longer one, so Israil inside the Children of Israil is not counted again for Yaqub.

The index holds 112 names and 3,824 mentions. Of these 2,704 are the divine name, 1,119 are other names and one is an unnamed participant. Run `python3 scripts/build_names.py --check` for the current figures by kind.

Not indexed yet: the epithets of God, the other names of the Quran such as the Criterion, the rivers and springs of the hereafter, pronouns, and participants a verse leaves unnamed. The one unnamed mention on file is the father in 12:4, kept as a worked example.

## How a mention gets in

1. `scripts/search_key.py` turns each token into a Latin key by a fixed table. Marks are dropped and letter variants merged. The key is used to find words. No quotation is ever rebuilt from it.
2. `scripts/name_forms.py` lists each name with the key patterns it is written in. A pattern is marked distinctive when no other word of the witness shares it.
3. `scripts/nominate.py` finds every token that fits a pattern, with the prefixes Arabic attaches to a word. A distinctive form is accepted. Any other form is accepted only if the English witness names the entity in the same verse, and is rejected if it does not. A decision in `name-review.json` overrides both.
4. `scripts/build_names.py` writes the registers and the Lean catalog. `scripts/build_name_proofs.py` writes one theorem per mention.

Step 3 reads the English witness, QuranEnc `english_rwwad` 1.0.22, from a checkout of the reader. That translation is not redistributed here, so `name-candidates.json` is the record of the run.

## What the theorems show

`Quran.Names.S012.QM000001` states that the word `يُوسُفُ` stands at token 2 of 12:4. Lean checks it and both AnTT kernels check its translation. That the word refers to Yusuf is the index's reading. The theorem carries the entity so the claim is visible, and no proof establishes it.

Where readers differ, the mention carries a note. The Harun of 19:28, the Imran of 3:33 and Israil as a name of Yaqub in 3:93 and 19:58 are the cases so far.

## Review

The forms, the 72 rejected candidates, the 92 accepted on the English witness's evidence and every link were reviewed by Claude on 2026-12-22. No scholar of Arabic or of the Quran has reviewed the index yet.

Known limits:

- A name the nominator has no pattern for is missed. A reverse check looked at the 103 verses where the English witness names an indexed figure outside brackets and the index has no mention of that figure. In 64 the Arabic has a pronoun or a verb where the translation supplies the name. In 39 the name is Israil inside the Children of Israil. The check covers only figures the index already lists.
- A word accepted because the translation names the entity in the same verse could still be a homograph. All 92 were read one by one.
- 2:61 has a word read either as Egypt or as any town. It is left unresolved and has no mention.

## Links to the Talmud and the Bible

Each row of `scripture-links.json` joins a name here to an independent profile id there and says what is claimed: the same figure, a proposed identification, or only a shared name. `scripts/check_links.py` checks every id against both sites' own indexes. A link claims no shared wording and no dependence of one text on the other.

The sibling sites link back from the same register. `scripts/reverse_links.py` writes `reverse-links.json`, each site's profile ids with the Quran names linked to them, and with `--install` copies the matching part into a checkout of `talmudname` or `bibleyachts` as `src/quranPeople.json`. Run it with `--check --install ../talmudname ../bibleyachts` to confirm both sites carry the current register.
