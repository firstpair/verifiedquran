import VerifiedQuran.Text.S044
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 44, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S044
open Quran

theorem QM003102 : Mention Catalog.firawn S044.a17 5 ["فِرْعَوْنَ"] := rfl
theorem QM003103 : Mention Catalog.allah S044.a18 4 ["ٱللَّهِ"] := rfl
theorem QM003104 : Mention Catalog.allah S044.a19 4 ["ٱللَّهِ"] := rfl
theorem QM003105 : Mention Catalog.bani_israil S044.a30 2 ["بَنِىٓ", "إِسْرَٰٓءِيلَ"] := rfl
theorem QM003106 : Mention Catalog.firawn S044.a31 1 ["فِرْعَوْنَ"] := rfl
theorem QM003107 : Mention Catalog.tubba S044.a37 4 ["تُبَّعٍ"] := rfl
theorem QM003108 : Mention Catalog.allah S044.a42 3 ["ٱللَّهُ"] := rfl

end Quran.Names.S044
