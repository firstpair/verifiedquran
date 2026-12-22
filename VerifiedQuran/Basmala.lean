import VerifiedQuran.Text

/-!
Where the invocation stands in the Tanzil Uthmani witness.

It is the first numbered verse of surah 1. Before 112 other surahs it is printed
outside the numbering, and before surah 9 it is absent. In 27:30 the same four
words close a verse, as the opening of a letter. Two of the 112 printings, before
surahs 95 and 97, carry a doubling mark on the first letter, so the witness has
two spellings. These are facts about this witness. Other countings number the
invocation differently.
-/
namespace Quran.Basmala

/-- The four words as most openings print them. -/
def formula : List String := ["بِسْمِ", "ٱللَّهِ", "ٱلرَّحْمَـٰنِ", "ٱلرَّحِيمِ"]

/-- The spelling before surahs 95 and 97, with a doubling mark on the first letter. -/
def joined : List String := ["بِّسْمِ", "ٱللَّهِ", "ٱلرَّحْمَـٰنِ", "ٱلرَّحِيمِ"]

/-- In surah 1 the formula is verse 1 itself and nothing is printed before it. -/
theorem numbered_in_the_opening : S001.ayahs[0]? = some formula ∧ S001.invocation = none :=
  ⟨rfl, rfl⟩

/-- Surah 9 has no invocation, and its first verse begins with another word. -/
theorem absent_before_surah_9 : S009.invocation = none ∧ S009.a1.take 1 = ["بَرَآءَةٌ"] :=
  ⟨rfl, rfl⟩

/-- Surah 2 shows the usual case: printed before verse 1 and left out of the count. -/
theorem unnumbered_before_surah_2 :
    S002.invocation = some formula ∧ S002.a1 = ["الٓمٓ"] :=
  ⟨rfl, rfl⟩

/-- 27:30 ends with the formula, after four words that introduce the letter. -/
theorem inside_27_30 : S027.a30.drop 4 = formula ∧ S027.a30.length = 8 :=
  ⟨rfl, rfl⟩

/-- Before surahs 95 and 97 the first word is spelled with the doubling mark. -/
theorem joined_before_95_and_97 :
    S095.invocation = some joined ∧ S097.invocation = some joined ∧ S096.invocation = some formula :=
  ⟨rfl, rfl, rfl⟩

/-- The two spellings differ, so a search for one string alone misses two openings. -/
theorem two_spellings : formula ≠ joined := by decide

end Quran.Basmala
