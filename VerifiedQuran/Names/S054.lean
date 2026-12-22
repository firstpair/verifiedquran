import VerifiedQuran.Text.S054
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 54, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S054
open Quran

theorem QM003285 : Mention Catalog.nuh S054.a9 4 ["نُوحٍ"] := rfl
theorem QM003286 : Mention Catalog.ad S054.a18 1 ["عَادٌ"] := rfl
theorem QM003287 : Mention Catalog.thamud S054.a23 1 ["ثَمُودُ"] := rfl
theorem QM003288 : Mention Catalog.lut S054.a33 2 ["لُوطٍۭ"] := rfl
theorem QM003289 : Mention Catalog.lut S054.a34 6 ["لُوطٍ"] := rfl
theorem QM003290 : Mention Catalog.firawn S054.a41 3 ["فِرْعَوْنَ"] := rfl

end Quran.Names.S054
