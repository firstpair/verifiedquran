import Lean
import VerifiedQuran

/-!
Read one fully qualified name per line and report each theorem from the freshly
built import root. Names are resolved in the environment, never by reading
proof text. Only the three ordinary foundations of Lean proofs are allowed.
A last line lists every theorem of the library, so the caller can find any
that the registers leave out.
-/

open Lean

run_cmd Lean.Elab.Command.liftTermElabM do
  let some file ← IO.getEnv "VERIFIED_QURAN_NAMES"
    | throwError "run via scripts/export.py"
  for line in ← IO.FS.lines file do
    let name := line.trimAscii.toString.toName
    let .thmInfo info ← getConstInfo name
      | throwError "{name} is not a theorem"
    let some mod ← findModuleOf? name
      | throwError "missing module for {name}"
    unless (`VerifiedQuran).isPrefixOf mod do
      throwError "{name} is external to VerifiedQuran"
    let deps ← collectAxioms name
    for dep in deps do
      unless #[``propext, ``Quot.sound, ``Classical.choice].contains dep do
        throwError "{name} depends on {dep}"
    let some decl ← findDeclarationRanges? name
      | throwError "missing source range for {name}"
    -- Inspect the kernel type itself, independent of editorial links and pretty printing.
    let mut direct : Array String := #[]
    for c in info.type.getUsedConstants do
      if (`Quran.Catalog).isPrefixOf c then
        if let .defnInfo d ← getConstInfo c then
          if d.type.isConstOf ``Quran.Entity then
            if let some (Lean.Expr.lit (Lean.Literal.strVal slug)) := (d.value.getAppArgs[0]? : Option Expr) then
              direct := direct.push slug
    let r := decl.range
    IO.println (Json.mkObj [
      ("theorem", toJson name.toString),
      ("module", toJson mod.toString),
      ("direct", toJson direct),
      ("axioms", toJson (deps.map (·.toString))),
      ("start", toJson [r.pos.line, r.pos.column]),
      ("end", toJson [r.endPos.line, r.endPos.column])
    ]).compress
  let env ← getEnv
  let mut all : Array String := #[]
  for (name, info) in env.constants.toList do
    if let .thmInfo _ := info then
      -- Lean derives a few theorems for each structure, named under its constructor.
      let derived := match env.find? name.getPrefix with
        | some (.ctorInfo _) => true
        | _ => false
      if !name.isInternal && !derived then
        if let some idx := env.getModuleIdxFor? name then
          if (`VerifiedQuran).isPrefixOf env.header.moduleNames[idx.toNat]! then
            all := all.push name.toString
  IO.println (Json.mkObj [("all", toJson all)]).compress
