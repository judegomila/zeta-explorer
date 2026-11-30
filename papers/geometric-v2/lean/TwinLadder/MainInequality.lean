import New.Determinant.Twist.LongForms
import New.Reduction.ShortAndEnough
import TwinLadder.Sizes
import TwinLadder.Gram

/-!
# The main inequality (paper, Proposition 4.2)

`main_inequality` has the statement of grh-lean's `New.star_inequality`. It is proved here from
the Imports J1-J4 and J8 and the sizes (Proposition 4.1), in the six steps of the paper.
-/

noncomputable section

open Real Finset Module Submodule New New.Data

namespace TwinLadder

/-- **Proposition 4.2 (main inequality).** `m · rem ≤ f a log⁵ b`. -/
theorem main_inequality {P : Parameters} (D : Data P) :
    D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5 := by
  -- Step 1 (the family). Import J3.
  obtain ⟨h_dim_pos, t, ht_card, h_fill⟩ : 0 < D.targetDim ∧ ∃ t : Finset D.chosenGL,
      #t * finrank ℂ D.ramifiedSourceForms ≤ 5 * D.targetDim * log (1 + 2 * D.b ^ 2) ∧
      (1 - 4 / D.b ^ 2) * D.targetDim ≤ finrank ℂ ↥(⨆ g ∈ t, (D.normalizedPoincare g).range) :=
    D.enough_forms
  let loss : ℝ := D.f * D.a * D.logB ^ 4
  let logNormSq : ℝ := D.mainAmount - D.m * D.totalRemainder + loss
  let indexPerDim : ℝ := 10 * log (1 + 2 * D.b ^ 2) * D.errorUnit
  let short : Set D.ramifiedSourceForms :=
    {φ ∈ D.integralRamified | ∀ (g : D.chosenGL) (σ : ℂ ≃+* ℂ),
      (D.Θ 1 (D.normalizedPoincare g φ)).normSqAt σ ≤ exp logNormSq}
  -- Import J1.
  have h_span : span ℂ short = ⊤ := D.span_short_integralRamified_eq_top
  obtain ⟨n, y, h_indep, h_many, hy⟩ : ∃ (n : ℕ) (y : Fin n → D.targetForms),
      LinearIndependent ℂ y ∧ (1 - 4 / D.b ^ 2) * D.targetDim ≤ n ∧
      ∀ i : Fin n, ∃ g ∈ t, y i ∈ D.normalizedPoincare g '' short := by
    let images : Set D.targetForms := ⋃ g ∈ t, D.normalizedPoincare g '' short
    have span_eq : span ℂ images = ⨆ g ∈ t, (D.normalizedPoincare g).range := by
      simp only [images, span_iUnion₂, span_image, h_span, Submodule.map_top]
    obtain ⟨y, hy_mem, -, h_indep⟩ := exists_fun_fin_finrank_span_eq ℂ images
    refine ⟨finrank ℂ (span ℂ images), y, h_indep, by rwa [span_eq], fun i ↦ ?_⟩
    simpa only [images, Set.mem_iUnion, exists_prop] using hy_mem i
  have hn_le : (n : ℝ) ≤ D.targetDim := by simpa using h_indep.fintype_card_le_finrank
  -- Step 2 (upper bound for the covolume): Hadamard (Lemma 2.9), and Import J8 (i).
  have h_cov : D.targetLattice.CovolumeLe y (n * logNormSq) := by
    refine covolumeLe_of_normSqAt_le' fun i σ ↦ ?_
    obtain ⟨g, -, φ, ⟨-, hφ_short⟩, hφ_eq⟩ := hy i
    rw [normSqAt_targetLattice, ← hφ_eq]
    exact hφ_short g σ
  -- Step 3 (upper bound for the index): Import J2.
  have h_errorUnit_nonneg : 0 ≤ D.errorUnit := Sizes.errorUnit_nonneg D
  have h_index : D.targetLattice.IndexLe y (D.targetDim * indexPerDim) := by
    have hy_int (i : Fin n) : ∃ g ∈ t, y i ∈ D.normalizedPoincare g '' D.integralRamified := by
      obtain ⟨g, hg, φ, ⟨hφ_int, -⟩, hφ_eq⟩ := hy i
      exact ⟨g, hg, φ, hφ_int, hφ_eq⟩
    refine (D.indexLe_normalizedPoincare t hy_int).mono ?_
    calc #t * finrank ℂ D.ramifiedSourceForms * (2 * D.errorUnit)
        ≤ 5 * D.targetDim * log (1 + 2 * D.b ^ 2) * (2 * D.errorUnit) := by grw [ht_card]
      _ = D.targetDim * indexPerDim := by ring
  -- Step 4 (lower bound): Import J4.
  have h_long :
      D.targetDim * (D.mainAmount - 3 * loss) ≤ n * logNormSq + 2 * (D.targetDim * indexPerDim) :=
    integral_forms_long h_indep h_many h_index h_cov
  -- Step 5 (the main amount cancels): Import J8 (h).
  have h_loss_nonneg : 0 ≤ loss := Sizes.loss_nonneg D
  have h_main : n * (D.mainAmount + loss) ≤ D.targetDim * (D.mainAmount + loss) :=
    mul_le_mul_of_nonneg_right hn_le (add_nonneg D.mainAmount_nonneg h_loss_nonneg)
  let err : ℝ := 4 * loss + 2 * indexPerDim
  have h_err_nonneg : 0 ≤ err :=
    add_nonneg (mul_nonneg (by norm_num) h_loss_nonneg)
      (mul_nonneg (by norm_num) (mul_nonneg (mul_nonneg (by norm_num)
        (Sizes.log_one_add_nonneg D)) h_errorUnit_nonneg))
  have h_both : n * (D.m * D.totalRemainder) ≤ D.targetDim * err := by
    simp only [logNormSq, err] at h_long ⊢
    linarith [h_long, h_main]
  -- Step 6 (division by `n ≥ dim / 2 > 0`).
  have h_half : (D.targetDim : ℝ) ≤ n * 2 := by
    have h_share : 4 / D.b ^ 2 ≤ 1 / 2 := Sizes.four_div_b_sq_le D
    calc (D.targetDim : ℝ) = (1 - 1 / 2) * D.targetDim * 2 := by ring
      _ ≤ (1 - 4 / D.b ^ 2) * D.targetDim * 2 := by grw [h_share]
      _ ≤ n * 2 := by grw [h_many]
  have hn_pos : (0 : ℝ) < n :=
    pos_of_mul_pos_left ((Nat.cast_pos.2 h_dim_pos).trans_le h_half) zero_le_two
  have h_err : 2 * err ≤ D.f * D.a * D.logB ^ 5 := by
    have h := Sizes.err_le D
    simp only [err, indexPerDim, loss]
    linarith
  refine le_of_mul_le_mul_left ?_ hn_pos
  calc n * (D.m * D.totalRemainder) ≤ D.targetDim * err := h_both
    _ ≤ n * 2 * err := by grw [h_half]
    _ = n * (2 * err) := by ring
    _ ≤ n * (D.f * D.a * D.logB ^ 5) := by grw [h_err]

end TwinLadder
