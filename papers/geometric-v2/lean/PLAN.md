# Lean formalisation of "The twin ladder" (geometric-v2): plan

Target: Lean 4 (v4.35.0), Mathlib at the revision pinned by grh-lean (commit 72fead10), package
`TwinLadder`, built on the box in `~/rh-push/grh-build/work/twin` beside the compiled grh-lean.
Copy of record: this directory.

## 1. What is formalised

The paper's own proofs, in the paper's order:

| Paper | Lean file | Lean name |
|---|---|---|
| Def. 2.1 ladder, ramp, response; Lemma 2.2 ramp identity | `Ladder.lean` | `ramp`, `response`, `ramp_identity` |
| Def. 2.4 (the ladders mu_{d,q}); eq. (2.1); Cor. 2.5 ramp form of the remainder | `Ladder.lean` | `ladderWeight`, `centredResponse`, `response_log_eq`, `ramp_form` |
| Lemma 2.6 Gram positivity (ii) Hadamard; Lemma 2.9 Hadamard for the covolume | `Gram.lean` | `covolumeLe_of_normSqAt_le'` (tier 2, see section 4) |
| Cor. 2.8 bridge inequality | `TwoRail.lean` | `bridge` (inside the Taylor-coefficient comparison) |
| Prop. 4.1 sizes | `Sizes.lean` | `Sizes.*` |
| Prop. 4.2 main inequality | `MainInequality.lean` | `main_inequality` |
| Prop. 4.3 remainder identity | `Remainder.lean` | `totalRemainder_eq'` |
| Prop. 4.4 one datum; Lemma 4.5 floor; Thm 4.6 one-sided bound | `OneSided.lean` | `one_datum`, `floor_step`, `one_sided_bound` |
| Lemma 5.1 transform | `Transform.lean` | imported at first as `isPolar_primeRemainder` (tier 2, see section 4) |
| Thm 5.2 two-rail criterion | `TwoRail.lean` | `two_rail`, `IsPolar.two_rail` |
| Thm 5.3 one-sided criterion | `Criterion.lean` | `LFunction_ne_zero_of_primeRemainder_le'` |
| Thm R; Cor. 5.4, 5.5 | `Final.lean` | `twin_grh`, `twin_zeros_on_line`, `twin_riemannHypothesis`, ... |

## 2. Final statements (types copied from grh-lean `src/Statements.lean` and Mathlib)

```
theorem TwinLadder.riemannHypothesis : RiemannHypothesis                       -- Mathlib's Prop
theorem TwinLadder.riemannZeta_eq_zero_re : RiemannZetaZerosOnLine
theorem TwinLadder.LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf
theorem TwinLadder.LFunction_eq_zero_re : DirichletLZerosOnLine
theorem TwinLadder.LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine
```

Intermediate statements have the types of the grh-lean declarations they replace, so that each
"IDENTICAL" verdict of the paper's ledger is checked by the type checker:

```
theorem main_inequality (D : Data P) : D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5
theorem one_sided_bound {q₀} [NeZero q₀] (hq₀ : 18480 ∣ q₀) {d} [Fact d.Prime]
    (hd : d ≡ q₀ / 2 - 1 [MOD q₀]) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ y : ℝ in atTop, primeRemainder d q₀ y ≤ y ^ (-1 / 2 + ε)
theorem IsPolar.two_rail (h : IsPolar E r) (hβ : 0 < β) (hr : ∀ x : ℝ, β < x → 0 ≤ (r x).re)
    (hE : ∀ᶠ v in atTop, E v ≤ exp ((β - 1) * v)) (hρ : β < ρ.re) : r ρ = 0
theorem criterion ... : ψ.LFunction ρ ≠ 0      -- type of New.LFunction_ne_zero_of_primeRemainder_le
```

## 3. Dependency rule

Allowed: Lean core, Std, Batteries, Mathlib; grh-lean *definitions* (structures, defs, instances,
structure fields such as `Data.m_mem`, `Data.exp_logX`, `Data.towerDeg_le_card_bPlaces_mul`); and
the grh-lean *theorems* in the whitelist below. Every other grh-lean theorem is forbidden. In
particular forbidden (the steps the paper proves by hand):

* module `New.Reduction.MainInequality` (`star_inequality`);
* module `New.Reduction.OneSidedBound` (`Data.primeRemainder_le`, `eventually_primeRemainder_le_rpow`, `grh`, ...);
* module `New.Reduction.Zeros.Criterion` (`LFunction_ne_zero_of_primeRemainder_le`);
* module `Lib.Analytic.Landau` (`IsPolar.landau`, ...);
* modules `New.Main`, `Main` (`zeros_on_line`, `zeta_zeros_on_line`, the five final theorems);
* in `New.Reduction.PrimeSums`: `totalRemainder_eq`, `sum_aPlaces_primeSum`,
  `card_aPlaces_mul_mainPrimeSum`, `sum_log_weight`, `sum_aPlaces_lambdaKResidueClass_mul_posPart`,
  `sum_lambdaKResidueClass_mul_posPart`, `lambdaKResidueClass_eq_ite`;
* in `New.Reduction.Zeros.PrimeError`: `primeRemainder_eq_sum`, `primeRemainder_eq_sum_posPart`;
* in `New.Reduction.Zeros.PrimeNumberTheorem`: `abs_primeRemainder_sub_le` (the floor step);
* in `New.Reduction.Data.Sizes`: everything (`HasLogBound` instances, `le_of_hasLogBound`): the paper
  proves the sizes from J8.

None of the forbidden *modules* is imported by our files (the modules providing J1-J8 do not import
them), so their declarations are not even in scope. The forbidden names inside imported modules are
enforced by the checker.

Whitelist of grh-lean theorems (the Imports):

* J1 `New.Data.span_short_integralRamified_eq_top`
* J2 `New.Data.indexLe_normalizedPoincare` (and `New.TwistedLattice.IndexLe.mono`, the remark after Def. 2.8)
* J3 `New.Data.enough_forms`
* J4 `New.Data.integral_forms_long`
* J5 `New.eventually_exists_data`
* J6 `New.eventually_abs_primeRemainder_le`
* J7 `New.exists_entireL_quadTwist_ne_zero`
* J8 `New.Data.scale_inequalities`, `le_constantBound`, `cast_a`, `cast_weight`, `card_aPlaces`,
  `f_eq_card_aPlaces_mul`, `card_filter_mem_bPlaces`, `mainAmount_nonneg`, `normSqAt_targetLattice`
* Classical facts taken from grh-lean's library because Mathlib does not state them in the needed
  form (recorded in README as C-items): `New.quadTwist_ne_one` (C1, non-principal twist),
  `New.analyticOrderNatAt_entireL_eq_zero_iff`, `New.entireL_ne_zero` (C1/C2 at Re s >= 1).
* Tier 2, only while not yet replaced: `New.isPolar_primeRemainder` (Lemma 5.1),
  `New.TwistedLattice.covolumeLe_of_normSqAt_le` (Lemma 2.9).

Classical facts C1-C4 otherwise come from Mathlib: `DirichletCharacter.LFunction_ne_zero_of_one_le_re`
(C2), `DirichletCharacter.LFunction_changeLevel` (C1 iv), Chebyshev's bound (C3, Mathlib's
`Chebyshev.psi_le_const_mul_self` or equivalent), the functional equation (C4:
`DirichletCharacter.gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero` or the completed L-function),
`riemannZeta` facts.

Checker (`Check/Deps.lean`): a meta program that starts from the final theorems, collects all
constants reachable through declarations of the `TwinLadder` modules, lists every constant from a
grh-lean module (`New.*`, `Lib.*`, `Statements`, `Main`) that is referenced directly by a TwinLadder
declaration, classifies it (definition / theorem), and fails if (a) a referenced grh-lean theorem is
not in the whitelist, or (b) any referenced constant lies in a forbidden module or has a forbidden
name. A second pass computes the full transitive closure (through the Imports themselves) and
fails if a forbidden name occurs anywhere in it. The checker is tested by a file that uses
`New.Data.totalRemainder_eq` on purpose: the check must fail on it.

## 4. Tiers

Tier 1 (must be proved in our files): ramp identity and ramp form; sizes; main inequality;
remainder identity; one datum; floor step; one-sided bound; two-rail criterion; one-sided
criterion; Theorem R; corollaries.

Tier 2 (the paper also proves these by hand; attempted after tier 1, otherwise recorded as
imported and listed in FINDINGS as a limit of the formalisation, not of the paper):
Lemma 5.1 (transform: grh-lean `isPolar_primeRemainder`) and Lemma 2.6(ii)/2.9 (Hadamard:
grh-lean `covolumeLe_of_normSqAt_le`, which rests on the library lemma
`New.hadamard_det_inequality`).

## 5. Build

`lakefile.toml` requires `GRH` by path `../grh-lean/grh`; `lake-manifest.json` is written by hand
with path entries for Mathlib and its dependencies inside `../grh-lean/grh/.lake/packages`, so that
Lake neither downloads nor rebuilds. Network is off in the container. After each build,
`find work/grh-lean -newer <marker>` must print nothing.

## 6. Order of work

1. Setup file compiles. 2. Skeleton with `sorry`. 3. Sizes, ladder, remainder, main inequality,
one-sided bound. 4. Two-rail criterion. 5. Criterion and final theorems. 6. Checker, axioms.
7. Tier 2. 8. README, FINDINGS, counts.

## 7. Status at the end (2026-11-26)

All tier 1 and both tier 2 items are proved in our files: `Gram.lean` (Hadamard, Lemma 2.9) and
`Transform.lean` (Lemma 5.1, `isPolar_centredResponse`). `New.isPolar_primeRemainder` and
`New.TwistedLattice.covolumeLe_of_normSqAt_le` were moved from the whitelist to the forbidden
names. The whitelist was extended by the classical facts on `entireL` that `Transform.lean` uses
and by the finite-dimension instance (O2); the final list is in `Check/DepsLib.lean` and in the
check output. `TwoRailPolar.lean` contains Theorem 5.2 in the paper's formulation
(`two_rail_function`) in addition to the two forms planned.
