# TwinLadder: Lean 4 formalisation of "The twin ladder" (geometric-v2)

Licence: the files of this package are under the MIT licence, by the policy of this repository for Lean sources
(`LICENSES.md` at the root). The package depends on grh-lean (Copyright 2026 Anthropic, PBC; Apache License 2.0),
which is not included; its `LICENSE`, `NOTICE` and `ATTRIBUTION.md` are in `third-party/grh-lean/`.

Lean v4.35.0, Mathlib at the revision pinned by grh-lean (commit 72fead10 of grh-lean, readable
edition). Package `TwinLadder`. This directory is the copy of record; it is compiled on the build
machine in `~/rh-push/grh-build/work/twin`, beside the compiled grh-lean. Nothing here is
committed to git by the formalisation run.

## What is proved

From the Imports J1-J8 of grh-lean (as Lean theorems, not re-proved) and classical facts C1-C4,
the paper's own steps are proved in Lean, with no `sorry`, no new axiom and no `native_decide`:

| Paper | File | Declaration |
|---|---|---|
| Def. 2.1, Lemma 2.2, eq. (2.1), Cor. 2.5 | `TwinLadder/Ladder.lean` | `ramp`, `response`, `ramp_identity`, `centredResponse`, `response_log_eq`, `centredResponse_eq`, `ramp_form` |
| Lemma 2.6 (ii), Lemma 2.9 | `TwinLadder/Gram.lean` | `hadamard`, `covolumeLe_of_normSqAt_le'` |
| Def. 2.7, Cor. 2.8 | `TwinLadder/TwoRail.lean` | `railTransform`, `bridge`, `rail_gram_det_nonneg` |
| Prop. 4.1 | `TwinLadder/Sizes.lean` | `Sizes.*` |
| Prop. 4.2 | `TwinLadder/MainInequality.lean` | `main_inequality` |
| Prop. 4.3 | `TwinLadder/Remainder.lean` | `totalRemainder_eq'` |
| Prop. 4.4, Lemma 4.5, Thm 4.6 | `TwinLadder/OneSided.lean` | `one_datum`, `floor_step`, `one_sided_bound` |
| Lemma 5.1 | `TwinLadder/Transform.lean` | `isPolar_centredResponse` |
| Thm 5.2 | `TwinLadder/TwoRail.lean`, `TwoRailPolar.lean` | `two_rail` (measure form), `two_rail_function` (the paper's formulation), `IsPolar.two_rail` (type of `New.IsPolar.landau`) |
| Thm 5.3 | `TwinLadder/Criterion.lean` | `criterion` |
| Thm R, Cor. 5.4, 5.5 | `TwinLadder/Final.lean` | `theorem_R`, `zeros_on_line`, `zeta_zeros_on_line` |

Final theorems (`TwinLadder/Final.lean`), with the types of grh-lean's `src/Statements.lean`:

```
theorem TwinLadder.riemannHypothesis : RiemannHypothesis                      -- Mathlib's statement
theorem TwinLadder.riemannZeta_eq_zero_re : RiemannZetaZerosOnLine
theorem TwinLadder.LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf
theorem TwinLadder.LFunction_eq_zero_re : DirichletLZerosOnLine
theorem TwinLadder.LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine
```

These are theorems of Lean because J1-J8 are theorems of grh-lean. The development is a
reduction to those Imports: it re-proves the top layer and does not check the 477 000 lines
below it in any new way.

## What is imported

The complete list is printed by the dependency check (below). In short: J1-J8 (17 declarations);
the finite-dimension instance of the target forms (O2); `IndexLe.mono`; `0 ≤ λ ≤ 2Λ`; classical
facts about the entire L-function in the form of grh-lean's library (C1, C2); from Mathlib: C2,
C1 (iv), Chebyshev's bound (C3), the functional equations (C4 and ζ). Not used: grh-lean's
`star_inequality`, `totalRemainder_eq`, `primeRemainder_eq_sum`, the `HasLogBound` sizes,
Hadamard's inequality, `eventually_primeRemainder_le_rpow`, `isPolar_primeRemainder`,
`IsPolar.landau` and the file `Lib/Analytic/Landau.lean`, `LFunction_ne_zero_of_primeRemainder_le`,
`grh`, `zeros_on_line`, `zeta_zeros_on_line`, `gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero`.
The modules `New.Reduction.MainInequality`, `New.Reduction.OneSidedBound`,
`New.Reduction.Zeros.Criterion`, `Lib.Analytic.Landau`, `New.Main`, `Main` are not imported at
all.

## How to build

On the build machine everything runs through the launcher, in the container, network off.
From this directory on the laptop:

```
./lockrun.sh <name> [lake targets]     # sync, lake build (default target TwinLadder), print log
./lockrun.sh <name> --check            # build, axioms, dependency check, negative test
./lockrun.sh <name> --cleancheck       # the same after rm -rf work/twin/.lake/build
python3 count.py                       # size comparison (laptop, needs the grh-lean clone)
```

`run.sh` does `rsync` to `~/rh-push/grh-build/work/twin/` and starts
`rhrun <name> 32 16 -- podman run --rm --network none --security-opt no-new-privileges --cap-drop ALL -v ~/rh-push/grh-build/work:/work:Z localhost/rh-lean-base bash /work/twin/<script>`;
`lockrun.sh` serialises runs with a lock directory. `lakefile.toml` requires `GRH` by the path
`../grh-lean/grh`; `lake-manifest.json` is written by hand with path entries for Mathlib and the
other packages in `../grh-lean/grh/.lake/packages`, so that Lake neither downloads nor rebuilds
(the dependencies are "Replayed"). After each run the script prints the files under
`work/grh-lean` newer than a marker: the list was empty in every run.

## The checks

* `Check/Axioms.lean`: `#print axioms` for the final theorems and the main intermediate ones, and
  `example`s that the final theorems have the types of `Statements.lean`.
* `Check/DepsLib.lean`, `Check/Deps.lean`: the forbidden-dependency checker (a meta program).
  Pass A collects every constant reachable from the final theorems through our own declarations
  and every grh-lean constant referenced directly; a referenced grh-lean proposition must be in
  the whitelist, or a structure field, or an unfolding equation / internal proof term of a
  definition, or an instance or proof argument that occurs in the statements of the Imports.
  Pass B computes the full transitive closure and fails if a constant of a forbidden module
  occurs; forbidden names that occur only inside the proofs of the Imports are listed.
* `Check/DepsNegative.lean`: three declarations that use forbidden proofs (directly, through one
  of our declarations, and a non-whitelisted theorem) must be rejected, and one good declaration
  accepted.

### Output of the final run (clean build), verbatim

Lines of the log about replayed dependencies and their linter messages are omitted; nothing else.

```
UNIT rh-twin-final-1126201253
CLEAN: removed /work/twin/.lake/build
Thu Nov 26 20:12:53 UTC 2026
✔ [9845/9859] Built TwinLadder.Setup (3.8s)
✔ [9846/9859] Built TwinLadder.Ladder (3.9s)
✔ [9847/9859] Built TwinLadder.Sizes (4.7s)
✔ [9848/9859] Built TwinLadder.Gram (5.0s)
✔ [9849/9859] Built TwinLadder.Transform (6.2s)
⚠ [9850/9859] Built TwinLadder.TwoRail (7.2s)
✔ [9851/9859] Built TwinLadder.Remainder (4.1s)
✔ [9852/9859] Built TwinLadder.TwoRailPolar (4.8s)
✔ [9853/9859] Built TwinLadder.MainInequality (7.6s)
✔ [9854/9859] Built TwinLadder.Criterion (4.2s)
✔ [9855/9859] Built TwinLadder.OneSided (6.7s)
✔ [9856/9859] Built TwinLadder.Final (3.0s)
✔ [9857/9859] Built TwinLadder (2.9s)
✔ [9859/9859] Built Check.DepsLib (3.6s)
Build completed successfully (9859 jobs).
BUILD-EXIT 0
=== AXIOMS
'TwinLadder.riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.riemannZeta_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.main_inequality' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.totalRemainder_eq'' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.one_sided_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.two_rail' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.IsPolar.two_rail' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.two_rail_function' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.isPolar_centredResponse' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.hadamard' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwinLadder.criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
AXIOMS-EXIT 0
=== DEPS
PASS A: 140 constants of our development reachable from the roots
PASS A: grh-lean theorems referenced directly, all in the whitelist (31):
  New.Data.card_aPlaces  [J8e]
  New.Data.card_filter_mem_bPlaces  [J8g]
  New.Data.cast_a  [J8c]
  New.Data.cast_weight  [J8d]
  New.Data.enough_forms  [J3]
  New.Data.f_eq_card_aPlaces_mul  [J8f]
  New.Data.hasGap_signsY_paramW  [O2: proof argument of the finite-dimension instance]
  New.Data.indexLe_normalizedPoincare  [J2]
  New.Data.instFiniteComplexSubtypeFormERowIndexTypeKernelParamWMemSubmodulePrincipalForms  [O2: the target forms have finite dimension (instance)]
  New.Data.integral_forms_long  [J4]
  New.Data.le_constantBound  [J8b]
  New.Data.mainAmount_nonneg  [J8h]
  New.Data.normSqAt_targetLattice  [J8i]
  New.Data.scale_inequalities  [J8a]
  New.Data.span_short_integralRamified_eq_top  [J1]
  New.LSeriesHasSum_mul_vonMangoldt  [C1 (i): Dirichlet series of the logarithmic derivative]
  New.TwistedLattice.IndexLe.mono  [J2 (monotonicity of the index, remark after Def. 2.8)]
  New.analyticAt_entireL  [C1 (ii): the entire L-function is entire]
  New.analyticOrderNatAt_entireL_eq_zero_iff  [C1: order of vanishing of an entire L-function]
  New.chiK_eq_legendreSym  [Def. 2.4: the character is the Legendre symbol]
  New.entireL_ne_zero  [C1/C2: the entire L-function does not vanish in re s ≥ 1]
  New.eventually_abs_primeRemainder_le  [J6]
  New.eventually_exists_data  [J5]
  New.exists_entireL_quadTwist_ne_zero  [J7]
  New.integrableOn_laplace_of_abs_le  [convergence of the transform in the definition of IsPolar]
  New.lambdaKResidueClass_le_two_mul_vonMangoldt  [Def. 2.4 (i): λ ≤ 2Λ]
  New.lambdaKResidueClass_nonneg  [Def. 2.4 (i): 0 ≤ λ]
  New.laplace_pow  [the transform of a power (elementary integral)]
  New.quadTwist_apply  [C1: values of the twisted character]
  New.quadTwist_ne_one  [C1: the twist by the Legendre symbol is not principal]
  New.tendsto_sub_mul_logDeriv_entireL_analyticOrderNatAt  [C1: the logarithmic derivative has simple poles, residue = order]
PASS A: structure fields with proof values (11): New.CMType.toIsCMField, New.CMType.toNumberField, New.Data.exp_logX, New.Data.m_mem, New.Data.towerDeg_le_card_bPlaces_mul, New.Parameters.d_prime, New.Parameters.dvd_q₀, New.Parameters.q₀_dvd_and_not_dvd, New.PrimeSevenModEight.toFact, New.TwistedLattice.posDef_gramMatrix, New.ValuativeArc.toIsDomain
PASS A: unfolding equations and congruence lemmas of definitions (9): New.Data.mainPrimeSum.eq_1, New.Data.totalRemainder.eq_1, New.Data.x.eq_1, New.entireL.congr_simp, New.entireL.eq_1, New.lambdaKSum.eq_1, New.logDerivMean.eq_1, New.primeRemainder.eq_1, New.quadTwist.eq_1
PASS A: proof terms inside definitions (10): New.Data.aPlaces._proof_1, New.Data.mainPrimeSum._proof_1, New.Data.mainPrimeSum._proof_2, New.IsPolar._proof_1, New.Parameters.constantBound._proof_3, New.logDerivMean._proof_1, New.logDerivMean._proof_2, New.quadTwist._proof_1, New.quadTwist._proof_2, RiemannZetaZerosOnLine._proof_1
PASS A: instances and proof arguments that occur in the statements of the Imports or in the definitions of their objects (6): New.Data.instNumberFieldE, New.Parameters.instNeZeroNatQ₀, New.Parameters.instPrimeSevenModEight, New.instFactPrimeValNat_lib, New.instIsTopologicalGroupGf, New.isIntegral_rat
PASS A: grh-lean definitions (data) referenced directly (113): DirichletLNonvanishingRightOfHalf, DirichletLZerosOnLine, New.Data, New.Data.E, New.Data.InitIndex, New.Data.MFoldTwist, New.Data.MFoldTwist.toTwist, New.Data.RowIndex, New.Data.SourceForm, New.Data.Twist.toTameChar, New.Data.X, New.Data.Y, New.Data.a, New.Data.aPlaces, New.Data.b, New.Data.bPlaces, New.Data.chosenGL, New.Data.columnCount, New.Data.columnsY, New.Data.errorUnit, New.Data.f, New.Data.instDecidableEqRowIndex, New.Data.instFintypeRowIndex, New.Data.instOneMFoldTwist, New.Data.integralRamified, New.Data.lastEntry, New.Data.lastLevelChar, New.Data.lastResidueLevel, New.Data.levelPlaces, New.Data.logB, New.Data.logX, New.Data.logX₁, New.Data.m, New.Data.mainAmount, New.Data.mainPrimeSum, New.Data.n, New.Data.natB, New.Data.natX, New.Data.natX₁, New.Data.normalizedPoincare, New.Data.paramW, New.Data.placeOfInt, New.Data.primeSum, New.Data.principalForms, New.Data.q₁, New.Data.r, New.Data.ramifiedSourceForms, New.Data.signsY, New.Data.spaceY, New.Data.t, New.Data.targetDim, New.Data.targetForms, New.Data.targetLattice, New.Data.totalRemainder, New.Data.towerExp, New.Data.weight, New.Data.x, New.Data.x₁, New.Data.Θ, New.Data.Φ, New.Gf, New.IsPolar, New.LevelPlaces.LevelForm, New.LevelPlaces.LevelForm.normSqAt, New.LevelPlaces.instAddCommGroupLevelForm, New.LevelPlaces.instModuleComplexLevelForm, New.Parameters, New.Parameters.E, New.Parameters.constantBound, New.Parameters.d, New.Parameters.instCMTypeE, New.Parameters.instCommGroupΦ, New.Parameters.instFieldE, New.Parameters.mk, New.Parameters.placeClass, New.Parameters.q₀, New.Parameters.Φ, New.SmoothForm, New.Space.Form, New.Space.J, New.Space.embFin, New.Space.instAddCommGroupForm, New.Space.instModuleComplexForm, New.Space.weightRep, New.TwistedLattice, New.TwistedLattice.Coord, New.TwistedLattice.CovolumeLe, New.TwistedLattice.IndexLe, New.TwistedLattice.conjCoord, New.TwistedLattice.fintypeCoord, New.TwistedLattice.gramMatrix, New.TwistedLattice.normSqAt, New.U, New.WeylIndex, New.chiK, New.decEqBlockIndex, New.entireL, New.formGram, New.instDecidableEqInfinitePlace_lib, New.instFintypeBlockIndex, New.instGroupGf, New.instTopologicalSpaceGf, New.instValuativeArcComplex, New.lambdaKResidueClass, New.lambdaKSum, New.logDerivMean, New.primeRemainder, New.quadTwist, New.stdSpace, New.towerDeg, New.typeKernel, PrimitiveDirichletLZerosOnLine, RiemannZetaZerosOnLine
PASS B: transitive closure has 220059 constants, 49748 of them from grh-lean
PASS B: forbidden names that occur in the closure, inside proofs of the Imports only (14): New.LSeries_lambdaKResidueClass, New.LSeries_lambdaKResidueClass_eq_add_logDerivMean, New.TwistedLattice.covolumeLe_of_normSqAt_le, New.abs_lambdaKSum_exp_le, New.abs_primeRemainder_sub_le, New.analyticAt_logDerivMean_of_one_le_re, New.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero, New.hadamard_det_inequality, New.integral_primeRemainder, New.lambdaKResidueClass_le_two_mul, New.norm_det_formGram_le, New.ofReal_re_logDerivMean_one, New.posSemidef_formGram, New.sum_vonMangoldt_div_le
CHECK-DEPS: OK, no forbidden dependency
DEPS-EXIT 0
=== DEPS-NEGATIVE
detected as expected: direct use of forbidden declaration New.Data.totalRemainder_eq by TwinLadder.Check.Negative.bad₁
CHECK-DEPS-NEGATIVE: OK, the checker detects the forbidden use
detected as expected: direct use of forbidden declaration New.Data.totalRemainder_eq by TwinLadder.Check.Negative.bad₁
CHECK-DEPS-NEGATIVE: OK, the checker detects the forbidden use
detected as expected: direct use of grh-lean theorem New.Data.le_mainAmount (module New.Reduction.PrimeSums) not in the whitelist, by TwinLadder.Check.Negative.bad₃
CHECK-DEPS-NEGATIVE: OK, the checker detects the forbidden use
PASS A: 1 constants of our development reachable from the roots
PASS A: grh-lean theorems referenced directly, all in the whitelist (1):
  New.Data.mainAmount_nonneg  [J8h]
PASS A: structure fields with proof values (0): 
PASS A: unfolding equations and congruence lemmas of definitions (0): 
PASS A: proof terms inside definitions (0): 
PASS A: instances and proof arguments that occur in the statements of the Imports or in the definitions of their objects (0): 
PASS A: grh-lean definitions (data) referenced directly (3): New.Data, New.Data.mainAmount, New.Parameters
PASS B: transitive closure has 123929 constants, 4641 of them from grh-lean
PASS B: forbidden names that occur in the closure, inside proofs of the Imports only (1): New.sum_vonMangoldt_div_le
CHECK-DEPS: OK, no forbidden dependency
DEPS-NEGATIVE-EXIT 0
=== SORRY-GREP
SORRY-GREP-DONE
CHANGED-UNDER-GRH: 
Thu Nov 26 20:18:47 UTC 2026
```

### Size comparison, verbatim (`python3 count.py`)

"code" = lines that are neither blank nor comments; "decls" = theorem, lemma, def, abbrev,
structure, instance.

```
OUR DEVELOPMENT
  TwinLadder/Criterion.lean                                         79 lines    57 code   1 decls
  TwinLadder/Final.lean                                            139 lines    98 code   9 decls
  TwinLadder/Gram.lean                                             159 lines   129 code   4 decls
  TwinLadder/Ladder.lean                                           107 lines    66 code  10 decls
  TwinLadder/MainInequality.lean                                    96 lines    75 code   1 decls
  TwinLadder/OneSided.lean                                         272 lines   229 code   8 decls
  TwinLadder/Remainder.lean                                         92 lines    64 code   6 decls
  TwinLadder/Sizes.lean                                            165 lines   108 code  26 decls
  TwinLadder/Transform.lean                                        455 lines   383 code  19 decls
  TwinLadder/TwoRail.lean                                          457 lines   379 code  16 decls
  TwinLadder/TwoRailPolar.lean                                     205 lines   167 code   3 decls
  TOTAL                                                           2226 lines  1755 code 103 decls
GRH-LEAN FILES AND PARTS REPLACED
  New/Reduction/MainInequality.lean                                159 lines    65 code   1 decls
  New/Reduction/OneSidedBound.lean                                 270 lines   199 code   9 decls
  New/Reduction/Zeros/Criterion.lean                                92 lines    53 code   1 decls
  Lib/Analytic/Landau.lean                                         262 lines   179 code   7 decls
  New/Main.lean                                                     66 lines    32 code   2 decls
  Main.lean                                                         23 lines     7 code   5 decls
  Lib/Analytic/ZeroSymmetry.lean                                    83 lines    47 code   4 decls
  New/Reduction/PrimeSums.lean (lines 36-185)                      150 lines    93 code  14 decls
  New/Reduction/Zeros/PrimeError.lean (lines 81-445)               365 lines   273 code  18 decls
  Lib/General/LinearAlgebra/GramDeterminant.lean (lines 95-124)     30 lines    21 code   3 decls
  Lib/General/LinearAlgebra/MinorProducts.lean (lines 238-294)      57 lines    36 code   3 decls
  New/Reduction/Lattices/TwistedLattice.lean (lines 311-320)        10 lines     4 code   1 decls
  TOTAL                                                           1567 lines  1009 code  68 decls
```

Not counted on the grh-lean side: the `HasLogBound` machinery of `New/Reduction/Data/Sizes.lean`
and `Magnitudes.lean`, which grh-lean uses for the sizes (and for many other purposes).

## Limits

* The Imports J1-J8 are used as theorems of grh-lean. Their proofs were compiled on the build
  machine (grh-lean's own build, 9852 jobs) but are not examined here.
* The Lean proof of Theorem 5.2 is organised differently from the paper's proof (FINDINGS, F1).
* Formula (5.1) is formalised for `re s > 2` (the paper: `re s > 1`).
* Section 2.3 and Section 6 of the paper are not formalised beyond what the chain needs; Lemma
  2.6 (i) is formalised for the two rails only.
* Of the "IDENTICAL" verdicts, the five final types are checked by `example`s; the intermediate
  statements were transcribed from the grh-lean statements and are used in place of them in the
  chain (for example `criterion` is applied where grh-lean applies its own lemma).

Other files: `PLAN.md` (scope and rule), `LOG.md` (obstacles), `FINDINGS.md` (findings about the
paper and corrections needed), `sub/TRANSFORM_NOTES.md` (notes on Lemma 5.1).
