# Running log of the formalisation (2026-11-26)

Each entry: obstacle, resolution. Times are approximate, in the order of work.

1. **Lake setup without network or rebuild.** A `require` by path makes Lake resolve the
   dependencies of grh-lean (Mathlib and eight more packages) again, by default into
   `work/twin/.lake/packages` from git. Resolution: `lake-manifest.json` written by hand with
   `"type": "path"` entries for `GRH` (`../grh-lean/grh`) and for each package in
   `../grh-lean/grh/.lake/packages/<name>`. First run with `lake build --no-build`: Lake replayed
   all 9058 jobs of the dependencies and stopped at our own file ("target is out-of-date"), which
   shows that nothing of grh-lean or Mathlib is rebuilt. After every run
   `find work/grh-lean -newer work/twin/.marker` printed nothing.
2. **Setup file.** `example ... := New.primeRemainder d q x` needed `noncomputable`. Then the
   setup file compiled (`Built TwinLadder.Setup`).
3. **Ladder (Section 2.1).** `ramp`, `response`, `ramp_identity`, `response_log_eq`,
   `centredResponse_eq`, `ramp_form` compiled at the first attempt.
4. **Sizes (Prop. 4.1).** First version of `log_logB_ge` stated only `64 ≤ log log b`, which
   gives `log b ≥ 65`, not `128`. Changed to `127 ≤ log log b` (the Import gives `64 · 10¹²`).
   `push_neg` is deprecated in this Mathlib; replaced by `not_lt.1`.
5. **Remainder identity, main inequality, one datum, floor step, one-sided bound.** Compiled at
   the first attempt after item 4. The constants of the paper are used (`B ≥ 18/δ`,
   `x^{δ/6} ≥ 2`, `x ≥ 2^B`, `C₀ = log 4 + 4` from Mathlib's `Chebyshev.psi_le_const_mul_self`);
   one deviation: the condition `x^{δ/6}/2 ≥ log Y₀` of the paper is replaced by
   `x^{δ/6} ≥ 2 Y₀` together with `e^l ≥ l + 1`, which avoids a logarithm.
6. **Two-rail criterion, design.** A direct transcription of the paper's proof needs: the set of
   poles as a closed discrete set, nearest poles, a countability argument for the choice of `ω`,
   Cauchy estimates for `H` minus a principal part, and `N`-fold differentiation under the
   integral with the error terms `E_N`. Resolution (see FINDINGS, F1): the same two inequalities
   (positivity on one rail, bridge inequality on two rails) are used, but organised around the
   infimum `θ` of the abscissas to the right of which there is no pole and around radii of
   convergence of Taylor series; the half-line condition (T1) is extended to the whole half-line
   by a larger constant, so that the measure is positive and the terms `E_N` do not occur.
   Mathlib's `ProbabilityTheory.complexMGF` supplies analyticity and the derivatives of the
   transform of a positive measure.
7. **Two-rail criterion, compile errors.** (a) `DifferentiableOn.hasFPowerSeriesOnBall` needs the
   closed ball; the power series is now obtained on every smaller closed disc and the radius by
   `ENNReal.le_of_forall_nnreal_lt`. (b) `integral_ofReal` did not match the cast `ℝ → ℂ`;
   `integral_complex_ofReal` does. (c) `rw [hθ_def]` rewrote `θ` on both sides; replaced by
   `hθ_def.trans_le`. (d) the simp normal form of `ofScalars` commuted a product; replaced by
   `simp only [...] at hsum`.
8. **`IsPolar` form.** Inside `theorem IsPolar.two_rail` the name `two_rail` resolved to the
   theorem itself; written `TwinLadder.two_rail`.
9. **Final file.** `open ... ZMod` made `LFunction` ambiguous (`ZMod.LFunction`); removed.
10. **Checker.** A structure-instance update spanning two lines did not parse inside `do`; helper
    functions `Result.viol`, `Result.line`. First run: 21 "violations", all of them not theorems
    used in proofs but (i) unfolding equations `D.eq_1` of definitions, (ii) proof terms `D._proof_k`
    inside definitions, (iii) proof-valued instances and proof arguments that occur in the
    statements of the Imports (for example `New.Parameters.instNeZeroNatQ₀`). The checker now
    classifies these and prints them; the negative test still detects the three bad uses.
11. **Hadamard (Lemma 2.6 (ii), 2.9).** Mathlib has no Hadamard inequality. Proved as in the paper
    (normalisation, eigenvalues, arithmetic and geometric means). Errors: the order on `ℂ` needs
    `open ComplexOrder`; `Real.finset_prod_rpow` is now `Real.finsetProd_rpow`; Mathlib states
    "trace = sum of eigenvalues" for linear maps only, the matrix form was obtained from
    `trace_eq_sum_roots_charpoly_of_splits` and `roots_charpoly_eq_eigenvalues` (plus
    `List.sum_ofFn`).
12. **Theorem 5.2 in the paper's formulation.** `two_rail_function` (general `a`, `K`, `C`, `τ₀`)
    added between the measure form and the `IsPolar` form; one `rw` pattern for the integrand
    identity had to be stated in the form `((β - s) * v)`.
13. **Lemma 5.1 (transform).** Written in `Transform.lean` (delegated to a second agent with the
    dependency rule; its notes are in `sub/TRANSFORM_NOTES.md`). The paper's route was kept: rung
    by rung with `hasSum_integral_of_summable_integral_norm`, and reality of `G(1)` by conjugation
    symmetry, which had to be proved (Mathlib has no such lemma for `DirichletCharacter.LFunction`).
14. **Integration.** `TwinLadder.rung` existed in both `Remainder.lean` and `Transform.lean`;
    renamed `one_rung` in `Remainder.lean`. The checker reported `New.entireL.congr_simp`, an
    automatically generated congruence lemma of the definition `entireL`; classified with the
    unfolding equations.
15. **Final run.** `rm -rf work/twin/.lake/build`, full build (9859 jobs, of which 9844 replayed
    from grh-lean and Mathlib), axioms, dependency check, negative test: all exit codes 0;
    output in `CHECK_OUTPUT.txt`.
