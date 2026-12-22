import VerifiedQuran.Text.S085
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 85, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S085
open Quran

theorem QM003600 : Mention Catalog.ukhdud S085.a4 2 ["ٱلْأُخْدُودِ"] := rfl
theorem QM003601 : Mention Catalog.allah S085.a8 6 ["بِٱللَّهِ"] := rfl
theorem QM003602 : Mention Catalog.allah S085.a9 6 ["وَٱللَّهُ"] := rfl
theorem QM003817 : Mention Catalog.jahannam S085.a10 10 ["جَهَنَّمَ"] := rfl
theorem QM003603 : Mention Catalog.firawn S085.a18 0 ["فِرْعَوْنَ"] := rfl
theorem QM003604 : Mention Catalog.thamud S085.a18 1 ["وَثَمُودَ"] := rfl
theorem QM003605 : Mention Catalog.allah S085.a20 0 ["وَٱللَّهُ"] := rfl
theorem QM003818 : Mention Catalog.quran S085.a21 2 ["قُرْءَانٌ"] := rfl

end Quran.Names.S085
