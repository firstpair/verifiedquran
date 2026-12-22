import VerifiedQuran.Text.S095
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 95, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S095
open Quran

theorem QM003617 : Mention Catalog.tur S095.a2 0 ["وَطُورِ"] := rfl
theorem QM003618 : Mention Catalog.sinai S095.a2 1 ["سِينِينَ"] := rfl
theorem QM003619 : Mention Catalog.allah S095.a8 1 ["ٱللَّهُ"] := rfl

end Quran.Names.S095
