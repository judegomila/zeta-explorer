import New.Reduction.Data.Existence
import New.Reduction.Zeros.PrimeNumberTheorem
import TwinLadder.MainInequality
import TwinLadder.Remainder

/-!
# The one-sided bound (paper, Section 4.4)

* `one_datum`: Proposition 4.4 (statement of grh-lean's `Data.primeRemainder_le`).
* `floor_step`: Lemma 4.5, from Chebyshev's bound (Classical fact C3, Mathlib's
  `Chebyshev.psi_le_const_mul_self`, with `C₀ = log 4 + 4`).
* `one_sided_bound`: Theorem 4.6 (statement of grh-lean's
  `New.eventually_primeRemainder_le_rpow`).

Imports used: J5 (`eventually_exists_data`), J6 (`eventually_abs_primeRemainder_le`), and, through
`main_inequality` and `totalRemainder_eq'`, J1-J4 and J8.
-/

noncomputable section

open Filter Finset Real New

namespace TwinLadder

/-- **Proposition 4.4 (one datum).**
`R_{q₀}(x) ≤ φ(q₀) log⁶ b / m + |R_{q₀}(x₁)| + log b · |R₁(x₁)|`. -/
theorem one_datum {P : Parameters} (D : Data P) :
    primeRemainder P.d P.q₀ D.x ≤ P.q₀.totient * D.logB ^ 6 / D.m +
      |primeRemainder P.d P.q₀ D.x₁| + D.logB * |primeRemainder P.d 1 D.x₁| := by
  have hm : (0 : ℝ) < D.m := Sizes.m_pos D
  have ha : (0 : ℝ) < D.a := Sizes.a_pos D
  have h_logB_pos : 0 < D.logB := Sizes.logB_pos D
  have h_aPlaces_pos : (0 : ℝ) < #D.aPlaces := by exact_mod_cast Sizes.card_aPlaces_pos D
  have h_card : (#D.aPlaces : ℝ) ≤ #D.bPlaces * D.logB := Sizes.card_aPlaces_le D
  have h_bPlaces_pos : (0 : ℝ) < #D.bPlaces := Sizes.card_bPlaces_pos D
  have h_ratio : (#D.aPlaces : ℝ) / #D.bPlaces ≤ D.logB := (div_le_iff₀' h_bPlaces_pos).2 h_card
  have h_main : D.totalRemainder ≤ D.f * D.a * D.logB ^ 5 / D.m :=
    (le_div_iff₀' hm).2 (main_inequality D)
  calc primeRemainder P.d P.q₀ D.x
      = D.totalRemainder / (D.a * #D.bPlaces) + primeRemainder P.d P.q₀ D.x₁ -
          #D.aPlaces / #D.bPlaces * primeRemainder P.d 1 D.x₁ := by
        rw [totalRemainder_eq' D]
        field
    _ ≤ D.f * D.a * D.logB ^ 5 / D.m / (D.a * #D.bPlaces) + |primeRemainder P.d P.q₀ D.x₁| +
          #D.aPlaces / #D.bPlaces * |primeRemainder P.d 1 D.x₁| := by
        grw [h_main, le_abs_self (primeRemainder P.d P.q₀ D.x₁), sub_eq_add_neg, ← mul_neg,
          neg_le_abs]
    _ = P.q₀.totient * (#D.aPlaces / #D.bPlaces * D.logB ^ 5) / D.m +
          |primeRemainder P.d P.q₀ D.x₁| +
          #D.aPlaces / #D.bPlaces * |primeRemainder P.d 1 D.x₁| := by
        rw [D.f_eq_card_aPlaces_mul, Nat.cast_mul]
        field
    _ ≤ P.q₀.totient * D.logB ^ 6 / D.m + |primeRemainder P.d P.q₀ D.x₁| +
          D.logB * |primeRemainder P.d 1 D.x₁| := by grw [h_ratio, ← pow_succ']

/-- **Lemma 4.5 (from integers to reals).** `R_q(y) - R_q(⌊y⌋) ≤ 2 C₀ / y` for `y ≥ 2`, with
Chebyshev's constant `C₀ = log 4 + 4`. -/
lemma floor_step {d : ℕ} [Fact d.Prime] {q : ℕ} [NeZero q] {y : ℝ} (hy : 2 ≤ y) :
    primeRemainder d q y - primeRemainder d q ⌊y⌋₊ ≤ 2 * (Real.log 4 + 4) / y := by
  have hy_pos : 0 < y := by linarith
  have hN_le : (⌊y⌋₊ : ℝ) ≤ y := Nat.floor_le hy_pos.le
  have hN_lt : y < ⌊y⌋₊ + 1 := Nat.lt_floor_add_one y
  have hN_pos : (0 : ℝ) < ⌊y⌋₊ := by linarith
  obtain ⟨S, hS⟩ : ∃ S : ℝ, S = ∑ n ∈ Icc 1 ⌊y⌋₊, lambdaKResidueClass d q n / n * n := ⟨_, rfl⟩
  have h0 : lambdaKSum d q 0 y = lambdaKSum d q 0 (⌊y⌋₊ : ℝ) := by
    simp only [lambdaKSum, Nat.floor_natCast, pow_zero, div_one]
  have h1y : lambdaKSum d q 1 y = S / y := by
    simp only [lambdaKSum, pow_one, hS]
  have h1N : lambdaKSum d q 1 (⌊y⌋₊ : ℝ) = S / (⌊y⌋₊ : ℝ) := by
    simp only [lambdaKSum, pow_one, Nat.floor_natCast, hS]
  have hS_nonneg : 0 ≤ S := by
    rw [hS]
    refine sum_nonneg fun n _ ↦ ?_
    have := lambdaKResidueClass_nonneg d q n
    positivity
  have hI : Icc 1 ⌊y⌋₊ = Ioc 0 ⌊y⌋₊ := by
    ext n
    simp only [mem_Icc, mem_Ioc]
    omega
  have hS_le : S ≤ 2 * ((Real.log 4 + 4) * ⌊y⌋₊) := by
    calc S ≤ ∑ n ∈ Icc 1 ⌊y⌋₊, 2 * ArithmeticFunction.vonMangoldt n := by
          rw [hS]
          refine sum_le_sum fun n hn ↦ ?_
          have hn_pos : (n : ℝ) ≠ 0 := by
            have := (mem_Icc.1 hn).1
            positivity
          rw [div_mul_cancel₀ _ hn_pos]
          exact lambdaKResidueClass_le_two_mul_vonMangoldt n
      _ = 2 * Chebyshev.psi (⌊y⌋₊ : ℝ) := by
          rw [← mul_sum, Chebyshev.psi, Nat.floor_natCast, hI]
      _ ≤ 2 * ((Real.log 4 + 4) * ⌊y⌋₊) := by
          gcongr
          exact Chebyshev.psi_le_const_mul_self (Nat.cast_nonneg _)
  have hlog : 0 ≤ (Real.log y - Real.log ⌊y⌋₊) / (q.totient : ℝ) :=
    div_nonneg (sub_nonneg.2 (Real.log_le_log hN_pos hN_le)) (Nat.cast_nonneg _)
  have key : S / (⌊y⌋₊ : ℝ) - S / y ≤ 2 * (Real.log 4 + 4) / y := by
    have h_eq : S / (⌊y⌋₊ : ℝ) - S / y = S * (y - ⌊y⌋₊) / (⌊y⌋₊ * y) := by
      field_simp
    rw [h_eq, div_le_div_iff₀ (mul_pos hN_pos hy_pos) hy_pos]
    have h1 : S * (y - ⌊y⌋₊) ≤ S * 1 := mul_le_mul_of_nonneg_left (by linarith) hS_nonneg
    have h2 := mul_le_mul_of_nonneg_right h1 hy_pos.le
    have h3 := mul_le_mul_of_nonneg_right hS_le hy_pos.le
    linarith
  calc primeRemainder d q y - primeRemainder d q ⌊y⌋₊
      = S / (⌊y⌋₊ : ℝ) - S / y - (Real.log y - Real.log ⌊y⌋₊) / (q.totient : ℝ) := by
        rw [primeRemainder, primeRemainder, h0, h1y, h1N]
        ring
    _ ≤ 2 * (Real.log 4 + 4) / y := by linarith

/-- For `y ≥ 2` and `-1 ≤ t ≤ 0`: `⌊y⌋ ^ t ≤ 2 y ^ t`, since `y / 2 ≤ ⌊y⌋`. -/
lemma floor_rpow_le {y t : ℝ} (hy : 2 ≤ y) (ht_ge : -1 ≤ t) (ht_le : t ≤ 0) :
    (⌊y⌋₊ : ℝ) ^ t ≤ 2 * y ^ t := by
  have hy_pos : 0 < y := two_pos.trans_le hy
  have h_half : y / 2 ≤ ⌊y⌋₊ := by linarith [Nat.lt_floor_add_one y]
  calc (⌊y⌋₊ : ℝ) ^ t ≤ (y / 2) ^ t := rpow_le_rpow_of_nonpos (half_pos hy_pos) h_half ht_le
    _ = y ^ t / 2 ^ t := div_rpow hy_pos.le zero_le_two t
    _ ≤ y ^ t / 2 ^ (-1 : ℝ) := by
        gcongr
        exact one_le_two
    _ = 2 * y ^ t := by
        rw [rpow_neg_one]
        field

/-- The remark after Definition 3.1: the congruence `d ≡ q₀ / 2 - 1` modulo `q₀` in the form used
by `New.Parameters`. -/
lemma dvd_and_not_dvd_of_modEq {q₀ d : ℕ} (hq₀_pos : 0 < q₀) (hq₀_even : 2 ∣ q₀)
    (hd : d ≡ q₀ / 2 - 1 [MOD q₀]) : q₀ ∣ 2 * (d + 1) ∧ ¬q₀ ∣ d + 1 := by
  obtain ⟨q, rfl⟩ := hq₀_even
  have hq : 0 < q := by omega
  have h_half : 2 * q / 2 - 1 + 1 = q := by omega
  have h1 : d + 1 ≡ q [MOD 2 * q] := by
    have h := hd.add_right 1
    rwa [h_half] at h
  constructor
  · have h2 : 2 * (d + 1) ≡ 2 * q [MOD 2 * q] := h1.mul_left 2
    have h3 : 2 * (d + 1) ≡ 0 [MOD 2 * q] := h2.trans (by simp [Nat.ModEq])
    exact (Nat.modEq_zero_iff_dvd).1 h3
  · intro hdvd
    have h3 : d + 1 ≡ 0 [MOD 2 * q] := (Nat.modEq_zero_iff_dvd).2 hdvd
    have h5 : 2 * q ∣ q := (Nat.modEq_zero_iff_dvd).1 (h1.symm.trans h3)
    have := Nat.le_of_dvd hq h5
    omega

/-- The prime of parameters is odd (remark after Definition 3.1). -/
lemma d_ne_two (P : Parameters) : P.d ≠ 2 := by
  intro h
  have h1 : 18480 ∣ 2 * (P.d + 1) := P.dvd_q₀.trans P.q₀_dvd_and_not_dvd.1
  rw [h] at h1
  omega

/-- The prime of parameters is prime to `q₀` (remark after Definition 3.1). -/
lemma coprime_q₀_d (P : Parameters) : P.q₀.Coprime P.d := by
  refine (P.d_prime.coprime_iff_not_dvd.2 fun hdvd ↦ ?_).symm
  have h1 : P.d ∣ 2 * (P.d + 1) := hdvd.trans P.q₀_dvd_and_not_dvd.1
  have h2 : P.d ∣ 2 := by
    have h_eq : 2 * (P.d + 1) = P.d * 2 + 2 := by ring
    rw [h_eq] at h1
    exact (Nat.dvd_add_right (dvd_mul_right _ _)).1 h1
  exact d_ne_two P (le_antisymm (Nat.le_of_dvd (by norm_num) h2) P.d_prime.two_le)

/-- Steps 1 and 2 of the proof of Theorem 4.6: the bound at integers,
`R_{q₀}(x) ≤ (64 φ(q₀) + 3) x ^ (-1/2 + 6 δ)` for all large integers `x`. -/
lemma eventually_at_integers (P : Parameters) {δ : ℝ} (hδ : 0 < δ) (hδ_lt : δ < 1 / 100) :
    ∀ᶠ x : ℕ in atTop,
      primeRemainder P.d P.q₀ x ≤ (64 * P.q₀.totient + 3) * (x : ℝ) ^ (-1 / 2 + 6 * δ) := by
  -- Step 1 (the second cut-off): Import J6 with `B ≥ 18 / δ`.
  obtain ⟨B, hB⟩ : ∃ B : ℕ, 18 / δ ≤ B := exists_nat_ge (18 / δ)
  have hd : P.d ≠ 2 := d_ne_two P
  have h_cop : P.q₀.Coprime P.d := coprime_q₀_d P
  obtain ⟨Y, hY⟩ : ∃ Y : ℝ, ∀ y ≥ Y,
      |primeRemainder P.d P.q₀ y| ≤ 1 / log y ^ B ∧ |primeRemainder P.d 1 y| ≤ 1 / log y ^ B :=
    eventually_atTop.1 ((eventually_abs_primeRemainder_le hd h_cop B).and
      (eventually_abs_primeRemainder_le hd P.d.coprime_one_left B))
  -- Step 2 (integers): Import J5.
  have hW : Tendsto (fun x : ℕ ↦ (x : ℝ) ^ (δ / 6)) atTop atTop :=
    (tendsto_rpow_atTop (by positivity)).comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_exists_data P hδ hδ_lt, hW.eventually_ge_atTop 2,
    hW.eventually_ge_atTop (2 * Y), eventually_ge_atTop (2 ^ B), eventually_ge_atTop 1]
    with x ⟨D, hx, _, _, _, _, hx₁_ge, _, hb_le⟩ hW2 hWY hxB hx_one
  have hx_ge : (1 : ℝ) ≤ x := mod_cast hx_one
  have hx_pos : (0 : ℝ) < x := one_pos.trans_le hx_ge
  have hx_eq : D.x = x := by rw [← hx, ← D.exp_logX]
  have hl : (x : ℝ) ^ (δ / 6) / 2 ≤ D.logX₁ := by linarith
  have hl_pos : 0 < (x : ℝ) ^ (δ / 6) / 2 := by linarith
  have hY' : Y ≤ Real.exp D.logX₁ := by linarith [Real.add_one_le_exp D.logX₁]
  have h_small : 1 / log (Real.exp D.logX₁) ^ B ≤ (x : ℝ) ^ (-2 : ℝ) := by
    have hWB : (x : ℝ) ^ (3 : ℝ) ≤ ((x : ℝ) ^ (δ / 6)) ^ B := by
      rw [← Real.rpow_mul_natCast hx_pos.le]
      refine rpow_le_rpow_of_exponent_le hx_ge ?_
      have := (div_le_iff₀ hδ).1 hB
      linarith
    have h2B : (2 : ℝ) ^ B ≤ x := by exact_mod_cast hxB
    have hx2 : (x : ℝ) ^ (-2 : ℝ) = x / (x : ℝ) ^ (3 : ℝ) := by
      rw [show (-2 : ℝ) = 1 - 3 by norm_num, Real.rpow_sub hx_pos, Real.rpow_one]
    rw [log_exp]
    calc 1 / D.logX₁ ^ B ≤ 1 / ((x : ℝ) ^ (δ / 6) / 2) ^ B :=
          one_div_le_one_div_of_le (pow_pos hl_pos B) (pow_le_pow_left₀ hl_pos.le hl B)
      _ = 2 ^ B / ((x : ℝ) ^ (δ / 6)) ^ B := by rw [div_pow, one_div_div]
      _ ≤ x / (x : ℝ) ^ (3 : ℝ) := div_le_div₀ hx_pos.le h2B (rpow_pos_of_pos hx_pos 3) hWB
      _ = (x : ℝ) ^ (-2 : ℝ) := hx2.symm
  obtain ⟨h_rem_q₀, h_rem_one⟩ : |primeRemainder P.d P.q₀ D.x₁| ≤ (x : ℝ) ^ (-2 : ℝ) ∧
      |primeRemainder P.d 1 D.x₁| ≤ (x : ℝ) ^ (-2 : ℝ) :=
    (hY (Real.exp D.logX₁) hY').imp h_small.trans' h_small.trans'
  have h_logB : D.logB ≤ 2 * (x : ℝ) ^ δ := by linarith [one_le_rpow hx_ge hδ.le]
  have hm : (x : ℝ) ^ (1 / 2 : ℝ) ≤ D.m := by
    rw [← hx_eq, Data.x, ← exp_mul, mul_one_div]
    exact Sizes.sqrt_x_le_m D
  have h_logB_pos : 0 < D.logB := Sizes.logB_pos D
  have h_inv : (x : ℝ) ^ (-2 : ℝ) ≤ (x : ℝ) ^ (-1 / 2 + 6 * δ) :=
    rpow_le_rpow_of_exponent_le hx_ge (by linarith)
  have h_mul : (x : ℝ) ^ δ * (x : ℝ) ^ (-2 : ℝ) ≤ (x : ℝ) ^ (-1 / 2 + 6 * δ) := by
    rw [← rpow_add hx_pos]
    exact rpow_le_rpow_of_exponent_le hx_ge (by linarith)
  have h_main : ((x : ℝ) ^ δ) ^ 6 / (x : ℝ) ^ (1 / 2 : ℝ) = (x : ℝ) ^ (-1 / 2 + 6 * δ) := by
    rw [← rpow_mul_natCast hx_pos.le, ← rpow_sub hx_pos]
    ring_nf
  calc primeRemainder P.d P.q₀ x = primeRemainder P.d P.q₀ D.x := by rw [hx_eq]
    _ ≤ P.q₀.totient * D.logB ^ 6 / D.m + |primeRemainder P.d P.q₀ D.x₁| +
        D.logB * |primeRemainder P.d 1 D.x₁| := one_datum D
    _ ≤ P.q₀.totient * (2 * (x : ℝ) ^ δ) ^ 6 / (x : ℝ) ^ (1 / 2 : ℝ) + (x : ℝ) ^ (-2 : ℝ) +
        2 * (x : ℝ) ^ δ * (x : ℝ) ^ (-2 : ℝ) := by
      grw [h_rem_q₀, h_rem_one, h_logB, ← hm]
    _ ≤ (64 * P.q₀.totient + 3) * (x : ℝ) ^ (-1 / 2 + 6 * δ) := by
      rw [mul_pow, mul_div_assoc, mul_div_assoc, h_main]
      linarith

/-- **Theorem 4.6 (one-sided bound).** Let `q₀ > 0` be a multiple of `18480`, `d ≡ q₀ / 2 - 1`
modulo `q₀` a prime, and `ε > 0`. Then `R_{d,q₀}(y) ≤ y ^ (-1/2 + ε)` for all large real `y`. -/
theorem one_sided_bound {q₀ : ℕ} [NeZero q₀] (hq₀ : 18480 ∣ q₀) {d : ℕ}
    [hd_prime : Fact d.Prime] (hd : d ≡ q₀ / 2 - 1 [MOD q₀]) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ y : ℝ in atTop, primeRemainder d q₀ y ≤ y ^ (-1 / 2 + ε) := by
  let P : Parameters :=
    { q₀ := q₀
      d := d
      dvd_q₀ := hq₀
      d_prime := hd_prime.out
      q₀_dvd_and_not_dvd := dvd_and_not_dvd_of_modEq (NeZero.pos q₀) (by omega) hd }
  obtain ⟨δ, hδ, hδ_lt, hδε⟩ : ∃ δ > (0 : ℝ), δ < 1 / 100 ∧ 7 * δ ≤ ε := by
    refine ⟨min (1 / 200) (ε / 7), by positivity, ?_, ?_⟩
    · linarith [min_le_left (1 / 200) (ε / 7)]
    · linarith [min_le_right (1 / 200) (ε / 7)]
  set C : ℝ := 64 * q₀.totient + 3
  set c₀ : ℝ := 2 * (Real.log 4 + 4) with hc₀
  have hc₀_nonneg : 0 ≤ c₀ := by
    have : 0 ≤ Real.log 4 := Real.log_nonneg (by norm_num)
    rw [hc₀]
    linarith
  set t : ℝ := -1 / 2 + 6 * δ with ht
  have ht_ge : -1 ≤ t := by linarith
  have ht_le : t ≤ 0 := by linarith
  -- Step 2 at `⌊y⌋`.
  have h_floor : ∀ᶠ y : ℝ in atTop, primeRemainder d q₀ ⌊y⌋₊ ≤ C * (⌊y⌋₊ : ℝ) ^ t :=
    tendsto_nat_floor_atTop.eventually (eventually_at_integers P hδ hδ_lt)
  have h_large : ∀ᶠ y : ℝ in atTop, 2 * C + c₀ ≤ y ^ δ :=
    (tendsto_rpow_atTop hδ).eventually_ge_atTop (2 * C + c₀)
  -- Step 3 (reals).
  filter_upwards [h_floor, h_large, eventually_ge_atTop 2] with y hy_floor hy_large hy
  have hy_one : 1 ≤ y := one_le_two.trans hy
  have hy_pos : 0 < y := one_pos.trans_le hy_one
  calc primeRemainder d q₀ y
      ≤ primeRemainder d q₀ ⌊y⌋₊ + c₀ / y := sub_le_iff_le_add'.1 (floor_step hy)
    _ ≤ C * (⌊y⌋₊ : ℝ) ^ t + c₀ * y ^ (-1 : ℝ) := by grw [hy_floor, rpow_neg_one, div_eq_mul_inv]
    _ ≤ C * (2 * y ^ t) + c₀ * y ^ t := by
        gcongr
        exact floor_rpow_le hy ht_ge ht_le
    _ = (2 * C + c₀) * y ^ t := by ring
    _ ≤ y ^ δ * y ^ t := by gcongr
    _ = y ^ (δ + t) := (rpow_add hy_pos δ t).symm
    _ ≤ y ^ (-1 / 2 + ε) := rpow_le_rpow_of_exponent_le hy_one (by linarith)

end TwinLadder
