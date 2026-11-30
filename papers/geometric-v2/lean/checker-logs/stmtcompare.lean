import Lean
open Lean

/-! Statement comparison (a stand-in written for this report; it is NOT the tool Comparator).
For each of the five theorem names it checks, between a challenge module (statements with `sorry`)
and a solution module:
* the solution constant is a theorem; universe parameters and type are structurally equal;
* every constant reachable from the challenge statement (through types, definition values,
  constructors, recursor rules; not through proofs of theorems) is identical in the solution
  environment;
* the axioms reachable from the solution theorem (through types and values) are among
  propext, Quot.sound, Classical.choice.
It does not re-check proofs; that is done by the kernel replay and the export checkers. -/

def theoremNames : Array String := #["riemannHypothesis", "riemannZeta_eq_zero_re",
  "LFunction_ne_zero_of_half_lt_re", "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"]

def permitted : Array Name := #[`propext, `Quot.sound, `Classical.choice]

def kindOf : ConstantInfo → String
  | .axiomInfo _ => "axiom" | .defnInfo _ => "def" | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot" | .inductInfo _ => "inductive"
  | .ctorInfo _ => "constructor" | .recInfo _ => "recursor"

def sameConst (a b : ConstantInfo) : Bool :=
  kindOf a == kindOf b && a.levelParams == b.levelParams && a.type == b.type &&
  match a, b with
  | .defnInfo x, .defnInfo y => x.value == y.value && x.safety == y.safety
  | .opaqueInfo x, .opaqueInfo y => x.value == y.value && x.isUnsafe == y.isUnsafe
  | .inductInfo x, .inductInfo y => x.ctors == y.ctors && x.numParams == y.numParams &&
      x.numIndices == y.numIndices && x.all == y.all && x.isUnsafe == y.isUnsafe
  | .ctorInfo x, .ctorInfo y => x.induct == y.induct && x.cidx == y.cidx &&
      x.numParams == y.numParams && x.numFields == y.numFields
  | .recInfo x, .recInfo y => x.all == y.all && x.k == y.k &&
      x.rules.map (·.rhs) == y.rules.map (·.rhs) && x.rules.map (·.ctor) == y.rules.map (·.ctor)
  | _, _ => true

/-- Constants reachable from `roots`. `proofs = false`: do not enter proofs of theorems. -/
def closure (env : Kernel.Environment) (roots : Array Name) (proofs : Bool) : NameSet := Id.run do
  let mut seen : NameSet := {}
  let mut stack := roots
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if seen.contains n then continue
    seen := seen.insert n
    if let some ci := env.find? n then
      let ds := match ci with
        | .thmInfo v => if proofs then ci.getUsedConstantsAsSet else v.type.getUsedConstantsAsSet
        | _ => ci.getUsedConstantsAsSet
      for d in ds do
        unless seen.contains d do stack := stack.push d
  return seen

unsafe def main (args : List String) : IO UInt32 := do
  let [chal, sol, pfx] := args |
    IO.eprintln "usage: stmtcompare CHALLENGE_MODULE SOLUTION_MODULE NAMESPACE|-"; return 3
  initSearchPath (← findSysroot)
  let envC ← importModules #[{module := chal.toName}] {} 0
  let envS ← importModules #[{module := sol.toName}] {} 0
  let kC := envC.toKernelEnv
  let kS := envS.toKernelEnv
  let mut ok := true
  for t in theoremNames do
    let n : Name := if pfx == "-" then t.toName else (pfx ++ "." ++ t).toName
    let some cC := kC.find? n | do IO.println s!"FAIL {n}: not in challenge module {chal}"; ok := false
    let some cS := kS.find? n | do IO.println s!"FAIL {n}: not in solution module {sol}"; ok := false
    unless kindOf cS == "theorem" do
      IO.println s!"FAIL {n}: solution constant is a {kindOf cS}, not a theorem"; ok := false
    unless cC.levelParams == cS.levelParams do
      IO.println s!"FAIL {n}: universe parameters differ"; ok := false
    if cC.type == cS.type then
      IO.println s!"OK   {n}: type in {sol} structurally equal to type in {chal}"
    else
      IO.println s!"FAIL {n}: types differ"; ok := false
    let stmt := closure kC (cC.type.getUsedConstantsAsSet.toArray) false
    let mut bad := 0
    for c in stmt do
      match kC.find? c, kS.find? c with
      | some a, some b => unless sameConst a b do
          bad := bad + 1; IO.println s!"FAIL {n}: constant {c} of the statement differs between the modules"
      | _, _ => bad := bad + 1; IO.println s!"FAIL {n}: constant {c} of the statement missing in a module"
    if bad == 0 then
      IO.println s!"OK   {n}: {stmt.size} constants reachable from the statement, all identical in both modules"
    else ok := false
    let all := closure kS #[n] true
    let mut axs : Array Name := #[]
    for c in all do
      if let some (.axiomInfo _) := kS.find? c then axs := axs.push c
    axs := axs.qsort Name.lt
    let extra := axs.filter (!permitted.contains ·)
    IO.println s!"{if extra.isEmpty then "OK  " else "FAIL"} {n}: {all.size} constants reachable in {sol} (types and values); axioms {axs}"
    unless extra.isEmpty do ok := false
    let allC := closure kC #[n] true
    let mut axsC : Array Name := #[]
    for c in allC do
      if let some (.axiomInfo _) := kC.find? c then axsC := axsC.push c
    IO.println s!"INFO {n}: axioms of the challenge constant {axsC.qsort Name.lt}"
  if ok then IO.println s!"STMTCOMPARE ACCEPT: {sol} against {chal} (namespace {pfx})"; return 0
  else IO.println s!"STMTCOMPARE REJECT: {sol} against {chal} (namespace {pfx})"; return 1
