import VerifiedQuran.Text.S036
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 36, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S036
open Quran

theorem QM003752 : Mention Catalog.quran S036.a2 0 ["وَٱلْقُرْءَانِ"] := rfl
theorem QM002842 : Mention Catalog.allah S036.a47 6 ["ٱللَّهُ"] := rfl
theorem QM002843 : Mention Catalog.allah S036.a47 16 ["ٱللَّهُ"] := rfl
theorem QM002844 : Mention Catalog.adam S036.a60 5 ["ءَادَمَ"] := rfl
theorem QM003753 : Mention Catalog.jahannam S036.a63 1 ["جَهَنَّمُ"] := rfl
theorem QM003754 : Mention Catalog.quran S036.a69 11 ["وَقُرْءَانٌ"] := rfl
theorem QM002845 : Mention Catalog.allah S036.a74 3 ["ٱللَّهِ"] := rfl

end Quran.Names.S036
