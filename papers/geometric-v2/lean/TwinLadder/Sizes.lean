import New.Reduction.PrimeSums

/-!
# Sizes (paper, Proposition 4.1)

Proved from the Imports J8 (a)-(f): `Data.scale_inequalities`, `Data.le_constantBound`,
`Data.cast_a`, `Data.card_aPlaces`, `Data.f_eq_card_aPlaces_mul`, and from the fields `m_mem`,
`towerDeg_le_card_bPlaces_mul` of the structure `New.Data` (items (D2), (D4) of Definition 3.2).
grh-lean's `HasLogBound` machinery (`New.Reduction.Data.Sizes`) is not used.
-/

noncomputable section

open Real Finset New

namespace TwinLadder.Sizes

variable {P : Parameters} (D : Data P)

/-- `log log b ≥ 127` (in fact `≥ 64 · 10¹²`). -/
lemma log_logB_ge : (127 : ℝ) ≤ Real.log D.logB := by
  have h := D.scale_inequalities.1
  have hc := (New.Data.le_constantBound (P := P)).1
  norm_num at h
  linarith

lemma logX_pos : 0 < D.logX := by
  have h := D.scale_inequalities.2.1
  have h' := log_logB_ge D
  linarith

lemma logX₁_pos : 0 < D.logX₁ := by
  have h := D.scale_inequalities.2.2.1
  have h' := logX_pos D
  norm_num at h
  linarith

lemma logX₁_le_logB : D.logX₁ ≤ D.logB := by
  have h := D.scale_inequalities.2.2.2.1
  have h' := logX₁_pos D
  norm_num at h
  linarith

lemma logB_pos : 0 < D.logB := (logX₁_pos D).trans_le (logX₁_le_logB D)

/-- (i) `log b ≥ 128`. -/
lemma logB_ge : (128 : ℝ) ≤ D.logB := by
  have h := Real.add_one_le_exp (Real.log D.logB)
  rw [Real.exp_log (logB_pos D)] at h
  linarith [log_logB_ge D]

lemma b_ge : (129 : ℝ) ≤ D.b := by
  have h := Real.add_one_le_exp D.logB
  have h' := logB_ge D
  change (129 : ℝ) ≤ Real.exp D.logB
  linarith

lemma one_le_b : 1 ≤ D.b := by linarith [b_ge D]

/-- (i) `4 / b² ≤ 1 / 2`. -/
lemma four_div_b_sq_le : 4 / D.b ^ 2 ≤ 1 / 2 := by
  have hb := b_ge D
  have hb2 : (0 : ℝ) < D.b ^ 2 := by positivity
  rw [div_le_iff₀ hb2]
  nlinarith

/-- (i) `log (1 + 2 b²) ≤ 3 log b`. -/
lemma log_one_add_le : Real.log (1 + 2 * D.b ^ 2) ≤ 3 * D.logB := by
  have hb := b_ge D
  have hb2 : (1 : ℝ) ≤ D.b ^ 2 := by nlinarith
  have hexp : Real.exp (3 * D.logB) = D.b ^ 3 := by
    simpa using Real.exp_nat_mul D.logB 3
  have h1 : 1 + 2 * D.b ^ 2 ≤ Real.exp (3 * D.logB) := by
    rw [hexp]
    nlinarith [mul_le_mul_of_nonneg_right hb (sq_nonneg D.b)]
  calc Real.log (1 + 2 * D.b ^ 2) ≤ Real.log (Real.exp (3 * D.logB)) :=
        Real.log_le_log (by positivity) h1
    _ = 3 * D.logB := Real.log_exp _

lemma log_one_add_nonneg : 0 ≤ Real.log (1 + 2 * D.b ^ 2) :=
  Real.log_nonneg (by nlinarith [sq_nonneg D.b])

/-- (ii) `x ≥ 1`. -/
lemma one_le_x : 1 ≤ D.x := Real.one_le_exp (logX_pos D).le

/-- (ii) `x₁ ≤ b`. -/
lemma x₁_le_b : D.x₁ ≤ D.b := Real.exp_le_exp.2 (logX₁_le_logB D)

/-- (ii) `a = x b > 0`. -/
lemma a_pos : (0 : ℝ) < D.a := by
  rw [D.cast_a]
  exact mul_pos (Real.exp_pos _) (Real.exp_pos _)

/-- (ii) `x ≤ a`. -/
lemma x_le_a : D.x ≤ D.a := by
  rw [D.cast_a]
  exact le_mul_of_one_le_right (Real.exp_pos _).le (one_le_b D)

/-- (ii) `x₁ ≤ a`. -/
lemma x₁_le_a : D.x₁ ≤ D.a := by
  rw [D.cast_a]
  exact (x₁_le_b D).trans (le_mul_of_one_le_left (Real.exp_pos _).le (one_le_x D))

/-- (iii) `m ≥ √x`. -/
lemma sqrt_x_le_m : Real.exp (D.logX / 2) ≤ D.m := D.m_mem.1

lemma m_pos : (0 : ℝ) < D.m := (Real.exp_pos _).trans_le (sqrt_x_le_m D)

/-- The unit element is an `a`-place. -/
lemma one_mem_aPlaces : (1 : D.Φ) ∈ D.aPlaces := by
  simp [New.Data.aPlaces]

/-- (iv) `#Φ_a ≥ 1`. -/
lemma card_aPlaces_pos : 0 < #D.aPlaces := Finset.card_pos.2 ⟨1, one_mem_aPlaces D⟩

/-- (iv) `#Φ_a ≤ #Φ_b · log b`. -/
lemma card_aPlaces_le : (#D.aPlaces : ℝ) ≤ #D.bPlaces * D.logB := by
  rw [D.card_aPlaces]
  exact D.towerDeg_le_card_bPlaces_mul

/-- (iv) `#Φ_b ≥ 1`. -/
lemma card_bPlaces_pos : (0 : ℝ) < #D.bPlaces := by
  have h1 : (0 : ℝ) < #D.aPlaces := by exact_mod_cast card_aPlaces_pos D
  have h2 := card_aPlaces_le D
  by_contra h
  have h3 : (#D.bPlaces : ℝ) * D.logB ≤ 0 :=
    mul_nonpos_of_nonpos_of_nonneg (not_lt.1 h) (logB_pos D).le
  linarith

/-- (iv) `f ≥ 1`. -/
lemma f_pos : (0 : ℝ) < D.f := by
  rw [D.f_eq_card_aPlaces_mul]
  push_cast
  exact mul_pos (by exact_mod_cast card_aPlaces_pos D)
    (by exact_mod_cast Nat.totient_pos.2 (NeZero.pos P.q₀))

lemma loss_nonneg : (0 : ℝ) ≤ D.f * D.a * D.logB ^ 4 :=
  mul_nonneg (mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) (pow_nonneg (logB_pos D).le 4)

lemma errorUnit_nonneg : (0 : ℝ) ≤ D.errorUnit :=
  mul_nonneg (mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)) (pow_nonneg (logB_pos D).le 3)

/-- (v) `2 (4 f a log⁴ b + 20 log (1 + 2 b²) f a log³ b) ≤ f a log⁵ b`. -/
lemma err_le :
    2 * (4 * (D.f * D.a * D.logB ^ 4) + 20 * Real.log (1 + 2 * D.b ^ 2) * D.errorUnit) ≤
      D.f * D.a * D.logB ^ 5 := by
  have hL := logB_ge D
  have hlog := log_one_add_le D
  have hF : (0 : ℝ) ≤ D.f * D.a := mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)
  have hL3 : 0 ≤ D.logB ^ 3 := pow_nonneg (logB_pos D).le 3
  have hL4 : 0 ≤ D.logB ^ 4 := pow_nonneg (logB_pos D).le 4
  have h1 : Real.log (1 + 2 * D.b ^ 2) * D.logB ^ 3 ≤ 3 * D.logB * D.logB ^ 3 :=
    mul_le_mul_of_nonneg_right hlog hL3
  have h2 : 128 * D.logB ^ 4 ≤ D.logB ^ 5 := by nlinarith
  calc 2 * (4 * (D.f * D.a * D.logB ^ 4) + 20 * Real.log (1 + 2 * D.b ^ 2) * D.errorUnit)
      = D.f * D.a * (8 * D.logB ^ 4 + 40 * (Real.log (1 + 2 * D.b ^ 2) * D.logB ^ 3)) := by
        change 2 * (4 * (D.f * D.a * D.logB ^ 4) +
          20 * Real.log (1 + 2 * D.b ^ 2) * ((D.f : ℝ) * D.a * D.logB ^ 3)) = _
        ring
    _ ≤ D.f * D.a * (8 * D.logB ^ 4 + 40 * (3 * D.logB * D.logB ^ 3)) := by gcongr
    _ = D.f * D.a * (128 * D.logB ^ 4) := by ring
    _ ≤ D.f * D.a * D.logB ^ 5 := mul_le_mul_of_nonneg_left h2 hF

end TwinLadder.Sizes
