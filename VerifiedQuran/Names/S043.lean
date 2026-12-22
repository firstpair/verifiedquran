import VerifiedQuran.Text.S043
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 43, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S043
open Quran

theorem QM003773 : Mention Catalog.quran S043.a3 2 ["قُرْءَٰنًا"] := rfl
theorem QM003090 : Mention Catalog.ibrahim S043.a26 2 ["إِبْرَٰهِيمُ"] := rfl
theorem QM003774 : Mention Catalog.quran S043.a31 4 ["ٱلْقُرْءَانُ"] := rfl
theorem QM003091 : Mention Catalog.musa S043.a46 2 ["مُوسَىٰ"] := rfl
theorem QM003092 : Mention Catalog.firawn S043.a46 5 ["فِرْعَوْنَ"] := rfl
theorem QM003093 : Mention Catalog.firawn S043.a51 1 ["فِرْعَوْنُ"] := rfl
theorem QM003094 : Mention Catalog.misr S043.a51 9 ["مِصْرَ"] := rfl
theorem QM003095 : Mention Catalog.maryam S043.a57 4 ["مَرْيَمَ"] := rfl
theorem QM003096 : Mention Catalog.bani_israil S043.a59 8 ["لِّبَنِىٓ", "إِسْرَٰٓءِيلَ"] := rfl
theorem QM003097 : Mention Catalog.isa S043.a63 2 ["عِيسَىٰ"] := rfl
theorem QM003098 : Mention Catalog.allah S043.a63 16 ["ٱللَّهَ"] := rfl
theorem QM003099 : Mention Catalog.allah S043.a64 1 ["ٱللَّهَ"] := rfl
theorem QM003775 : Mention Catalog.jahannam S043.a74 4 ["جَهَنَّمَ"] := rfl
theorem QM003100 : Mention Catalog.malik S043.a77 1 ["يَـٰمَـٰلِكُ"] := rfl
theorem QM003101 : Mention Catalog.allah S043.a87 5 ["ٱللَّهُ"] := rfl

end Quran.Names.S043
