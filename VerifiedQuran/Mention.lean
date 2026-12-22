import VerifiedQuran.Entity

/-!
A mention: these words stand at this place in the verse, and the index files
them under this entity. The proposition is about the words only. That the
words refer to the entity is the editors' reading, recorded in
index/mentions.json with its basis, and no proof here establishes it.
-/
namespace Quran

/-- As many tokens of `verse` as `words` has, starting at token `start`,
counted from zero. -/
def wordsAt (verse : List String) (start : Nat) (words : List String) : List String :=
  (verse.drop start).take words.length

/-- `words` are the tokens of `verse` starting at token `start`. The entity is
carried so that the theorem names what the index says the words stand for. -/
def Mention (_entity : Entity) (verse : List String) (start : Nat) (words : List String) : Prop :=
  wordsAt verse start words = words

end Quran
