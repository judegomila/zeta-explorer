# Notes on `TwinLadder/Transform.lean` (paper Lemma 5.1, `lem:transform`)

Status: `lake build TwinLadder.Transform` succeeds (`BUILD-EXIT 0`), no `sorry`, no new axioms
(`#print axioms TwinLadder.isPolar_centredResponse`: `propext, Classical.choice, Quot.sound`),
no `native_decide`. 454 lines.

Final theorem: `TwinLadder.isPolar_centredResponse (hd : d ≠ 2) (h_cop : q.Coprime d)`, the
statement of `New.isPolar_primeRemainder` with `d ≠ 2` in place of `d % 8 = 7`.

## Route, step by step

| Step of the paper | Lean declaration | Route |
|---|---|---|
| Preliminaries: twists not principal | uses `New.quadTwist_ne_one` (allowed library fact) | paper (CRT) |
| Preliminaries: `G_q` holomorphic at 1 | `analyticAt_logDerivMean` | paper (`New.entireL_ne_zero`) |
| Preliminaries: `G_q(1)` real | `conj_LFunction`, `conj_entireL`, `conj_logDeriv_entireL_one`, `quadTwist_inv`, `logDerivMean_one_real` | paper (conjugation symmetry) |
| (i) growth | `lambdaKSum_sub`, `ladder_bounds`, `abs_centredResponse_le` | paper |
| (ii) one rung | `rung`, `integral_rung`, `norm_rung` | paper |
| (ii) exchange of sum and integral | `integral_ladder` | paper (Fubini with domination by the value at `re s`) |
| (ii) Dirichlet series by orthogonality | `lseriesHasSum_weight` | paper (same as grh-lean) |
| (ii) assembly, formula (M) | `integral_centredResponse` | paper |
| (iii) poles | `tendsto_sub_mul_logDerivMean'`, `tendsto_residue`, final theorem | paper (same as grh-lean) |

Neither of the two grh-lean shortcuts is used: no partial summation
(`LSeries_eq_mul_integral'`), and no analytic continuation from real `s > 2` for the reality of
`G_q(1)`.

## Deviations from the paper's proof (all minor)

1. Conjugation symmetry (Cl. 1 (iii)). The paper quotes `conj L^ent(conj s, χ) = L^ent(s, conj χ)`
   as a classical fact. Mathlib has no such lemma for `DirichletCharacter.LFunction`, and it is
   not in the allowed list of grh-lean facts, so it is proved in the file: in `re s > 1` from the
   Dirichlet series term by term (`conj_LFunction`), then on all of `ℂ` by the identity theorem
   for the two entire functions `conj ∘ entireL χ ∘ conj` and `entireL χ⁻¹` (`conj_entireL`);
   the derivative relation is Mathlib's `deriv_conj_conj`. The conjugate character is written
   `χ⁻¹` (`MulChar.star_apply'`). `conj (ψ χ_d) = conj ψ χ_d` is `quadTwist_inv`
   (`χ_d` is quadratic, `MulChar.IsQuadratic.inv`). As in the paper, the reality of `G_q(1)`
   needs neither `d ≠ 2` nor `(q, d) = 1`: `logDerivMean_one_real` has no hypotheses.
2. Growth constant. The paper's bound `|R_q(e^τ)| ≤ (3 + |c_q|)(1 + τ)^2` is proved as stated
   (inside `abs_centredResponse_le`: `Λ(n) ≤ log y`, `H_N ≤ 1 + log N` =
   Mathlib `harmonic_le_one_add_log`). `IsPolar` asks for `C e^v`, so one more line
   `(1 + τ)^2 ≤ 2 e^τ` is added and the exported constant is `C = 2 (3 + |c_q|)`.
3. Range of `s`. The rung integral (`integral_rung`) and the exchange of sum and integral
   (`integral_ladder`) are proved for `re s > 1`, as in the paper. The assembled formula (M)
   (`integral_centredResponse`) is stated for `re s > 2` only: `IsPolar` needs no more, and
   integrability of the ladder part is then obtained from the allowed lemma
   `New.integrableOn_laplace_of_abs_le` (growth `C e^v`, `re s > 2`) instead of from the sharper
   bound `(1+τ)^2`. The paper's claim of absolute convergence for all `re s > 1` is therefore not
   formalised in the range `1 < re s ≤ 2` for the full remainder (only for the sum of the rungs).
4. Tonelli/Fubini. Implemented with Mathlib's `hasSum_integral_of_summable_integral_norm`: the
   integral of the absolute value of the rung at `s` is the rung integral at the real point
   `re s` (`norm_rung`), and these are summable because the Dirichlet series converges at `re s`.
   This is the paper's "dominated by its value at `Re s`"; the separate Tonelli step for real `s`
   is not needed.
5. The variable is `v = log y` throughout (integrals over `v > 0` with kernel `e^{(1-s)v}`), which
   is the form in `New.IsPolar`; the paper's substitution `y = e^τ` is therefore not a separate
   step. The rung is the indicator of `v > log n`; at `v = log n` its value `1/n - e^{-v}` is `0`.
6. Part (iii) at `s = 1`. `IsPolar` only records `lim (z - 1) Φ(z) = 0` (the residue function is
   a division by zero at `1`, of value `0`). The Lean proof shows that the numerator
   `G_q(s)/s - c_q` is holomorphic at `1` and vanishes there, as in the paper, but the statement
   "Φ is holomorphic at 1" itself is not part of the conclusion. Similarly "holomorphic at `ρ`
   if `n(ρ) = n_d(ρ)`" is represented by residue `0`.
7. Indicator of `n ≡ 1 mod q` by orthogonality (Cl. 1 (v)): Mathlib's
   `ArithmeticFunction.vonMangoldt.residueClass_apply`.

## Defects found in the paper's hand proof

None. Checked in the course of the formalisation: the inequality chain of (i), the rung integral
`n^{-s}/(s(s-1))`, formula (M1), `D(s) = G_q(s) + s/(φ(q)(s-1))` (with `G_q` containing the
term `-1/φ(q)`, as in `New.logDerivMean`), the cancellation leading to (M), the sign and the
form of the residue `r(ρ)`.

## grh-lean constants referenced (output of a temporary meta command run on the file)

Theorems (all in the allowed list): `New.quadTwist_apply`, `New.quadTwist_ne_one`,
`New.chiK_eq_legendreSym`, `New.analyticAt_entireL`, `New.entireL_ne_zero`,
`New.LSeriesHasSum_mul_vonMangoldt`, `New.tendsto_sub_mul_logDeriv_entireL_analyticOrderNatAt`,
`New.integrableOn_laplace_of_abs_le`, `New.laplace_pow`, `New.lambdaKResidueClass_nonneg`,
`New.lambdaKResidueClass_le_two_mul_vonMangoldt`.

Automatically generated companions of definitions (unfolding equations and proof terms inside
the definitions, no mathematical content): `New.logDerivMean.eq_1`, `New.primeRemainder.eq_1`,
`New.quadTwist.eq_1`, `New.entireL.congr_simp`, `New.IsPolar._proof_1`,
`New.logDerivMean._proof_1`, `New.logDerivMean._proof_2`, `New.quadTwist._proof_1`,
`New.quadTwist._proof_2`.

Definitions: `New.IsPolar`, `New.chiK`, `New.entireL`, `New.quadTwist`,
`New.lambdaKResidueClass`, `New.lambdaKSum`, `New.logDerivMean`, `New.primeRemainder`.

Allowed but not used: `New.analyticOrderNatAt_entireL_eq_zero_iff`,
`New.analyticOrderAt_entireL_ne_top`, `New.tendsto_sub_mul_of_continuousAt`.
