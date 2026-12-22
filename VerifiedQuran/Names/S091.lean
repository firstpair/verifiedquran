import VerifiedQuran.Text.S091
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 91, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S091
open Quran

theorem QM003614 : Mention Catalog.thamud S091.a11 1 ["ثَمُودُ"] := rfl
theorem QM003615 : Mention Catalog.allah S091.a13 3 ["ٱللَّهِ"] := rfl
theorem QM003616 : Mention Catalog.allah S091.a13 5 ["ٱللَّهِ"] := rfl

end Quran.Names.S091
