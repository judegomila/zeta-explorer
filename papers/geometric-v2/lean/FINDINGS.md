# Findings of the formalisation about the paper's proofs

Scope: `geometric-v2` (Twin_Ladder_Geometric_Reduction_v2), Sections 2, 4, 5. Each item says what
the Lean development does, whether the paper's text is affected, and the correction proposed for
the paper (the tex was not edited).

Summary: no step of the paper's hand proofs was found to be false. One statement is weaker than
the Lean statement it is said to correspond to (F2), one correspondence is stated too strongly
(F3), and the Lean proof of Theorem 5.2 is organised differently from the paper's (F1).

## F1. Theorem 5.2 (two-rail criterion): the Lean proof is a reorganisation

No error was found in the paper's proof (the estimates of both cases were read against the
formal proof; the paper's own case analysis was not formalised line by line). The Lean proof
(`TwinLadder.two_rail`, `two_rail_function`) uses the same two inequalities but not the same
organisation:

* (T1) is extended to the whole half-line `τ > 0` by a larger constant `C' ≥ C`
  (`exists_majorant`). Then `h = C' e^{βτ} - g ≥ 0` everywhere, the transform of `h` is the
  transform of a positive measure, and the terms `E_N` and the cut at `τ₀` do not occur.
* One rail: at a real centre `σ` the Taylor coefficients of `H` are `(-1)^N` times moments of a
  positive measure (`iteratedDeriv_transform_real`), so `H(x) ≥ 0` at real `x < σ` as far as `H`
  has no pole; hence a real point with residue of real part `≤ 0` is not a pole. This replaces
  Case 2.
* Two rails: the Taylor coefficients at `σ + iω` are bounded by those at `σ`
  (`norm_iteratedDeriv_transform_le`, the bridge inequality), so the radius of convergence at
  `σ + iω` is at least the radius at `σ` (`hbridge`). This replaces Case 1.
* Instead of the nearest pole, the proof takes the infimum `θ` of the abscissas to the right of
  which `H` has no pole and shows `θ = β`. No countability argument, no choice of `ω` with a
  unique nearest pole, no Cauchy estimate with a subtracted principal part is needed.

Proposed for the paper (optional, a simplification, not a correction): replace `C` by a constant
for which (T1) holds for all `τ ≥ 0`; then `E_N = 0` and the two cases merge into "the radius of
convergence at `σ + iω` is at least the radius at `σ`, and the first real singularity is excluded
by the sign". The hypotheses (T2), (T3) are used in Lean in the form: for `re ρ > β` the limit of
`(z - ρ) M(z)` at `ρ` exists, and at real `x > β` it has real part `≥ 0`. `C > 0`, `K ≥ 0`,
`τ₀ ≥ 0` are not needed.

## F2. Corollary 5.5 (the case of ζ) is weaker than Mathlib's `RiemannHypothesis`

The paper proves: `ζ(s) ≠ 0` for `re s > 1/2`, and zeros with `0 < re s < 1` lie on the line.
Mathlib's `RiemannHypothesis` (and grh-lean's `RiemannZetaZerosOnLine`) says: every zero that is
not `-2(n+1)` and not `1` has real part `1/2`. This includes the assertion that `ζ` has no zero
with `re s ≤ 0` other than the trivial zeros, which Corollary 5.5 does not state. The Lean proof
(`zeta_zeros_on_line`) obtains it from the functional equation of the completed zeta function: a
zero `s ∉ {0, -2, -4, …}` is a zero of the completed function, hence `1 - s` is a zero, and both
`s` and `1 - s` have real part `≤ 1/2`.

Correction needed in the paper: add to Corollary 5.5 the sentence "a zero with `re s ≤ 0` that is
not a trivial zero would give, by the functional equation, a zero `1 - s` with `re(1 - s) ≥ 1`,
which is excluded; this is the form of the statement in Mathlib", and add the functional equation
of `ζ` (with the poles of the gamma factor) to the Classical facts used (C4 is stated for
primitive characters and for `0 < re s < 1` only). The remark at the end of Section 5.5 that the
Mathlib forms "were not compared" can then be replaced by this comparison.

## F3. Remark 5.3 (a): relation of Theorem 5.2 to `IsPolar.landau`

The remark says that the statement of Theorem 5.2 "is that of" `IsPolar.landau` with `a = 2`,
`C = 1`. In Lean (`IsPolar.two_rail`, deduced from `two_rail_function`) two differences appear:

* `IsPolar.landau` assumes `β > 0` only, while Theorem 5.2 assumes `β < a`. For `β ≥ 2` the
  instance `a = 2` of Theorem 5.2 does not apply. The Lean deduction uses the growth exponent
  `a = β + 2` (and `K = |C|`) instead of `a = 2`.
* `IsPolar` has the hypothesis "at most simple poles, with residue `r ρ`, in `re ρ > 0`" built in,
  and the hypothesis on real residues is `0 ≤ re (r x)`.

Correction needed: "is the special case" in place of "is that of", with `a = β + 2`.

## F4. Statements that are identical (checked by the type checker)

`main_inequality` : type of `New.star_inequality`. `totalRemainder_eq'` : type of
`New.Data.totalRemainder_eq`. `ramp_form` : type of `New.sum_lambdaKResidueClass_mul_posPart`
(Corollary 2.5; `primeRemainder_eq_sum` is the same identity divided by `A`). `one_datum` : type of
`New.Data.primeRemainder_le`. `one_sided_bound` : type of `New.eventually_primeRemainder_le_rpow`.
`covolumeLe_of_normSqAt_le'` : type of `New.TwistedLattice.covolumeLe_of_normSqAt_le`.
`IsPolar.two_rail` : type of `New.IsPolar.landau`. `criterion` : type of
`New.LFunction_ne_zero_of_primeRemainder_le`. The five final theorems: the types of
`Statements.lean` (checked by `example`s in `Check/Axioms.lean`). The other identities of types
in this list were written by transcription of the grh-lean statements; only the five final ones
are checked mechanically by an `example`.

Not identical: `floor_step` has the constant `2 (log 4 + 4)` (Chebyshev's constant of Mathlib,
as in the paper's `2 C₀`) where grh-lean has `26`. `isPolar_centredResponse` (Lemma 5.1) has the
hypothesis `d ≠ 2` where `New.isPolar_primeRemainder` has `d % 8 = 7`; the conclusion is the same
term.

## F5. Small deviations of the Lean proofs from the paper's text (no correction needed)

* Prop. 4.1 (i): `log(1 + 2b²) ≤ 3 log b` is proved from `1 + 2b² ≤ b³` (as `b ≥ 129`), not from
  `log 3 + 2 log b`.
* Theorem 4.6, Step 2: the condition `x^{δ/6}/2 ≥ log Y₀` is replaced by `x^{δ/6} ≥ 2 Y₀` with
  `e^l ≥ l + 1`.
* Lemma 2.6 (ii): in the case `M_ii = 0` the Lean proof uses "`x* M x = 0` implies `M x = 0`" for
  the unit vector (Mathlib's `PosSemidef.dotProduct_mulVec_zero_iff`), so the column vanishes,
  instead of part (i). Lemma 2.6 (i) is formalised only for the two rails
  (`rail_gram_det_nonneg`), not for a general matrix.
* Lemma 5.1 (file `Transform.lean`, notes in `sub/TRANSFORM_NOTES.md`): the paper's route is
  followed (rung by rung, conjugation symmetry for the reality of `G(1)`). The conjugation
  symmetry C1 (iii) is not in Mathlib for `DirichletCharacter.LFunction`; it is proved in the
  file (Dirichlet series for `re s > 1`, then the identity theorem). The formula (5.1) is
  formalised for `re s > 2` only, which is what `IsPolar` requires; the paper states it for
  `re s > 1`. "Holomorphic at `s = 1`" appears as "residue `0` at `1`".
* Section 2.3 (twisted lattices) and Section 6 (geometry) contain no proofs that the chain uses
  and are not formalised beyond the definitions of grh-lean that the Imports mention.

## F6. What the Lean proofs use from grh-lean beyond J1-J8 (to be listed in the paper)

The checker prints the complete list. Beyond the Imports J1-J8:

* (O2) the instance that the target forms have finite dimension
  (`New.Data.instFiniteComplex…PrincipalForms`, with `New.Data.hasGap_signsY_paramW`). The paper
  lists this property in Section 3.2; it is a theorem of grh-lean and should be counted with the
  Imports.
* `New.TwistedLattice.IndexLe.mono` (the remark after Definition 2.8; one line).
* `New.lambdaKResidueClass_nonneg`, `New.lambdaKResidueClass_le_two_mul_vonMangoldt`
  (`0 ≤ λ ≤ 2Λ`, asserted in Definition 2.4 (i)).
* Classical facts in the form of grh-lean's library, because Mathlib does not state them for the
  function `entireL`: `entireL_ne_zero`, `analyticAt_entireL`,
  `analyticOrderNatAt_entireL_eq_zero_iff`, `LSeriesHasSum_mul_vonMangoldt`,
  `tendsto_sub_mul_logDeriv_entireL_analyticOrderNatAt`, `quadTwist_apply`, `quadTwist_ne_one`,
  `chiK_eq_legendreSym`, and two elementary integrals (`laplace_pow`,
  `integrableOn_laplace_of_abs_le`). These are C1 and C2 in the paper's numbering.
* From Mathlib: C2 (`LFunction_ne_zero_of_one_le_re`), C1 (iv) (`LFunction_changeLevel`), C3
  (`Chebyshev.psi_le_const_mul_self`), C4 (`IsPrimitive.completedLFunction_one_sub`,
  `LFunction_eq_completed_div_gammaFactor`), and the functional equation of `ζ`
  (`completedRiemannZeta_one_sub`).
* Structure fields used: `Data.exp_logX`, `Data.m_mem`, `Data.towerDeg_le_card_bPlaces_mul`,
  `TwistedLattice.posDef_gramMatrix`, and the three fields of `Parameters`. This agrees with
  (D1), (D2), (D4) of Definition 3.2 and with Definition 2.8.
* Proof-valued instances needed to write the statements (`NeZero P.q₀`, `Fact d.Prime` for
  `d : Nat.Primes`, and instances inside the types of J1-J4); they are printed by the checker.

## F7. Observation on the Imports (pass B of the checker)

Inside the Lean proofs of the Imports themselves, grh-lean uses some declarations that the paper
re-proves: `covolumeLe_of_normSqAt_le` and Hadamard's inequality (inside J4, as the paper says
after Lemma 2.9), `abs_primeRemainder_sub_le` and the transform formula
`integral_primeRemainder` (inside J6), and `gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero`.
See the last PASS B line of the check output for the exact list. The paper could say that
Import 6 depends, inside grh-lean, on grh-lean's own proof of formula (5.1).

## Hypotheses left open

None. The final theorems have no hypothesis; nothing is assumed by a structure or an argument.
