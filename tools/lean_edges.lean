import Lean
open Lean
unsafe def main (args : List String) : IO Unit := do
  initSearchPath (← findSysroot) 
  let sp ← searchPathRef.get
  searchPathRef.set (sp ++ ((args.drop 2).map System.FilePath.mk))
  let mods := (args[0]!.splitOn ",").map String.toName
  let env ← importModules (mods.map ({module := ·})).toArray {} (trustLevel := 1024) (loadExts := false)
  let out ← IO.FS.Handle.mk args[1]! .write
  let names := env.header.moduleNames
  let mut n := 0
  for (c, ci) in env.constants.map₁.toList do
    let some i := env.getModuleIdxFor? c | continue
    let m := names[i.toNat]!
    if (`Mathlib).isPrefixOf m || !((`GaussianModel).isPrefixOf m || (`GLNX).isPrefixOf m) then continue
    let ty := ci.type.getUsedConstants
    let mut v := match ci.value? (allowOpaque := true) with | some e => e.getUsedConstants | none => #[]
    match ci with
    | .inductInfo x => v := v ++ x.ctors.toArray
    | .ctorInfo x => v := v.push x.induct
    | .recInfo x => v := v ++ x.all.toArray
    | _ => pure ()
    let k := match ci with | .thmInfo _ => "T" | .defnInfo _ => "D" | .axiomInfo _ => "A" | .inductInfo _ => "I" | .ctorInfo _ => "C" | .recInfo _ => "R" | .opaqueInfo _ => "O" | .quotInfo _ => "Q"
    out.putStrLn s!"{c}\t{m}\t{k}\t{" ".intercalate (ty.toList.map toString)}\t{" ".intercalate (v.toList.map toString)}"
    n := n + 1
  IO.println s!"{n} constants"
