import Statements
import TwinLadder.OneSided
import TwinLadder.Criterion

/-!
# Theorem R and the corollaries (paper, Sections 5.4 and 5.5)

The final statements have the types of grh-lean's `src/Statements.lean` and of Mathlib's
`RiemannHypothesis`.

* `theorem_R`: Theorem R, non-vanishing in `re s > 1/2`.
* `zeros_on_line`: Corollary 5.4, by the primitive character (C1 (iv), Mathlib's
  `LFunction_changeLevel`) and the functional equation (C4, Mathlib's
  `IsPrimitive.completedLFunction_one_sub`).
* `zeta_zeros_on_line`: Corollary 5.5, in Mathlib's form of the Riemann Hypothesis.
-/

noncomputable section

open Complex DirichletCharacter Filter Finset Real New

namespace TwinLadder

/-- **Theorem R**, in the form of grh-lean's `DirichletLNonvanishingRightOfHalf`: no Dirichlet
`L`-function vanishes in `re s > 1/2` (with `s ≠ 1` for a principal character). -/
theorem theorem_R : DirichletLNonvanishingRightOfHalf := by
  intro q _ χ ρ hρ h_pole
  -- The case `ρ = 1` is Dirichlet's theorem (C2).
  obtain rfl | hρ_ne := eq_or_ne ρ 1
  · exact χ.LFunction_ne_zero_of_one_le_re h_pole le_rfl
  obtain ⟨β, hβ, hβρ⟩ : ∃ β : ℝ, 1 / 2 < β ∧ β < ρ.re := exists_between hρ
  have hq_pos : 0 < q := NeZero.pos q
  obtain ⟨d₀, hd₀⟩ : ∃ d₀ : ℕ, d₀ + 1 = 9240 * q := ⟨9240 * q - 1, by omega⟩
  have hd₀_cop : d₀.Coprime (18480 * q) := by
    have h_two : d₀.Coprime 2 := (Nat.odd_iff.2 (by omega)).coprime_two_right
    have h_eq : 18480 * q = 2 * (d₀ + 1) := by omega
    rw [h_eq]
    exact h_two.mul_right (by simp)
  -- The one-sided bound (Theorem 4.6) is the hypothesis of the criterion (Theorem 5.3).
  have h_bound (d : Nat.Primes) (hd : (d : ℕ) ≡ d₀ [MOD 18480 * q]) :
      ∀ᶠ x : ℝ in atTop, primeRemainder d (18480 * q) x ≤ x ^ (β - 1) := by
    have hd₀_eq : d₀ = 18480 * q / 2 - 1 := by omega
    have h_exp : β - 1 = -1 / 2 + (β - 1 / 2) := by ring
    rw [hd₀_eq] at hd
    rw [h_exp]
    exact one_sided_bound (dvd_mul_right 18480 q) hd (sub_pos.2 hβ)
  have h_induced : (χ.changeLevel (dvd_mul_left q 18480)).LFunction ρ ≠ 0 :=
    criterion (by omega) (by omega) hd₀_cop hβ h_bound _ hρ_ne hβρ
  -- C1 (iv): inducing multiplies `L(s, χ)` by finitely many factors `1 - χ(p) p ^ (-s)`.
  rw [LFunction_changeLevel _ χ h_pole] at h_induced
  exact left_ne_zero_of_mul h_induced

/-- For `re s > 0` the factors `1 - χ(p) p ^ (-s)` do not vanish. -/
lemma euler_factor_prod_ne_zero {N : ℕ} (χ : DirichletCharacter ℂ N) {M : ℕ} {s : ℂ}
    (hs : 0 < s.re) : ∏ p ∈ M.primeFactors, (1 - χ p * (p : ℂ) ^ (-s)) ≠ 0 := by
  refine Finset.prod_ne_zero_iff.2 fun p hp h_factor ↦ ?_
  have hp' : p.Prime := Nat.prime_of_mem_primeFactors hp
  have h1 : χ p * (p : ℂ) ^ (-s) = 1 := (sub_eq_zero.1 h_factor).symm
  have h2 : ‖χ p * (p : ℂ) ^ (-s)‖ < 1 := by
    rw [norm_mul, Complex.norm_natCast_cpow_of_pos hp'.pos]
    calc ‖χ p‖ * (p : ℝ) ^ (-s).re ≤ 1 * (p : ℝ) ^ (-s).re := by
          gcongr
          exact χ.norm_le_one _
      _ < 1 := by
          rw [one_mul]
          exact Real.rpow_lt_one_of_one_lt_of_neg (by exact_mod_cast hp'.one_lt) (by simpa using hs)
  rw [h1, norm_one] at h2
  exact lt_irrefl _ h2

/-- **Corollary 5.4 (zeros in the strip).** -/
theorem zeros_on_line (h : DirichletLNonvanishingRightOfHalf) : DirichletLZerosOnLine := by
  intro N _ χ s h_pos h_lt h_zero
  have hs1 : s ≠ 1 := by
    rintro rfl
    simp at h_lt
  have hs0 : s ≠ 0 := by
    rintro rfl
    simp at h_pos
  -- The primitive character `ψ` inducing `χ`.
  obtain ⟨M, hM, ψ, _, hψ, rfl⟩ : ∃ (M : ℕ) (hM : M ∣ N) (ψ : DirichletCharacter ℂ M),
      NeZero M ∧ IsPrimitive ψ ∧ changeLevel hM ψ = χ :=
    ⟨χ.conductor, χ.conductor_dvd_level, χ.primitiveCharacter, ⟨χ.conductor_ne_zero⟩,
      χ.primitiveCharacter_isPrimitive, χ.changeLevel_primitiveCharacter⟩
  -- C1 (iv): `L(s, ψ) = 0`.
  have hL : LFunction ψ s = 0 := by
    rw [LFunction_changeLevel hM ψ (.inr hs1)] at h_zero
    exact (mul_eq_zero.1 h_zero).resolve_right (euler_factor_prod_ne_zero ψ h_pos)
  have h_le : s.re ≤ 1 / 2 := le_of_not_gt fun hlt ↦ h M ψ s hlt (.inr hs1) hL
  -- C4: the functional equation gives `L(1 - s, ψ⁻¹) = 0`.
  have h_gamma : ψ.gammaFactor s ≠ 0 := by
    grind [gammaFactor, Gammaℝ_ne_zero_of_re_pos, add_re, one_re]
  have hΛ : completedLFunction ψ s = 0 := by
    rw [LFunction_eq_completed_div_gammaFactor ψ s (.inl hs0)] at hL
    exact (div_eq_zero_iff.1 hL).resolve_right h_gamma
  have hψ_inv : IsPrimitive ψ⁻¹ := by rwa [isPrimitive_def, conductor_inv, ← isPrimitive_def]
  have hΛ_inv : completedLFunction ψ⁻¹ (1 - s) = 0 := by
    simp [hψ_inv.completedLFunction_one_sub, hΛ]
  have hL_inv : LFunction ψ⁻¹ (1 - s) = 0 := by
    rw [LFunction_eq_completed_div_gammaFactor ψ⁻¹ (1 - s) (.inl (sub_ne_zero.2 hs1.symm)),
      hΛ_inv, zero_div]
  have h_le' : (1 - s).re ≤ 1 / 2 :=
    le_of_not_gt fun hlt ↦ h M ψ⁻¹ (1 - s) hlt (.inr (by simpa using hs0)) hL_inv
  rw [sub_re, one_re] at h_le'
  linarith

/-- **Corollary 5.5 (the case of `ζ`).** -/
theorem zeta_zeros_on_line (h : DirichletLNonvanishingRightOfHalf) : RiemannZetaZerosOnLine := by
  intro s h_zero h_nontriv hs1
  have hs0 : s ≠ 0 := by grind [riemannZeta_zero]
  have h_gamma : Gammaℝ s ≠ 0 := by
    intro h_pole
    obtain ⟨_ | n, rfl⟩ := Gammaℝ_eq_zero_iff.1 h_pole <;> grind
  have h_completed : completedRiemannZeta s = 0 := by
    simpa [riemannZeta_def_of_ne_zero hs0, h_gamma] using h_zero
  have h_zero' : riemannZeta (1 - s) = 0 := by
    simp [riemannZeta_def_of_ne_zero (sub_ne_zero.2 hs1.symm), completedRiemannZeta_one_sub,
      h_completed]
  have h_le (z : ℂ) (hz1 : z ≠ 1) (hz : riemannZeta z = 0) : z.re ≤ 1 / 2 :=
    le_of_not_gt fun hlt ↦ h 1 1 z hlt (.inr hz1) (by simpa using hz)
  have h_upper : s.re ≤ 1 / 2 := h_le s hs1 h_zero
  have h_lower : 1 - s.re ≤ 1 / 2 := by simpa using h_le (1 - s) (by simpa using hs0) h_zero'
  linarith

/-! ### The final statements, with the types of grh-lean's `Statements.lean` -/

/-- The Riemann Hypothesis, as stated in Mathlib, from the Imports J1-J8. -/
theorem riemannHypothesis : RiemannHypothesis := zeta_zeros_on_line theorem_R

theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis

theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := theorem_R

theorem LFunction_eq_zero_re : DirichletLZerosOnLine := zeros_on_line theorem_R

theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine :=
  fun N _ χ _ ↦ LFunction_eq_zero_re N χ

end TwinLadder
