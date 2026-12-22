/-!
A named party in the text: a person, a group, a place or another proper name.
The slug is the stable key shared with index/names.json. Carrying an entity in
a theorem says the theorem is about that party. It settles nothing about who
the party was.
-/
namespace Quran

structure Entity where
  slug : String
  deriving DecidableEq, Repr

end Quran
