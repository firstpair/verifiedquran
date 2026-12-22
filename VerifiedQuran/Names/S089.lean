import VerifiedQuran.Text.S089
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 89, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S089
open Quran

theorem QM003610 : Mention Catalog.ad S089.a6 5 ["بِعَادٍ"] := rfl
theorem QM003611 : Mention Catalog.iram S089.a7 0 ["إِرَمَ"] := rfl
theorem QM003612 : Mention Catalog.thamud S089.a9 0 ["وَثَمُودَ"] := rfl
theorem QM003613 : Mention Catalog.firawn S089.a10 0 ["وَفِرْعَوْنَ"] := rfl
theorem QM003819 : Mention Catalog.jahannam S089.a23 2 ["بِجَهَنَّمَ"] := rfl

end Quran.Names.S089
