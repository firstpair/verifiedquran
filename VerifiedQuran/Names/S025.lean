import VerifiedQuran.Text.S025
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 25, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S025
open Quran

theorem QM002402 : Mention Catalog.allah S025.a17 6 ["ٱللَّهِ"] := rfl
theorem QM003734 : Mention Catalog.quran S025.a30 7 ["ٱلْقُرْءَانَ"] := rfl
theorem QM003735 : Mention Catalog.quran S025.a32 6 ["ٱلْقُرْءَانُ"] := rfl
theorem QM003736 : Mention Catalog.jahannam S025.a34 5 ["جَهَنَّمَ"] := rfl
theorem QM002403 : Mention Catalog.musa S025.a35 2 ["مُوسَى"] := rfl
theorem QM002404 : Mention Catalog.harun S025.a35 7 ["هَـٰرُونَ"] := rfl
theorem QM002405 : Mention Catalog.nuh S025.a37 1 ["نُوحٍ"] := rfl
theorem QM002406 : Mention Catalog.ad S025.a38 0 ["وَعَادًا"] := rfl
theorem QM002407 : Mention Catalog.thamud S025.a38 1 ["وَثَمُودَا۟"] := rfl
theorem QM002408 : Mention Catalog.rass S025.a38 3 ["ٱلرَّسِّ"] := rfl
theorem QM002409 : Mention Catalog.allah S025.a41 9 ["ٱللَّهُ"] := rfl
theorem QM002410 : Mention Catalog.allah S025.a55 3 ["ٱللَّهِ"] := rfl
theorem QM003737 : Mention Catalog.jahannam S025.a65 6 ["جَهَنَّمَ"] := rfl
theorem QM002411 : Mention Catalog.allah S025.a68 4 ["ٱللَّهِ"] := rfl
theorem QM002412 : Mention Catalog.allah S025.a68 12 ["ٱللَّهُ"] := rfl
theorem QM002413 : Mention Catalog.allah S025.a70 9 ["ٱللَّهُ"] := rfl
theorem QM002414 : Mention Catalog.allah S025.a70 14 ["ٱللَّهُ"] := rfl
theorem QM002415 : Mention Catalog.allah S025.a71 7 ["ٱللَّهِ"] := rfl

end Quran.Names.S025
