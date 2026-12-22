import VerifiedQuran.Text.S112
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 112, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S112
open Quran

theorem QM003629 : Mention Catalog.allah S112.a1 2 ["ٱللَّهُ"] := rfl
theorem QM003630 : Mention Catalog.allah S112.a2 0 ["ٱللَّهُ"] := rfl

end Quran.Names.S112
