import VerifiedQuran.Text.S105
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 105, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S105
open Quran

theorem QM003824 : Mention Catalog.ashab_al_fil S105.a1 5 ["بِأَصْحَـٰبِ", "ٱلْفِيلِ"] := rfl

end Quran.Names.S105
