import TwinLadder.Ladder
import TwinLadder.Sizes

/-!
# The remainder identity (paper, Proposition 4.3)

`totalRemainder_eq'` has the statement of grh-lean's `New.Data.totalRemainder_eq`. It is proved
here from the Imports J8 (d), (f), (g) (`cast_weight`, `f_eq_card_aPlaces_mul`,
`card_filter_mem_bPlaces`), the sizes, and the ramp form of the remainder (`ramp_form`).
-/

noncomputable section

open Real Finset New

namespace TwinLadder

/-- The ladder `μ_{d,q}` is the sub-ladder of `μ_{d,1}` on the rungs `n ≡ 1` modulo `q`
(Definition 2.4 (i)). -/
lemma ladderWeight_eq_ite {d : ℕ} [Fact d.Prime] {q : ℕ} (n : ℕ) :
    lambdaKResidueClass d q n = if (n : ZMod q) = 1 then lambdaKResidueClass d 1 n else 0 := by
  simp [lambdaKResidueClass, ArithmeticFunction.vonMangoldt.residueClass, Set.indicator,
    Subsingleton.elim (n : ZMod 1) 1]

variable {P : Parameters} (D : Data P)

/-- Step 1 (one rung). -/
lemma one_rung (n : ℕ) :
    ∑ τ ∈ D.aPlaces, lambdaKResidueClass P.d 1 n * (D.a / n - D.weight (D.placeOfInt (-n) * τ) : ℝ)⁺
      =
      #D.aPlaces * (lambdaKResidueClass P.d 1 n * (D.a / n - D.a / D.x₁ : ℝ)⁺) +
        #D.bPlaces * (lambdaKResidueClass P.d P.q₀ n * (D.a / n - D.a / D.x : ℝ)⁺ -
          lambdaKResidueClass P.d P.q₀ n * (D.a / n - D.a / D.x₁ : ℝ)⁺) := by
  have h_term (σ : D.Φ) : (D.a / n - D.weight σ : ℝ)⁺ = (D.a / n - D.a / D.x₁ : ℝ)⁺ +
      if σ ∈ D.bPlaces then (D.a / n - D.a / D.x : ℝ)⁺ - (D.a / n - D.a / D.x₁ : ℝ)⁺ else 0 := by
    rw [D.cast_weight]
    split_ifs <;> ring
  have h_sum : ∑ τ ∈ D.aPlaces, (D.a / n - D.weight (D.placeOfInt (-n) * τ) : ℝ)⁺ =
      #D.aPlaces * (D.a / n - D.a / D.x₁ : ℝ)⁺ +
        #{τ ∈ D.aPlaces | D.placeOfInt (-n) * τ ∈ D.bPlaces} *
        ((D.a / n - D.a / D.x : ℝ)⁺ - (D.a / n - D.a / D.x₁ : ℝ)⁺) := by
    simp only [h_term, sum_add_distrib, ← sum_filter, sum_const, nsmul_eq_mul]
  rw [← mul_sum, h_sum, D.card_filter_mem_bPlaces, ladderWeight_eq_ite (q := P.q₀)]
  split_ifs <;> simp [mul_add, mul_sub, mul_left_comm]

/-- Step 2 (the ladder response at two points). -/
lemma sum_aPlaces_primeSum' :
    ∑ τ ∈ D.aPlaces, D.primeSum D.a τ =
      D.a * (#D.bPlaces * (primeRemainder P.d P.q₀ D.x - primeRemainder P.d P.q₀ D.x₁) +
          #D.aPlaces * primeRemainder P.d 1 D.x₁) +
        D.a * (#D.aPlaces * (D.logX₁ + (logDerivMean P.d 1 1).re) +
          #D.bPlaces * ((D.logX - D.logX₁) / P.q₀.totient)) := by
  simp only [New.Data.primeSum]
  rw [sum_comm, sum_congr rfl fun n _ ↦ one_rung D n]
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum]
  rw [ramp_form (q := 1) D.a (exp_pos D.logX₁) (Sizes.x₁_le_a D),
    ramp_form (q := P.q₀) D.a (exp_pos D.logX) (Sizes.x_le_a D),
    ramp_form (q := P.q₀) D.a (exp_pos D.logX₁) (Sizes.x₁_le_a D),
    log_exp D.logX, log_exp D.logX₁, Nat.totient_one, Nat.cast_one]
  ring

/-- Step 3 (the sum of the logarithms of the weights). -/
lemma sum_log_weight' :
    ∑ τ : D.Φ, log (D.weight τ) = D.f * (log D.a - D.logX₁) - #D.bPlaces * (D.logX - D.logX₁) := by
  have h_log (τ : D.Φ) :
      log (D.weight τ) = log D.a - D.logX₁ - if τ ∈ D.bPlaces then D.logX - D.logX₁ else 0 := by
    rw [D.cast_weight]
    split_ifs <;> simp [log_div, (Sizes.a_pos D).ne']
  simp [h_log, sum_sub_distrib, mul_sub]

/-- Step 3 (the expected value). -/
lemma card_aPlaces_mul_mainPrimeSum' :
    #D.aPlaces * D.mainPrimeSum =
      D.a * (#D.aPlaces * (D.logX₁ + (logDerivMean P.d 1 1).re) +
        #D.bPlaces * ((D.logX - D.logX₁) / P.q₀.totient)) := by
  have hf : (#D.aPlaces * P.q₀.totient : ℝ) ≠ 0 := by
    rw [← Nat.cast_mul, ← D.f_eq_card_aPlaces_mul]
    exact (Sizes.f_pos D).ne'
  rw [New.Data.mainPrimeSum, sum_log_weight', D.f_eq_card_aPlaces_mul, Nat.cast_mul]
  field [left_ne_zero_of_mul hf, right_ne_zero_of_mul hf]

/-- **Proposition 4.3 (remainder identity).**
`rem = a (#Φ_b (R_{q₀}(x) - R_{q₀}(x₁)) + #Φ_a R₁(x₁))`. -/
theorem totalRemainder_eq' :
    D.totalRemainder =
      D.a * (#D.bPlaces * (primeRemainder P.d P.q₀ D.x - primeRemainder P.d P.q₀ D.x₁) +
        #D.aPlaces * primeRemainder P.d 1 D.x₁) := by
  rw [New.Data.totalRemainder, sum_sub_distrib, sum_const, nsmul_eq_mul, sum_aPlaces_primeSum',
    card_aPlaces_mul_mainPrimeSum', add_sub_cancel_right]

end TwinLadder
