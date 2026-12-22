import VerifiedQuran.Text.S106
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 106, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S106
open Quran

theorem QM003625 : Mention Catalog.quraysh S106.a1 1 ["قُرَيْشٍ"] := rfl

end Quran.Names.S106
