import New.Reduction.Lattices.TwistedLattice

/-!
# Gram positivity and Hadamard's inequality (paper, Lemma 2.6 (ii) and Lemma 2.9)

* `hadamard`: for a positive semidefinite Hermitian matrix `M`, `|det M| ≤ ∏ M_ii`. The proof is
  the one of the paper: if a diagonal entry vanishes, a column vanishes; otherwise the matrix is
  normalised to diagonal `1`, its eigenvalues are non-negative with sum `n`, and the inequality
  of the arithmetic and geometric means gives `det ≤ 1`.
* `covolumeLe_of_normSqAt_le'`: Lemma 2.9, with the statement of grh-lean's
  `New.TwistedLattice.covolumeLe_of_normSqAt_le`. grh-lean's library lemma
  `New.hadamard_det_inequality` (proved there through Fischer's inequality) is not used.
-/

noncomputable section

open Matrix Finset ComplexOrder

namespace TwinLadder

/-- Arithmetic and geometric means: non-negative reals with sum `n` have product at most `1`. -/
lemma prod_le_one_of_sum_eq {n : ℕ} {l : Fin n → ℝ} (h0 : ∀ i, 0 ≤ l i) (hsum : ∑ i, l i = n) :
    ∏ i, l i ≤ 1 := by
  obtain rfl | hn := Nat.eq_zero_or_pos n
  · rw [Fin.prod_univ_zero]
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have h1 := Real.geom_mean_le_arith_mean_weighted univ (fun _ : Fin n ↦ (1 / n : ℝ)) l
    (fun _ _ ↦ by positivity) (by simp [hn'.ne']) (fun i _ ↦ h0 i)
  rw [← mul_sum, hsum, one_div, inv_mul_cancel₀ hn'.ne',
    Real.finsetProd_rpow _ _ (fun i _ ↦ h0 i)] at h1
  by_contra hlt
  rw [not_le] at hlt
  have h2 := Real.one_lt_rpow hlt (inv_pos.2 hn')
  linarith

/-- **Lemma 2.6 (ii) (Hadamard's inequality).** -/
theorem hadamard {n : ℕ} {M : Matrix (Fin n) (Fin n) ℂ} (hM : M.PosSemidef) :
    ‖M.det‖ ≤ ∏ i, ‖M i i‖ := by
  by_cases h0 : ∃ i, M i i = 0
  · -- A vanishing diagonal entry: the column vanishes.
    obtain ⟨i, hi⟩ := h0
    have hcol : M *ᵥ (Pi.single i 1) = 0 := by
      refine hM.dotProduct_mulVec_zero_iff.1 ?_
      simpa using hi
    have hdet : M.det = 0 := det_eq_zero_of_column_eq_zero i fun k ↦ by
      have h1 := congrFun hcol k
      simpa using h1
    rw [hdet, norm_zero]
    exact prod_nonneg fun _ _ ↦ norm_nonneg _
  · rw [not_exists] at h0
    have hdiag_nonneg : ∀ i, 0 ≤ M i i := fun i ↦ hM.diag_nonneg
    have hre : ∀ i, 0 ≤ (M i i).re := fun i ↦ (Complex.nonneg_iff.1 (hdiag_nonneg i)).1
    have hdiag : ∀ i, M i i = ((M i i).re : ℂ) := fun i ↦
      Complex.ext (by simp) (by simpa using (Complex.nonneg_iff.1 (hdiag_nonneg i)).2.symm)
    have ha : ∀ i, 0 < (M i i).re := fun i ↦ lt_of_le_of_ne (hre i) fun h ↦ h0 i (by
      rw [hdiag i, ← h, Complex.ofReal_zero])
    -- Normalisation to diagonal `1`.
    let dv : Fin n → ℝ := fun i ↦ (Real.sqrt (M i i).re)⁻¹
    have hdv_pos : ∀ i, 0 < dv i := fun i ↦ inv_pos.2 (Real.sqrt_pos.2 (ha i))
    have hdv_sq : ∀ i, dv i * (M i i).re * dv i = 1 := fun i ↦ by
      have h1 : Real.sqrt (M i i).re * Real.sqrt (M i i).re = (M i i).re :=
        Real.mul_self_sqrt (hre i)
      have h2 : Real.sqrt (M i i).re ≠ 0 := (Real.sqrt_pos.2 (ha i)).ne'
      simp only [dv]
      field_simp
      nlinarith
    let D : Matrix (Fin n) (Fin n) ℂ := diagonal fun i ↦ (dv i : ℂ)
    have hDH : Dᴴ = D := by
      simp only [D, diagonal_conjTranspose]
      congr 1
      ext i
      simp
    obtain ⟨N, hN_def⟩ : ∃ N, N = D * M * D := ⟨_, rfl⟩
    have hN : N.PosSemidef := by
      have h1 := hM.conjTranspose_mul_mul_same D
      rwa [hDH, ← hN_def] at h1
    have hNdiag : ∀ i, N i i = 1 := fun i ↦ by
      rw [hN_def]
      simp only [D, diagonal_mul, mul_diagonal]
      rw [hdiag i]
      exact_mod_cast hdv_sq i
    have htr : N.trace = n := by
      simp [Matrix.trace, hNdiag]
    -- Eigenvalues: non-negative, with sum `n`.
    have hsum : ∑ i, hN.1.eigenvalues i = n := by
      have h1 : N.trace = ∑ i, (hN.1.eigenvalues i : ℂ) := by
        simp [trace_eq_sum_roots_charpoly_of_splits hN.1.splits_charpoly,
          hN.1.roots_charpoly_eq_eigenvalues, List.sum_ofFn]
      rw [htr] at h1
      exact_mod_cast h1.symm
    have hprod : ∏ i, hN.1.eigenvalues i ≤ 1 :=
      prod_le_one_of_sum_eq (fun i ↦ hN.eigenvalues_nonneg i) hsum
    have hdetN_le : ‖N.det‖ ≤ 1 := by
      rw [hN.1.det_eq_prod_eigenvalues, norm_prod]
      calc ∏ i, ‖((hN.1.eigenvalues i : ℝ) : ℂ)‖ = ∏ i, hN.1.eigenvalues i :=
            prod_congr rfl fun i _ ↦ by
              rw [Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (hN.eigenvalues_nonneg i)]
        _ ≤ 1 := hprod
    -- Back to `M`.
    obtain ⟨c, hc_def⟩ : ∃ c : ℝ, c = ∏ i, dv i := ⟨_, rfl⟩
    have hc_pos : 0 < c := by
      rw [hc_def]
      exact prod_pos fun i _ ↦ hdv_pos i
    have hDdet : D.det = (c : ℂ) := by
      simp [D, det_diagonal, hc_def]
    have hdetN : ‖N.det‖ = c ^ 2 * ‖M.det‖ := by
      rw [hN_def, det_mul, det_mul, hDdet, norm_mul, norm_mul, Complex.norm_real,
        Real.norm_eq_abs, abs_of_pos hc_pos]
      ring
    have hc : c ^ 2 * ∏ i, (M i i).re = 1 := by
      rw [hc_def, ← prod_pow, ← prod_mul_distrib]
      refine prod_eq_one fun i _ ↦ ?_
      have h1 := hdv_sq i
      nlinarith
    have hnorm_diag : ∀ i, ‖M i i‖ = (M i i).re := fun i ↦ by
      conv_lhs => rw [hdiag i]
      rw [Complex.norm_real, Real.norm_eq_abs, abs_of_pos (ha i)]
    have hP_pos : 0 < ∏ i, (M i i).re := prod_pos fun i _ ↦ ha i
    calc ‖M.det‖ = c ^ 2 * (∏ i, (M i i).re) * ‖M.det‖ := by rw [hc, one_mul]
      _ = ‖N.det‖ * ∏ i, (M i i).re := by rw [hdetN]; ring
      _ ≤ 1 * ∏ i, (M i i).re := mul_le_mul_of_nonneg_right hdetN_le hP_pos.le
      _ = ∏ i, ‖M i i‖ := by
        rw [one_mul]
        exact prod_congr rfl fun i _ ↦ (hnorm_diag i).symm

open New in
/-- The Gram matrix of a family for a positive semidefinite form is positive semidefinite:
`M = Vᴴ Γ V` (proof of Lemma 2.9). -/
lemma posSemidef_formGram' {I : Type} [Fintype I] {G : Matrix I I ℂ} {n : ℕ} (hG : G.PosSemidef)
    (v : Fin n → I → ℂ) : (formGram G v).PosSemidef := by
  have h_eq : formGram G v = (of v)ᵀᴴ * G * (of v)ᵀ := by
    rw [Matrix.mul_assoc]
    ext i k
    simp [formGram, mul_apply, dotProduct, mulVec]
  rw [h_eq]
  exact hG.conjTranspose_mul_mul_same _

open New in
/-- **Lemma 2.9 (Hadamard's inequality for the covolume).** If `‖Θ₁ z_i‖_σ² ≤ exp h` for all `i`
and all `σ`, then `z_1, …, z_n` has covolume at most `n h`. -/
theorem covolumeLe_of_normSqAt_le' {V T : Type} [AddCommGroup V] [Module ℂ V] [One T]
    {L : TwistedLattice V T} {n : ℕ} {z : Fin n → V} {h : ℝ}
    (hz : ∀ (i : Fin n) (σ : ℂ ≃+* ℂ), L.normSqAt (z i) σ ≤ Real.exp h) :
    L.CovolumeLe z (n * h) := by
  intro σ
  have hG : (L.gramMatrix.map (↑) : Matrix L.Coord L.Coord ℂ).PosSemidef :=
    L.posDef_gramMatrix.posSemidef
  calc ‖(formGram (L.gramMatrix.map (↑)) (L.conjCoord σ ∘ z)).det‖
      ≤ ∏ i : Fin n, ‖formGram (L.gramMatrix.map (↑)) (L.conjCoord σ ∘ z) i i‖ :=
        hadamard (posSemidef_formGram' hG _)
    _ ≤ ∏ _i : Fin n, Real.exp h := by
        gcongr with i
        have h1 := hz i σ
        simpa [formGram, TwistedLattice.normSqAt,
          Complex.re_eq_norm.mpr (hG.dotProduct_mulVec_nonneg (L.conjCoord σ (z i)))] using h1
    _ = Real.exp (n * h) := by rw [Fin.prod_const, Real.exp_nat_mul]

end TwinLadder
