import New.Reduction.Zeros.PrimeError

/-!
# Ladder, ramp, response (paper, Section 2.1)

* `ramp`, `response`: Definition 2.1.
* `ramp_identity`: Lemma 2.2.
* `centredResponse`, `response_log_eq`: Definition 2.4 and equation (2.1), which tie the ladder
  `μ_{d,q}` with weights `New.lambdaKResidueClass d q` to `New.primeRemainder d q`.
* `ramp_form`: Corollary 2.5 (the statement of grh-lean's `primeRemainder_eq_sum`, in the form of
  `sum_lambdaKResidueClass_mul_posPart`); proved here from the ramp identity.
-/

noncomputable section

open Finset Real

namespace TwinLadder

/-- The ramp `E(τ) = (e^τ - 1)⁺`. -/
def ramp (τ : ℝ) : ℝ := (Real.exp τ - 1)⁺

/-- The response `(E * ν)(τ) = ∑_{n ≤ e^τ} w(n) E(τ - log n)` of the ladder
`ν = ∑ w(n) δ_{log n}`. -/
def response (w : ℕ → ℝ) (τ : ℝ) : ℝ :=
  ∑ n ∈ Icc 1 ⌊Real.exp τ⌋₊, w n * ramp (τ - Real.log n)

lemma mul_posPart {c : ℝ} (hc : 0 ≤ c) (a : ℝ) : c * a⁺ = (c * a)⁺ := by
  rw [posPart_def, posPart_def, mul_max_of_nonneg _ _ hc, mul_zero]

/-- The ramp vanishes at `τ - log n` when `e^τ < n`. -/
lemma ramp_sub_log_eq_zero {τ : ℝ} {n : ℕ} (hn : Real.exp τ < n) : ramp (τ - Real.log n) = 0 := by
  have hn_pos : (0 : ℝ) < n := (Real.exp_pos τ).trans hn
  rw [ramp, Real.exp_sub, Real.exp_log hn_pos]
  exact posPart_of_nonpos (sub_nonpos.2 ((div_le_one hn_pos).2 hn.le))

/-- The response is a finite sum; any cut-off `A ≥ ⌊e^τ⌋` gives the same value. -/
lemma response_eq_sum (w : ℕ → ℝ) (τ : ℝ) {A : ℕ} (hA : ⌊Real.exp τ⌋₊ ≤ A) :
    response w τ = ∑ n ∈ Icc 1 A, w n * ramp (τ - Real.log n) := by
  refine sum_subset (Icc_subset_Icc_right hA) fun n hn hn' ↦ ?_
  have hlt : Real.exp τ < n := by
    refine Nat.lt_of_floor_lt ?_
    simp only [mem_Icc, not_and, not_le] at hn hn'
    exact hn' hn.1
  rw [ramp_sub_log_eq_zero hlt, mul_zero]

/-- **Lemma 2.2 (ramp identity).** For `y > 0`, `κ > 0` and a natural number `A ≥ y / κ`,
`∑_{n ≤ A} w(n) (y / n - κ)⁺ = κ (E * ν)(log (y / κ))`. -/
theorem ramp_identity (w : ℕ → ℝ) {y κ : ℝ} (hy : 0 < y) (hκ : 0 < κ) {A : ℕ} (hA : y / κ ≤ A) :
    ∑ n ∈ Icc 1 A, w n * (y / n - κ)⁺ = κ * response w (Real.log (y / κ)) := by
  have hyκ : 0 < y / κ := div_pos hy hκ
  rw [response_eq_sum w _ (A := A) (by rw [Real.exp_log hyκ]; exact Nat.floor_le_of_le hA), mul_sum]
  refine sum_congr rfl fun n hn ↦ ?_
  have hn_pos : (0 : ℝ) < n := by exact_mod_cast (mem_Icc.1 hn).1
  rw [ramp, Real.exp_sub, Real.exp_log hyκ, Real.exp_log hn_pos, mul_left_comm, mul_posPart hκ.le]
  congr 2
  field_simp

variable (d : ℕ) [Fact d.Prime] (q : ℕ) [NeZero q]

/-- The centred response `g_{d,q}(τ) = e^τ R_{d,q}(e^τ)` of Definition 2.4 (iii). -/
def centredResponse (τ : ℝ) : ℝ := Real.exp τ * New.primeRemainder d q (Real.exp τ)

variable {d q}

/-- **Equation (2.1), second form.** The response of the ladder `μ_{d,q}`, whose weights are
`New.lambdaKResidueClass d q`, at `log z` is `z (R_{d,q}(z) + log z / φ(q) + c_{d,q})`. -/
theorem response_log_eq {z : ℝ} (hz : 0 < z) :
    response (New.lambdaKResidueClass d q) (Real.log z) =
      z * (New.primeRemainder d q z + Real.log z / (q.totient : ℝ) +
        (New.logDerivMean d q 1).re) := by
  have h1 : New.primeRemainder d q z + Real.log z / (q.totient : ℝ) + (New.logDerivMean d q 1).re
      = New.lambdaKSum d q 0 z - New.lambdaKSum d q 1 z := by
    rw [New.primeRemainder]; ring
  rw [h1, response, Real.exp_log hz, New.lambdaKSum, New.lambdaKSum, mul_sub]
  simp only [pow_zero, pow_one, div_one, mul_one]
  rw [mul_div_cancel₀ _ hz.ne', mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl fun n hn ↦ ?_
  have hn_pos : (0 : ℝ) < n := by exact_mod_cast (mem_Icc.1 hn).1
  have hn_le : (n : ℝ) ≤ z := (Nat.le_floor_iff hz.le).1 (mem_Icc.1 hn).2
  rw [ramp, Real.exp_sub, Real.exp_log hz, Real.exp_log hn_pos,
    posPart_of_nonneg (sub_nonneg.2 ((one_le_div hn_pos).2 hn_le))]
  field_simp

/-- **Equation (2.1), first form.** `g_{d,q}(τ) = (E * μ_{d,q})(τ) - τ e^τ / φ(q) - c_{d,q} e^τ`. -/
theorem centredResponse_eq (τ : ℝ) :
    centredResponse d q τ = response (New.lambdaKResidueClass d q) τ -
      τ * Real.exp τ / (q.totient : ℝ) - (New.logDerivMean d q 1).re * Real.exp τ := by
  have h := response_log_eq (d := d) (q := q) (Real.exp_pos τ)
  rw [Real.log_exp] at h
  rw [h, centredResponse]
  ring

/-- **Corollary 2.5 (ramp form of the remainder).** For a natural number `A` and `0 < z ≤ A`,
`∑_{n ≤ A} λ_{d,q}(n) (A / n - A / z)⁺ = A (R_{d,q}(z) + log z / φ(q) + c_{d,q})`. -/
theorem ramp_form (A : ℕ) {z : ℝ} (hz : 0 < z) (hzA : z ≤ A) :
    ∑ n ∈ Icc 1 A, New.lambdaKResidueClass d q n * ((A : ℝ) / n - A / z)⁺ =
      A * (New.primeRemainder d q z + Real.log z / (q.totient : ℝ) +
        (New.logDerivMean d q 1).re) := by
  have hA : (0 : ℝ) < A := hz.trans_le hzA
  have hquot : (A : ℝ) / (A / z) = z := by field_simp
  rw [ramp_identity _ hA (div_pos hA hz) (A := A) (by rw [hquot]; exact hzA), hquot,
    response_log_eq hz]
  field_simp

end TwinLadder
