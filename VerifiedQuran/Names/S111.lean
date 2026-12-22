import VerifiedQuran.Text.S111
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 111, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S111
open Quran

theorem QM003628 : Mention Catalog.abu_lahab S111.a1 2 ["أَبِى", "لَهَبٍ"] := rfl

end Quran.Names.S111
