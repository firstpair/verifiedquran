import VerifiedQuran.Text.S104
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 104, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S104
open Quran

theorem QM003624 : Mention Catalog.allah S104.a6 1 ["ٱللَّهِ"] := rfl

end Quran.Names.S104
