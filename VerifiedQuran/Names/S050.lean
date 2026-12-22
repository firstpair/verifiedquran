import VerifiedQuran.Text.S050
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 50, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S050
open Quran

theorem QM003783 : Mention Catalog.quran S050.a1 2 ["وَٱلْقُرْءَانِ"] := rfl
theorem QM003249 : Mention Catalog.nuh S050.a12 3 ["نُوحٍ"] := rfl
theorem QM003250 : Mention Catalog.rass S050.a12 5 ["ٱلرَّسِّ"] := rfl
theorem QM003251 : Mention Catalog.thamud S050.a12 6 ["وَثَمُودُ"] := rfl
theorem QM003252 : Mention Catalog.ad S050.a13 0 ["وَعَادٌ"] := rfl
theorem QM003253 : Mention Catalog.firawn S050.a13 1 ["وَفِرْعَوْنُ"] := rfl
theorem QM003254 : Mention Catalog.lut S050.a13 3 ["لُوطٍ"] := rfl
theorem QM003255 : Mention Catalog.ayka S050.a14 1 ["ٱلْأَيْكَةِ"] := rfl
theorem QM003256 : Mention Catalog.tubba S050.a14 3 ["تُبَّعٍ"] := rfl
theorem QM003784 : Mention Catalog.jahannam S050.a24 2 ["جَهَنَّمَ"] := rfl
theorem QM003257 : Mention Catalog.allah S050.a26 3 ["ٱللَّهِ"] := rfl
theorem QM003785 : Mention Catalog.jahannam S050.a30 2 ["لِجَهَنَّمَ"] := rfl
theorem QM003786 : Mention Catalog.quran S050.a45 11 ["بِٱلْقُرْءَانِ"] := rfl

end Quran.Names.S050
