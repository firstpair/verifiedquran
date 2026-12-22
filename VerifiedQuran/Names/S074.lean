import VerifiedQuran.Text.S074
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 74, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S074
open Quran

theorem QM003811 : Mention Catalog.saqar S074.a26 1 ["سَقَرَ"] := rfl
theorem QM003812 : Mention Catalog.saqar S074.a27 3 ["سَقَرُ"] := rfl
theorem QM003585 : Mention Catalog.allah S074.a31 38 ["ٱللَّهُ"] := rfl
theorem QM003586 : Mention Catalog.allah S074.a31 44 ["ٱللَّهُ"] := rfl
theorem QM003813 : Mention Catalog.saqar S074.a42 3 ["سَقَرَ"] := rfl
theorem QM003587 : Mention Catalog.allah S074.a56 5 ["ٱللَّهُ"] := rfl

end Quran.Names.S074
