import VerifiedQuran.Text.S087
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 87, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S087
open Quran

theorem QM003606 : Mention Catalog.allah S087.a7 3 ["ٱللَّهُ"] := rfl
theorem QM003607 : Mention Catalog.ibrahim S087.a19 1 ["إِبْرَٰهِيمَ"] := rfl
theorem QM003608 : Mention Catalog.musa S087.a19 2 ["وَمُوسَىٰ"] := rfl

end Quran.Names.S087
