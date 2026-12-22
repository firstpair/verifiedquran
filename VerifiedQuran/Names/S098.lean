import VerifiedQuran.Text.S098
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 98, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S098
open Quran

theorem QM003621 : Mention Catalog.allah S098.a2 2 ["ٱللَّهِ"] := rfl
theorem QM003622 : Mention Catalog.allah S098.a5 4 ["ٱللَّهَ"] := rfl
theorem QM003820 : Mention Catalog.jahannam S098.a6 9 ["جَهَنَّمَ"] := rfl
theorem QM003821 : Mention Catalog.adn S098.a8 4 ["عَدْنٍ"] := rfl
theorem QM003623 : Mention Catalog.allah S098.a8 14 ["ٱللَّهُ"] := rfl

end Quran.Names.S098
