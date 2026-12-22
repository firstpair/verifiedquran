import VerifiedQuran.Text.S110
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 110, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S110
open Quran

theorem QM003626 : Mention Catalog.allah S110.a1 3 ["ٱللَّهِ"] := rfl
theorem QM003627 : Mention Catalog.allah S110.a2 5 ["ٱللَّهِ"] := rfl

end Quran.Names.S110
