import VerifiedQuran.Text.S076
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 76, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S076
open Quran

theorem QM003588 : Mention Catalog.allah S076.a6 4 ["ٱللَّهِ"] := rfl
theorem QM003589 : Mention Catalog.allah S076.a9 3 ["ٱللَّهِ"] := rfl
theorem QM003590 : Mention Catalog.allah S076.a11 1 ["ٱللَّهُ"] := rfl
theorem QM003814 : Mention Catalog.quran S076.a23 4 ["ٱلْقُرْءَانَ"] := rfl
theorem QM003591 : Mention Catalog.allah S076.a30 5 ["ٱللَّهُ"] := rfl
theorem QM003592 : Mention Catalog.allah S076.a30 8 ["ٱللَّهَ"] := rfl

end Quran.Names.S076
