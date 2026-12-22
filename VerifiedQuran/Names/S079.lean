import VerifiedQuran.Text.S079
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 79, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S079
open Quran

theorem QM003593 : Mention Catalog.musa S079.a15 3 ["مُوسَىٰٓ"] := rfl
theorem QM003594 : Mention Catalog.tuwa S079.a16 5 ["طُوًى"] := rfl
theorem QM003595 : Mention Catalog.firawn S079.a17 2 ["فِرْعَوْنَ"] := rfl
theorem QM003596 : Mention Catalog.allah S079.a25 1 ["ٱللَّهُ"] := rfl

end Quran.Names.S079
