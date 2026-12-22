import VerifiedQuran.Text.S070
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 70, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S070
open Quran

theorem QM003550 : Mention Catalog.allah S070.a3 1 ["ٱللَّهِ"] := rfl
theorem QM003805 : Mention Catalog.laza S070.a15 3 ["لَظَىٰ"] := rfl

end Quran.Names.S070
