import VerifiedQuran.Text.S067
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 67, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S067
open Quran

theorem QM003539 : Mention Catalog.tur S067.a3 19 ["فُطُورٍ"] := rfl
theorem QM003803 : Mention Catalog.jahannam S067.a6 4 ["جَهَنَّمَ"] := rfl
theorem QM003540 : Mention Catalog.allah S067.a9 9 ["ٱللَّهُ"] := rfl
theorem QM003541 : Mention Catalog.allah S067.a26 4 ["ٱللَّهِ"] := rfl
theorem QM003542 : Mention Catalog.allah S067.a28 4 ["ٱللَّهُ"] := rfl

end Quran.Names.S067
