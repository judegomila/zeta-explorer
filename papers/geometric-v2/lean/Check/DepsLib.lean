import TwinLadder
import Lean

/-!
# Dependency checker

`runCheck roots` collects, starting from the constants `roots`:

* pass A: every constant reachable through declarations of the `TwinLadder` modules (and of the
  file being checked), and every constant of grh-lean (modules `New.*`, `Lib.*`, `Statements`,
  `Main`) that such a declaration references directly;
* pass B: the full transitive closure of the constants used (through the Imports as well).

A direct reference to a grh-lean constant is a violation if the constant lies in a forbidden
module, has a forbidden name, or is a proposition (a theorem, or a proof-valued instance) that is
neither a structure field nor in the whitelist. Pass B fails if a constant of a forbidden module
occurs; forbidden names that occur only inside the proofs of the Imports are reported.
-/

open Lean Elab Command Meta

namespace TwinLadder.Check

def grhRoots : List Name := [`New, `Lib, `Statements, `Main]

/-- The Imports J1-J8 and the library facts of grh-lean that our proofs may use. -/
def whitelist : List (Name × String) := [
  (`New.Data.span_short_integralRamified_eq_top, "J1"),
  (`New.Data.indexLe_normalizedPoincare, "J2"),
  (`New.TwistedLattice.IndexLe.mono, "J2 (monotonicity of the index, remark after Def. 2.8)"),
  (`New.Data.enough_forms, "J3"),
  (`New.Data.integral_forms_long, "J4"),
  (`New.eventually_exists_data, "J5"),
  (`New.eventually_abs_primeRemainder_le, "J6"),
  (`New.exists_entireL_quadTwist_ne_zero, "J7"),
  (`New.Data.scale_inequalities, "J8a"),
  (`New.Data.le_constantBound, "J8b"),
  (`New.Data.cast_a, "J8c"),
  (`New.Data.cast_weight, "J8d"),
  (`New.Data.card_aPlaces, "J8e"),
  (`New.Data.f_eq_card_aPlaces_mul, "J8f"),
  (`New.Data.card_filter_mem_bPlaces, "J8g"),
  (`New.Data.mainAmount_nonneg, "J8h"),
  (`New.Data.normSqAt_targetLattice, "J8i"),
  (`New.lambdaKResidueClass_nonneg, "Def. 2.4 (i): 0 ≤ λ"),
  (`New.lambdaKResidueClass_le_two_mul_vonMangoldt, "Def. 2.4 (i): λ ≤ 2Λ"),
  (`New.entireL_ne_zero, "C1/C2: the entire L-function does not vanish in re s ≥ 1"),
  (`New.analyticOrderNatAt_entireL_eq_zero_iff, "C1: order of vanishing of an entire L-function"),
  (`New.integrableOn_laplace_of_abs_le, "convergence of the transform in the definition of IsPolar"),
  (`New.Data.instFiniteComplexSubtypeFormERowIndexTypeKernelParamWMemSubmodulePrincipalForms,
    "O2: the target forms have finite dimension (instance)"),
  (`New.Data.hasGap_signsY_paramW, "O2: proof argument of the finite-dimension instance"),
  (`New.quadTwist_apply, "C1: values of the twisted character"),
  (`New.quadTwist_ne_one, "C1: the twist by the Legendre symbol is not principal"),
  (`New.chiK_eq_legendreSym, "Def. 2.4: the character is the Legendre symbol"),
  (`New.analyticAt_entireL, "C1 (ii): the entire L-function is entire"),
  (`New.LSeriesHasSum_mul_vonMangoldt, "C1 (i): Dirichlet series of the logarithmic derivative"),
  (`New.tendsto_sub_mul_logDeriv_entireL_analyticOrderNatAt,
    "C1: the logarithmic derivative has simple poles, residue = order"),
  (`New.laplace_pow, "the transform of a power (elementary integral)")]

def forbiddenModules : List Name := [
  `New.Reduction.MainInequality, `New.Reduction.OneSidedBound, `New.Reduction.Zeros.Criterion,
  `Lib.Analytic.Landau, `New.Main, `Main]

/-- Declarations of imported grh-lean modules that prove steps which the paper proves by hand. -/
def forbiddenNames : List Name := [
  `New.star_inequality, `New.Data.primeRemainder_le, `New.eventually_primeRemainder_le_rpow,
  `New.eventually_primeRemainder_natCast_le, `New.grh, `New.LFunction_ne_zero_of_primeRemainder_le,
  `New.IsPolar.landau, `New.zeros_on_line, `New.zeta_zeros_on_line,
  `New.Data.totalRemainder_eq, `New.Data.sum_aPlaces_primeSum,
  `New.Data.card_aPlaces_mul_mainPrimeSum, `New.Data.sum_log_weight,
  `New.Data.sum_aPlaces_lambdaKResidueClass_mul_posPart, `New.sum_lambdaKResidueClass_mul_posPart,
  `New.lambdaKResidueClass_eq_ite, `New.primeRemainder_eq_sum, `New.primeRemainder_eq_sum_posPart,
  `New.abs_primeRemainder_sub_le, `New.primeRemainder_sub_primeRemainder_floor_le,
  `New.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero,
  `New.TwistedLattice.covolumeLe_of_normSqAt_le, `New.norm_det_formGram_le,
  `New.hadamard_det_inequality, `New.posSemidef_formGram, `New.exists_mul_exp_le,
  `New.exists_measure_laplace_eq, `New.eventuallyEq_of_eq_far_right,
  `New.isPolar_primeRemainder, `New.integral_primeRemainder, `New.LSeries_lambdaKResidueClass,
  `New.LSeries_lambdaKResidueClass_eq_add_logDerivMean, `New.ofReal_re_logDerivMean_one,
  `New.tendsto_sub_mul_logDerivMean, `New.tendsto_logDerivMean_residue,
  `New.abs_primeRemainder_exp_le, `New.abs_lambdaKSum_exp_le,
  `New.analyticAt_logDerivMean_of_one_le_re, `New.lambdaKResidueClass_le_two_mul,
  `New.sum_vonMangoldt_div_le]

/-- Modules whose theorems may not be referenced directly (the paper proves the sizes itself). -/
def forbiddenDirectModules : List Name := [`New.Reduction.Data.Sizes]

def modOf (env : Environment) (n : Name) : Option Name :=
  (env.getModuleIdxFor? n).map fun i => env.header.moduleNames[i.toNat]!

def isOurs (env : Environment) (n : Name) : Bool :=
  match modOf env n with
  | none => true
  | some m => m.getRoot == `TwinLadder

def isGrh (env : Environment) (n : Name) : Bool :=
  match modOf env n with
  | none => false
  | some m => grhRoots.contains m.getRoot

/-- Constants reachable from `roots` through constants satisfying `follow`, and the edges that
leave this set. -/
def closure (env : Environment) (roots : Array Name) (follow : Name → Bool) :
    NameSet × Array (Name × Name) := Id.run do
  let mut seen : NameSet := {}
  let mut stack := roots
  let mut edges : Array (Name × Name) := #[]
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if seen.contains n then continue
    seen := seen.insert n
    match env.find? n with
    | none => pure ()
    | some ci =>
      for u in ci.getUsedConstantsAsSet.toList do
        if follow u then
          if !seen.contains u then stack := stack.push u
        else edges := edges.push (n, u)
  return (seen, edges)

structure Result where
  violations : Array String := #[]
  lines : Array String := #[]

def Result.viol (r : Result) (s : String) : Result := { r with violations := r.violations.push s }

def Result.line (r : Result) (s : String) : Result := { r with lines := r.lines.push s }

/-- Instances of proposition-valued classes that are needed to write the statements
(`primeRemainder P.d P.q₀` needs `NeZero P.q₀`; `primeRemainder d q₀` for `d : Nat.Primes` needs
`Fact (d : ℕ).Prime`). -/
def statementInstances : List Name := [`New.Parameters.instNeZeroNatQ₀, `New.instFactPrimeValNat_lib]

/-- The last component of the name, as a string. -/
def lastStr (n : Name) : String :=
  match n with
  | .str _ s => s
  | _ => ""

/-- `D.eq_1`, `D.eq_def`: the unfolding equation of the definition `D`; `D.congr_simp`: its
automatically generated congruence lemma (equal arguments give equal values). -/
def isUnfoldingEq (env : Environment) (n : Name) : Bool :=
  let s := lastStr n
  (s.startsWith "eq_" || s == "congr_simp") && (match env.find? n.getPrefix with
    | some (.defnInfo _) => true
    | _ => false)

/-- `D._proof_k`: a proof term that is part of the definition `D`. -/
def isProofInDef (env : Environment) (n : Name) : Bool :=
  (lastStr n).startsWith "_proof_" && (match env.find? n.getPrefix with
    | some (.defnInfo _) => true
    | some (.inductInfo _) => true
    | _ => false)

/-- The statement closure: the propositions of grh-lean that occur in the statements of the
whitelisted Imports or inside the definitions of the grh-lean objects used (definitions are
unfolded, proofs are not entered). -/
def statementProps (env : Environment) (seeds : Array Name) :
    CommandElabM NameSet := do
  let mut seen : NameSet := {}
  let mut props : NameSet := {}
  let mut stack := seeds
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if seen.contains n then continue
    seen := seen.insert n
    unless isGrh env n do continue
    let some ci := env.find? n | continue
    let isProp ← liftTermElabM <| Meta.isProp ci.type
    if isProp then
      props := props.insert n
    else
      for u in ci.getUsedConstantsAsSet.toList do
        unless seen.contains u do stack := stack.push u
  return props

def runCheck (roots : Array Name) : CommandElabM Result := do
  let env ← getEnv
  let mut res : Result := {}
  -- Forbidden modules must not be imported at all.
  for m in forbiddenModules do
    if env.header.moduleNames.contains m then
      res := res.viol s!"forbidden module imported: {m}"
  for r in roots do
    unless env.contains r do
      res := res.viol s!"unknown root: {r}"
  -- Pass A.
  let (ours, edges) := closure env roots (isOurs env)
  let mut direct : NameSet := {}
  let mut usedBy : NameMap Name := {}
  for (n, u) in edges do
    if isGrh env u then
      unless direct.contains u do
        direct := direct.insert u
        usedBy := usedBy.insert u n
  -- Split the direct references into data and propositions.
  let mut data : Array Name := #[]
  let mut propsDirect : Array Name := #[]
  for u in direct.toList do
    let some ci := env.find? u | continue
    let isProp ← liftTermElabM <| Meta.isProp ci.type
    if isProp then propsDirect := propsDirect.push u else data := data.push u
  -- Statement closure: seeds are the constants in the types of the whitelisted Imports and the
  -- data definitions referenced directly.
  let mut seeds : Array Name := data
  for (w, _) in whitelist do
    if let some ci := env.find? w then
      seeds := seeds ++ ci.type.getUsedConstantsAsSet.toList.toArray
  let stmt ← statementProps env seeds
  let mut fields : Array Name := #[]
  let mut thms : Array Name := #[]
  let mut eqs : Array Name := #[]
  let mut inDefs : Array Name := #[]
  let mut stmtLevel : Array Name := #[]
  for u in propsDirect do
    let m := (modOf env u).getD .anonymous
    let user := (usedBy.find? u).getD .anonymous
    if forbiddenModules.contains m then
      res := res.viol s!"direct use of {u} (forbidden module {m}) by {user}"
    if forbiddenNames.contains u then
      res := res.viol s!"direct use of forbidden declaration {u} by {user}"
    else if (whitelist.map (·.1)).contains u then
      thms := thms.push u
    else if env.isProjectionFn u then
      fields := fields.push u
    else if isUnfoldingEq env u then
      eqs := eqs.push u
    else if isProofInDef env u then
      inDefs := inDefs.push u
    else if forbiddenDirectModules.contains m then
      res := res.viol s!"direct use of {u} (module {m}, not allowed) by {user}"
    else if statementInstances.contains u || stmt.contains u then
      stmtLevel := stmtLevel.push u
    else
      res := res.viol s!"direct use of grh-lean theorem {u} (module {m}) not in the whitelist, by {user}"
  for u in data do
    let m := (modOf env u).getD .anonymous
    if forbiddenModules.contains m then
      res := res.viol s!"direct use of {u} (forbidden module {m})"
  let sortNames (a : Array Name) : Array Name := a.qsort fun x y => x.toString < y.toString
  let join (a : Array Name) : String := ", ".intercalate ((sortNames a).toList.map toString)
  res := res.line s!"PASS A: {ours.size} constants of our development reachable from the roots"
  res := res.line s!"PASS A: grh-lean theorems referenced directly, all in the whitelist ({thms.size}):"
  for t in sortNames thms do
    let tag := ((whitelist.find? (·.1 == t)).map (·.2)).getD "?"
    res := res.line s!"  {t}  [{tag}]"
  res := res.line s!"PASS A: structure fields with proof values ({fields.size}): {join fields}"
  res := res.line s!"PASS A: unfolding equations and congruence lemmas of definitions ({eqs.size}): {join eqs}"
  res := res.line s!"PASS A: proof terms inside definitions ({inDefs.size}): {join inDefs}"
  res := res.line s!"PASS A: instances and proof arguments that occur in the statements of the Imports or in the definitions of their objects ({stmtLevel.size}): {join stmtLevel}"
  res := res.line s!"PASS A: grh-lean definitions (data) referenced directly ({data.size}): {join data}"
  -- Pass B.
  let (all, _) := closure env roots (fun _ => true)
  let mut nGrh := 0
  let mut insideImports : Array Name := #[]
  for n in all.toList do
    if isGrh env n then nGrh := nGrh + 1
    let m := (modOf env n).getD .anonymous
    if forbiddenModules.contains m then
      res := res.viol s!"transitive use of {n} (forbidden module {m})"
    if forbiddenNames.contains n then insideImports := insideImports.push n
  res := res.line s!"PASS B: transitive closure has {all.size} constants, {nGrh} of them from grh-lean"
  res := res.line s!"PASS B: forbidden names that occur in the closure, inside proofs of the Imports only ({insideImports.size}): {join insideImports}"
  return res

/-- `#check_deps a b c` runs the check on the roots and fails on a violation.
`#check_deps_fails a` succeeds only if the check finds a violation. -/
syntax (name := checkDeps) "#check_deps " ident+ : command
syntax (name := checkDepsFails) "#check_deps_fails " ident+ : command

@[command_elab checkDeps] def elabCheckDeps : CommandElab := fun stx => do
  let roots := stx[1].getArgs.map (·.getId)
  let res ← runCheck roots
  for l in res.lines do logInfo l
  if res.violations.isEmpty then
    logInfo "CHECK-DEPS: OK, no forbidden dependency"
  else
    for v in res.violations do logError s!"FORBIDDEN: {v}"
    throwError "CHECK-DEPS: FAILED with {res.violations.size} violation(s)"

@[command_elab checkDepsFails] def elabCheckDepsFails : CommandElab := fun stx => do
  let roots := stx[1].getArgs.map (·.getId)
  let res ← runCheck roots
  if res.violations.isEmpty then
    throwError "CHECK-DEPS-NEGATIVE: FAILED, the checker did not detect a forbidden use"
  else
    for v in res.violations do logInfo s!"detected as expected: {v}"
    logInfo "CHECK-DEPS-NEGATIVE: OK, the checker detects the forbidden use"

end TwinLadder.Check
