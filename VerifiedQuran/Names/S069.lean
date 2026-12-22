import VerifiedQuran.Text.S069
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 69, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S069
open Quran

theorem QM003544 : Mention Catalog.thamud S069.a4 1 ["ثَمُودُ"] := rfl
theorem QM003545 : Mention Catalog.ad S069.a4 2 ["وَعَادٌۢ"] := rfl
theorem QM003546 : Mention Catalog.thamud S069.a5 1 ["ثَمُودُ"] := rfl
theorem QM003547 : Mention Catalog.ad S069.a6 1 ["عَادٌ"] := rfl
theorem QM003548 : Mention Catalog.firawn S069.a9 1 ["فِرْعَوْنُ"] := rfl
theorem QM003804 : Mention Catalog.mutafikat S069.a9 4 ["وَٱلْمُؤْتَفِكَـٰتُ"] := rfl
theorem QM003549 : Mention Catalog.allah S069.a33 4 ["بِٱللَّهِ"] := rfl

end Quran.Names.S069
