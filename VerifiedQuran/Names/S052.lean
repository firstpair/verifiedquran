import VerifiedQuran.Text.S052
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 52, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S052
open Quran

theorem QM003267 : Mention Catalog.tur S052.a1 0 ["وَٱلطُّورِ"] := rfl
theorem QM003787 : Mention Catalog.jahannam S052.a13 4 ["جَهَنَّمَ"] := rfl
theorem QM003268 : Mention Catalog.allah S052.a27 1 ["ٱللَّهُ"] := rfl
theorem QM003269 : Mention Catalog.allah S052.a43 4 ["ٱللَّهِ"] := rfl
theorem QM003270 : Mention Catalog.allah S052.a43 7 ["ٱللَّهِ"] := rfl

end Quran.Names.S052
