import VerifiedQuran.Text.S055
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 55, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S055
open Quran

theorem QM003795 : Mention Catalog.quran S055.a2 1 ["ٱلْقُرْءَانَ"] := rfl
theorem QM003796 : Mention Catalog.jahannam S055.a43 1 ["جَهَنَّمُ"] := rfl

end Quran.Names.S055
