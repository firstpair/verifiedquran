import VerifiedQuran.Text.S001
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 1, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S001
open Quran

theorem QM000005 : Mention Catalog.allah S001.a1 1 ["ٱللَّهِ"] := rfl
theorem QM000006 : Mention Catalog.allah S001.a2 1 ["لِلَّهِ"] := rfl

end Quran.Names.S001
