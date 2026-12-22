import VerifiedQuran.Text.S015
import VerifiedQuran.Catalog
import VerifiedQuran.Mention

/-! Mentions of named entities in surah 15, one theorem per row of index/mentions.json.
Written by scripts/build_name_proofs.py. Words are copied from the witness. -/
namespace Quran.Names.S015
open Quran

theorem QM003693 : Mention Catalog.quran S015.a1 5 ["وَقُرْءَانٍ"] := rfl
theorem QM001955 : Mention Catalog.iblis S015.a31 1 ["إِبْلِيسَ"] := rfl
theorem QM001956 : Mention Catalog.iblis S015.a32 1 ["يَـٰٓإِبْلِيسُ"] := rfl
theorem QM003694 : Mention Catalog.jahannam S015.a43 1 ["جَهَنَّمَ"] := rfl
theorem QM001957 : Mention Catalog.ibrahim S015.a51 3 ["إِبْرَٰهِيمَ"] := rfl
theorem QM001958 : Mention Catalog.lut S015.a59 2 ["لُوطٍ"] := rfl
theorem QM001959 : Mention Catalog.lut S015.a61 3 ["لُوطٍ"] := rfl
theorem QM001960 : Mention Catalog.allah S015.a69 1 ["ٱللَّهَ"] := rfl
theorem QM001961 : Mention Catalog.ayka S015.a78 3 ["ٱلْأَيْكَةِ"] := rfl
theorem QM001962 : Mention Catalog.hijr S015.a80 3 ["ٱلْحِجْرِ"] := rfl
theorem QM003695 : Mention Catalog.quran S015.a87 5 ["وَٱلْقُرْءَانَ"] := rfl
theorem QM003696 : Mention Catalog.quran S015.a91 2 ["ٱلْقُرْءَانَ"] := rfl
theorem QM001963 : Mention Catalog.allah S015.a96 3 ["ٱللَّهِ"] := rfl

end Quran.Names.S015
