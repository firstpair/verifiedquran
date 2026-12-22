import VerifiedQuran.Text.S084
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 84, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S084
open Quran

theorem QM003816 : Mention Catalog.quran S084.a21 3 ["ٱلْقُرْءَانُ"] := rfl
theorem QM003599 : Mention Catalog.allah S084.a23 0 ["وَٱللَّهُ"] := rfl

end Quran.Names.S084
