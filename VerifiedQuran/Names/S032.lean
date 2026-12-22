import VerifiedQuran.Text.S032
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 32, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S032
open Quran

theorem QM002690 : Mention Catalog.allah S032.a4 0 ["ٱللَّهُ"] := rfl
theorem QM003746 : Mention Catalog.jahannam S032.a13 11 ["جَهَنَّمَ"] := rfl
theorem QM002691 : Mention Catalog.musa S032.a23 2 ["مُوسَى"] := rfl
theorem QM002692 : Mention Catalog.bani_israil S032.a23 13 ["لِّبَنِىٓ", "إِسْرَٰٓءِيلَ"] := rfl

end Quran.Names.S032
