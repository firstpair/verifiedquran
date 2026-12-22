import VerifiedQuran.Catalog
import VerifiedQuran.Text.S012

/-!
12:4. The narrator says that Yusuf told his father of a vision: eleven stars, the
sun and the moon, seen bowing to him.

The verse fixes that the words were said and who said them. It names the speaker.
It calls the addressee "his father" and gives no name. Two further steps are
premises, not wording. That Yusuf had the vision needs his words to match his
experience. That the bodies bowed outside the vision needs visions to show what
takes place. A model can keep the report and drop either step. Nothing here says
which model is the true one.
-/
namespace Quran.JosephVision
open Catalog

/-- One way things could stand. 12:4 itself settles only `told`. -/
structure Account where
  /-- The speaker said the reported words to the addressee. -/
  told : Entity → Entity → Prop
  /-- The speaker had the vision he describes. -/
  saw : Entity → Prop
  /-- What the vision shows took place outside it. -/
  occurred : Entity → Prop

/-- MODELING. The speaker's words match his experience. -/
def Sincere (m : Account) (speaker addressee : Entity) : Prop :=
  m.told speaker addressee → m.saw speaker

/-- MODELING. What this speaker sees in a vision takes place. -/
def Veridical (m : Account) (speaker : Entity) : Prop :=
  m.saw speaker → m.occurred speaker

/-- The words were said and no vision was had. -/
def wordsOnly : Account := ⟨fun _ _ => True, fun _ => False, fun _ => False⟩

/-- The words were said, the vision was had and nothing took place outside it. -/
def visionOnly : Account := ⟨fun _ _ => True, fun _ => True, fun _ => False⟩

/-- The bodies named in the report. -/
abbrev stars : Nat := 11
abbrev bodies : Nat := stars + 1 + 1

/-- The verse names the speaker, and a sincere report gives the vision. -/
theorem vision_from_a_sincere_report :
    (S012.a4.drop 1).take 3 = ["قَالَ", "يُوسُفُ", "لِأَبِيهِ"] ∧
    ∀ (m : Account) (father : Entity),
      m.told yusuf father → Sincere m yusuf father → m.saw yusuf :=
  ⟨rfl, fun _ _ said sincere => sincere said⟩

/-- With both premises the reported scene took place. Each premise is used once. -/
theorem event_from_both_premises (m : Account) (father : Entity)
    (said : m.told yusuf father) (sincere : Sincere m yusuf father)
    (veridical : Veridical m yusuf) : m.occurred yusuf :=
  veridical (sincere said)

/-- Boundary case. The report can hold while the vision does not, so sincerity is a real premise. -/
theorem report_does_not_give_the_vision (father : Entity) :
    wordsOnly.told yusuf father ∧ ¬ wordsOnly.saw yusuf ∧ ¬ Sincere wordsOnly yusuf father :=
  ⟨trivial, fun h => h, fun h => h trivial⟩

/-- Boundary case. A sincere report of a real vision still leaves the outside event open. -/
theorem vision_does_not_give_the_event (father : Entity) :
    visionOnly.told yusuf father ∧ Sincere visionOnly yusuf father ∧
    visionOnly.saw yusuf ∧ ¬ visionOnly.occurred yusuf ∧ ¬ Veridical visionOnly yusuf :=
  ⟨trivial, fun _ => trivial, trivial, fun h => h, fun h => h trivial⟩

/-- Eleven stars, the sun and the moon make thirteen bodies, each seen bowing. -/
theorem thirteen_bodies :
    (S012.a4.drop 7).take 5 = ["أَحَدَ", "عَشَرَ", "كَوْكَبًا", "وَٱلشَّمْسَ", "وَٱلْقَمَرَ"] ∧
    bodies = 13 ∧ stars < bodies :=
  ⟨rfl, rfl, by decide⟩

/-- The father is unnamed in 12:4. The name Yaqub first appears in 12:6, in the reply. -/
theorem father_unnamed_in_this_verse :
    "يَعْقُوبَ" ∉ S012.a4 ∧ (S012.a6.drop 11).take 2 = ["ءَالِ", "يَعْقُوبَ"] :=
  ⟨by decide, rfl⟩

end Quran.JosephVision
