import Lib.Analytic.EntireLFunction
import New.Reduction.Zeros.PrimeError

/-!
# The transform of the ladder response (paper, Lemma 5.1)

`TwinLadder.isPolar_centredResponse` has the statement of grh-lean's declaration
`New.isPolar_primeRemainder`, with the hypothesis `d ≠ 2` in place of `d % 8 = 7`. From the file
`New.Reduction.Zeros.PrimeError` only the definitions `New.lambdaKResidueClass`, `New.lambdaKSum`,
`New.logDerivMean`, `New.primeRemainder` and the two properties `0 ≤ λ ≤ 2Λ` of the weight are used.

The proof follows the paper: growth (part (i)), the transform computed rung by rung (part (ii)),
the poles (part (iii)).
-/

noncomputable section

open ArithmeticFunction DirichletCharacter Complex Finset Filter MeasureTheory Nat Real Topology
  vonMangoldt
open scoped ComplexConjugate

namespace TwinLadder

open New

variable {d : ℕ} [Fact d.Prime] {q : ℕ}

/-! ### Part (i): growth -/

lemma lambdaKResidueClass_zero : lambdaKResidueClass d q 0 = 0 := by
  simp [lambdaKResidueClass]

/-- The two sums of the remainder combine to `∑_{n ≤ y} λ(n) (1/n - 1/y)`. -/
lemma lambdaKSum_sub {y : ℝ} (hy : 0 < y) :
    lambdaKSum d q 0 y - lambdaKSum d q 1 y =
      ∑ n ∈ Icc 1 ⌊y⌋₊, lambdaKResidueClass d q n * (1 / n - 1 / y) := by
  simp only [lambdaKSum, sum_div, ← sum_sub_distrib]
  refine sum_congr rfl fun n hn ↦ ?_
  have hn_pos : (0 : ℝ) < n := mod_cast (mem_Icc.1 hn).1
  field

/-- `0 ≤ ∑_{n ≤ y} λ(n) (1/n - 1/y) ≤ 2 τ (1 + τ)` for `y = e ^ τ`, `τ ≥ 0`. -/
lemma ladder_bounds {v : ℝ} (hv : 0 ≤ v) :
    0 ≤ lambdaKSum d q 0 (rexp v) - lambdaKSum d q 1 (rexp v) ∧
      lambdaKSum d q 0 (rexp v) - lambdaKSum d q 1 (rexp v) ≤ 2 * v * (1 + v) := by
  rw [lambdaKSum_sub (exp_pos v)]
  have h_term (n : ℕ) (hn : n ∈ Icc 1 ⌊rexp v⌋₊) :
      0 ≤ lambdaKResidueClass d q n * (1 / n - 1 / rexp v) ∧
        lambdaKResidueClass d q n * (1 / n - 1 / rexp v) ≤ 2 * v * (n : ℝ)⁻¹ := by
    obtain ⟨hn1, hnN⟩ := mem_Icc.1 hn
    have hn_pos : (0 : ℝ) < n := mod_cast hn1
    have hn_le : (n : ℝ) ≤ rexp v := (Nat.le_floor_iff (exp_nonneg v)).1 hnN
    have h_log : Real.log n ≤ v := (Real.log_le_iff_le_exp hn_pos).2 hn_le
    have h_lam0 := lambdaKResidueClass_nonneg d q n
    have h_lam : lambdaKResidueClass d q n ≤ 2 * v := by
      linarith [lambdaKResidueClass_le_two_mul_vonMangoldt (d := d) (q := q) n,
        vonMangoldt_le_log (n := n)]
    have h1 : 0 ≤ 1 / (n : ℝ) - 1 / rexp v :=
      sub_nonneg.2 (one_div_le_one_div_of_le hn_pos hn_le)
    have h2 : 1 / (n : ℝ) - 1 / rexp v ≤ (n : ℝ)⁻¹ := by
      rw [one_div]
      linarith [one_div_pos.2 (exp_pos v)]
    exact ⟨mul_nonneg h_lam0 h1, mul_le_mul h_lam h2 h1 (by positivity)⟩
  refine ⟨sum_nonneg fun n hn ↦ (h_term n hn).1, ?_⟩
  have hN : Real.log (⌊rexp v⌋₊ : ℝ) ≤ v := by
    obtain h0 | h0 := Nat.eq_zero_or_pos ⌊rexp v⌋₊
    · simp [h0, hv]
    · exact (Real.log_le_iff_le_exp (mod_cast h0)).2 (Nat.floor_le (exp_nonneg v))
  calc ∑ n ∈ Icc 1 ⌊rexp v⌋₊, lambdaKResidueClass d q n * (1 / n - 1 / rexp v)
      ≤ ∑ n ∈ Icc 1 ⌊rexp v⌋₊, 2 * v * (n : ℝ)⁻¹ := sum_le_sum fun n hn ↦ (h_term n hn).2
    _ = 2 * v * (harmonic ⌊rexp v⌋₊ : ℝ) := by
      rw [← mul_sum, harmonic_eq_sum_Icc]
      push_cast
      rfl
    _ ≤ 2 * v * (1 + v) := by
      gcongr
      exact (harmonic_le_one_add_log _).trans (by linarith)

variable [NeZero q]

/-- Part (i): `|R_q(e ^ τ)| ≤ (3 + |c_q|) (1 + τ) ^ 2 ≤ 2 (3 + |c_q|) e ^ τ` for `τ ≥ 0`. -/
lemma abs_centredResponse_le {v : ℝ} (hv : 0 ≤ v) :
    |primeRemainder d q (rexp v)| ≤ 2 * (3 + |re (logDerivMean d q 1)|) * rexp v := by
  obtain ⟨h0, h1⟩ := ladder_bounds (d := d) (q := q) hv
  have hφ : (1 : ℝ) ≤ φ q := mod_cast NeZero.one_le
  have h_log0 : 0 ≤ v / φ q := by positivity
  have h_log1 : v / φ q ≤ v := div_le_self hv hφ
  have h_exp := Real.quadratic_le_exp_of_nonneg hv
  set c : ℝ := re (logDerivMean d q 1) with hc
  have h_abs : |primeRemainder d q (rexp v)| ≤ 2 * v * (1 + v) + v + |c| := by
    rw [primeRemainder, Real.log_exp, ← hc, abs_le]
    constructor <;> linarith [abs_nonneg c, le_abs_self c, neg_abs_le c]
  calc |primeRemainder d q (rexp v)| ≤ 2 * v * (1 + v) + v + |c| := h_abs
    _ ≤ (3 + |c|) * (1 + v) ^ 2 := by
      nlinarith [abs_nonneg c, mul_nonneg (abs_nonneg c) hv, mul_nonneg (abs_nonneg c) (sq_nonneg v),
        sq_nonneg v]
    _ ≤ (3 + |c|) * (2 * rexp v) := by
      gcongr
      nlinarith
    _ = 2 * (3 + |c|) * rexp v := by ring

/-! ### Part (ii): the transform, rung by rung -/

omit [NeZero q] in
/-- The rung at `log n`, times the kernel: `λ(n) (1/n - e ^ (-v)) e ^ ((1 - s) v)` for `v > log n`
and `0` for `v ≤ log n`. -/
def rung (d : ℕ) [Fact d.Prime] (q : ℕ) (s : ℂ) (n : ℕ) (v : ℝ) : ℂ :=
  (Set.Ioi (Real.log n)).indicator (fun v : ℝ ↦
    ((lambdaKResidueClass d q n * (1 / n - 1 / rexp v) : ℝ) : ℂ) * cexp ((1 - s) * v)) v

omit [NeZero q] in
/-- The rung at `log n` contributes `λ(n) n ^ (-s) / (s (s - 1))`. -/
lemma integral_rung {s : ℂ} (hs : 1 < s.re) (n : ℕ) :
    IntegrableOn (rung d q s n) (Set.Ioi 0) ∧
      ∫ v in Set.Ioi 0, rung d q s n v =
        LSeries.term (fun n : ℕ ↦ (lambdaKResidueClass d q n : ℂ)) s n / (s * (s - 1)) := by
  obtain rfl | hn := eq_or_ne n 0
  · have h_zero : rung d q s 0 = fun _ ↦ 0 := by
      ext v
      simp [rung, lambdaKResidueClass_zero]
    simp [h_zero]
  have hn_pos : (0 : ℝ) < n := mod_cast Nat.pos_of_ne_zero hn
  have hn_ne : (n : ℂ) ≠ 0 := mod_cast hn
  have hs_ne : s ≠ 0 := ne_zero_of_re_pos (by linarith)
  have hs_sub_ne : s - 1 ≠ 0 := sub_ne_zero.2 (ne_of_apply_ne re hs.ne')
  have hc : 0 ≤ Real.log n := Real.log_natCast_nonneg n
  let g : ℝ → ℂ := fun v ↦ (lambdaKResidueClass d q n / n : ℂ) * cexp ((1 - s) * v) -
    (lambdaKResidueClass d q n : ℂ) * cexp (-s * v)
  have h_eq : rung d q s n = (Set.Ioi (Real.log n)).indicator g := by
    have h_fun : (fun v : ℝ ↦ ((lambdaKResidueClass d q n * (1 / n - 1 / rexp v) : ℝ) : ℂ) *
        cexp ((1 - s) * v)) = g := by
      funext v
      have h1 : cexp (-s * v) = cexp (-(v : ℂ)) * cexp ((1 - s) * v) := by
        rw [← Complex.exp_add]
        ring_nf
      simp only [g, h1, one_div, ← Real.exp_neg]
      push_cast
      ring
    funext v
    rw [rung, h_fun]
  have h_re1 : (1 - s).re < 0 := by simpa using hs
  have h_re2 : (-s).re < 0 := by
    simp only [neg_re]
    linarith
  have hg1 (t : ℝ) := integrableOn_exp_mul_complex_Ioi h_re1 t
  have hg2 (t : ℝ) := integrableOn_exp_mul_complex_Ioi h_re2 t
  have hg (t : ℝ) : IntegrableOn g (Set.Ioi t) :=
    ((hg1 t).const_mul _).sub ((hg2 t).const_mul _)
  refine ⟨?_, ?_⟩
  · rw [h_eq]
    exact (hg 0).indicator measurableSet_Ioi
  · have h_g : ∫ v in Set.Ioi (Real.log n), g v =
        (lambdaKResidueClass d q n / n : ℂ) * (∫ v : ℝ in Set.Ioi (Real.log n), cexp ((1 - s) * v)) -
        (lambdaKResidueClass d q n : ℂ) * (∫ v : ℝ in Set.Ioi (Real.log n), cexp (-s * v)) := by
      simp only [g]
      rw [integral_sub ((hg1 _).const_mul _) ((hg2 _).const_mul _), integral_const_mul,
        integral_const_mul]
    have hI1 := integral_exp_mul_complex_Ioi h_re1 (Real.log n)
    have hI2 := integral_exp_mul_complex_Ioi h_re2 (Real.log n)
    have hX : cexp (-s * (Real.log n : ℂ)) = ((n : ℂ) ^ s)⁻¹ := by
      rw [Complex.cpow_def_of_ne_zero hn_ne, ← Complex.exp_neg, ← Complex.natCast_log]
      congr 1
      ring
    have hY : cexp ((1 - s) * (Real.log n : ℂ)) = n * ((n : ℂ) ^ s)⁻¹ := by
      rw [← hX, show (1 - s) * (Real.log n : ℂ) = Real.log n + -s * Real.log n by ring,
        Complex.exp_add, ← Complex.ofReal_exp, Real.exp_log hn_pos]
      simp
    rw [h_eq, setIntegral_indicator measurableSet_Ioi, Set.Ioi_inter_Ioi, sup_of_le_right hc, h_g,
      hI1, hI2,
      LSeries.term_of_ne_zero hn, hX, hY, div_eq_mul_inv _ ((n : ℂ) ^ s)]
    have h_one_sub : 1 - s ≠ 0 := fun h ↦ hs_sub_ne (by linear_combination -h)
    field

omit [NeZero q] in
/-- The absolute value of a rung is the rung at the real point `re s`. -/
lemma norm_rung (s : ℂ) (n : ℕ) (v : ℝ) :
    ((‖rung d q s n v‖ : ℝ) : ℂ) = rung d q (s.re : ℂ) n v := by
  obtain rfl | hn := eq_or_ne n 0
  · simp [rung, lambdaKResidueClass_zero]
  have hn_pos : (0 : ℝ) < n := mod_cast Nat.pos_of_ne_zero hn
  simp only [rung, Set.indicator, Set.mem_Ioi]
  split_ifs with h
  · have h_lt : (n : ℝ) < rexp v := (Real.log_lt_iff_lt_exp hn_pos).1 h
    have ha : 0 ≤ lambdaKResidueClass d q n * (1 / n - 1 / rexp v) :=
      mul_nonneg (lambdaKResidueClass_nonneg d q n)
        (sub_nonneg.2 (one_div_le_one_div_of_le hn_pos h_lt.le))
    have h_re : ((1 - s) * (v : ℂ)).re = (1 - s.re) * v := by simp
    rw [norm_mul, Complex.norm_real, Real.norm_of_nonneg ha, Complex.norm_exp, h_re]
    push_cast
    rfl
  · simp

/-- The Dirichlet series of the weight: `∑ λ(n) n ^ (-s) = s / (φ(q) (s - 1)) + G_q(s)` for
`re s > 1`, by orthogonality of the characters modulo `q`. -/
lemma lseriesHasSum_weight (hd : d ≠ 2) (h_cop : q.Coprime d) {s : ℂ} (hs : 1 < s.re) :
    LSeriesHasSum (fun n : ℕ ↦ (lambdaKResidueClass d q n : ℂ)) s
      (s / (φ q * (s - 1)) + logDerivMean d q s) := by
  let a (ψ : DirichletCharacter ℂ q) : ℕ → ℂ :=
    (fun n : ℕ ↦ ψ n * vonMangoldt n) - fun n : ℕ ↦ quadTwist ψ d n * vonMangoldt n
  have h_orth (n : ℕ) :
      (lambdaKResidueClass d q n : ℂ) = ((φ q : ℂ)⁻¹ • ∑ ψ : DirichletCharacter ℂ q, a ψ) n := by
    have h_twist (ψ : DirichletCharacter ℂ q) : quadTwist ψ d n = ψ n * legendreSym d n :=
      mod_cast quadTwist_apply ψ d n
    simp [a, lambdaKResidueClass, chiK_eq_legendreSym, residueClass_apply, h_twist, ← sum_mul,
      field]
  let D (ψ : DirichletCharacter ℂ q) : ℂ :=
    logDeriv (entireL (quadTwist ψ d)) s - logDeriv (entireL ψ) s
  have h_series (ψ : DirichletCharacter ℂ q) :
      LSeriesHasSum (a ψ) s ((if ψ = 1 then 1 else 0) / (s - 1) + D ψ) := by
    convert (LSeriesHasSum_mul_vonMangoldt ψ hs).sub
      (LSeriesHasSum_mul_vonMangoldt (quadTwist ψ d) hs)
    rw [ite_eq_right (quadTwist_ne_one ψ d hd h_cop)]
    ring
  have h_total : LSeriesHasSum (∑ ψ : DirichletCharacter ℂ q, a ψ) s (1 / (s - 1) + ∑ ψ, D ψ) := by
    simpa [sum_add_distrib, ite_div] using LSeriesHasSum.sum (S := univ) fun ψ _ ↦ h_series ψ
  have hs_sub_ne : s - 1 ≠ 0 := sub_ne_zero.2 (ne_of_apply_ne re hs.ne')
  have h_sum := (LSeriesHasSum_congr s _ fun {n} _ ↦ h_orth n).2 (h_total.smul (φ q : ℂ)⁻¹)
  convert h_sum using 1
  simp only [logDerivMean, D]
  field

/-- The transform of the sum of the rungs is `D(s) / (s (s - 1))`, with `D` the Dirichlet series
of the weight; the sum over `n` and the integral are exchanged. -/
lemma integral_ladder (hd : d ≠ 2) (h_cop : q.Coprime d) {s : ℂ} (hs : 1 < s.re) :
    ∫ v : ℝ in Set.Ioi 0, ((lambdaKSum d q 0 (rexp v) - lambdaKSum d q 1 (rexp v) : ℝ) : ℂ) *
        cexp ((1 - s) * v) =
      (s / (φ q * (s - 1)) + logDerivMean d q s) / (s * (s - 1)) := by
  have h_pt (v : ℝ) : ((lambdaKSum d q 0 (rexp v) - lambdaKSum d q 1 (rexp v) : ℝ) : ℂ) *
      cexp ((1 - s) * v) = ∑' n, rung d q s n v := by
    rw [lambdaKSum_sub (exp_pos v), tsum_eq_sum (s := Icc 1 ⌊rexp v⌋₊)]
    · push_cast
      rw [sum_mul]
      refine sum_congr rfl fun n hn ↦ ?_
      obtain ⟨hn1, hnN⟩ := mem_Icc.1 hn
      have hn_pos : (0 : ℝ) < n := mod_cast hn1
      have hn_le : (n : ℝ) ≤ rexp v := (Nat.le_floor_iff (exp_nonneg v)).1 hnN
      have h_log : Real.log n ≤ v := (Real.log_le_iff_le_exp hn_pos).2 hn_le
      simp only [rung, Set.indicator, Set.mem_Ioi]
      split_ifs with h
      · push_cast
        rfl
      · have hv : v = Real.log n := le_antisymm (not_lt.1 h) h_log
        rw [hv, ← Complex.ofReal_exp, Real.exp_log hn_pos]
        simp
    · intro n hn
      obtain rfl | hn0 := eq_or_ne n 0
      · simp [rung, lambdaKResidueClass_zero]
      · have hn_pos : (0 : ℝ) < n := mod_cast Nat.pos_of_ne_zero hn0
        have h_lt : rexp v < n := Nat.lt_of_floor_lt (by
          simp only [mem_Icc, not_and, not_le] at hn
          exact hn (Nat.one_le_iff_ne_zero.2 hn0))
        have h_log : v < Real.log n := (Real.lt_log_iff_exp_lt hn_pos).2 h_lt
        simp [rung, h_log.le]
  simp only [h_pt]
  have hD : HasSum (LSeries.term (fun n : ℕ ↦ (lambdaKResidueClass d q n : ℂ)) s)
      (s / (φ q * (s - 1)) + logDerivMean d q s) := lseriesHasSum_weight hd h_cop hs
  have h_norm : Summable fun n ↦ ∫ v in Set.Ioi 0, ‖rung d q s n v‖ := by
    rw [← Complex.summable_ofReal]
    have hσ : 1 < ((s.re : ℂ)).re := by simpa using hs
    have hDσ : HasSum (LSeries.term (fun n : ℕ ↦ (lambdaKResidueClass d q n : ℂ)) (s.re : ℂ)) _ :=
      lseriesHasSum_weight hd h_cop hσ
    refine (hDσ.summable.div_const ((s.re : ℂ) * ((s.re : ℂ) - 1))).congr fun n ↦ ?_
    rw [← integral_complex_ofReal]
    simp only [norm_rung]
    exact (integral_rung hσ n).2.symm
  have h_sum := hasSum_integral_of_summable_integral_norm
    (fun n ↦ (integral_rung (d := d) (q := q) hs n).1) h_norm
  refine h_sum.unique ?_
  simpa only [(integral_rung (d := d) (q := q) hs _).2] using hD.div_const (s * (s - 1))

/-- Part (ii): for `re s > 2`, the transform of `v ↦ R_q(e ^ v)` at `s - 1` is
`(G_q(s) / s - re G_q(1)) / (s - 1)`. -/
lemma integral_centredResponse (hd : d ≠ 2) (h_cop : q.Coprime d) {s : ℂ} (hs : 2 < s.re) :
    ∫ v : ℝ in Set.Ioi 0, primeRemainder d q (rexp v) * cexp ((1 - s) * v) =
      (logDerivMean d q s / s - re (logDerivMean d q 1)) / (s - 1) := by
  have hs_one : 1 < s.re := by linarith
  let L (v : ℝ) : ℂ := ((lambdaKSum d q 0 (rexp v) - lambdaKSum d q 1 (rexp v) : ℝ) : ℂ) *
    cexp ((1 - s) * v)
  let P (k : ℕ) (v : ℝ) : ℂ := v ^ k * cexp ((1 - s) * v)
  let c : ℂ := re (logDerivMean d q 1)
  have hL_int : IntegrableOn L (Set.Ioi 0) := by
    refine integrableOn_laplace_of_abs_le (C := 4) (by fun_prop [lambdaKSum]) (fun v hv ↦ ?_) hs
    obtain ⟨h0, h1⟩ := ladder_bounds (d := d) (q := q) hv
    rw [abs_of_nonneg h0]
    nlinarith [Real.quadratic_le_exp_of_nonneg hv]
  have hs_sub_ne : s - 1 ≠ 0 := sub_ne_zero.2 (ne_of_apply_ne re hs_one.ne')
  have hs_ne : s ≠ 0 := ne_zero_of_re_pos (by linarith)
  have hP_val (k : ℕ) : ∫ v in Set.Ioi 0, P k v = k ! / (s - 1) ^ (k + 1) := by
    simpa only [neg_sub] using laplace_pow (s := s - 1) (by simpa using hs_one) k
  have hP_int (k : ℕ) : IntegrableOn (P k) (Set.Ioi 0) :=
    .of_integral_ne_zero (by simp [hP_val, k.factorial_ne_zero, hs_sub_ne])
  have h_split (v : ℝ) : primeRemainder d q (rexp v) * cexp ((1 - s) * v) =
      L v - (φ q : ℂ)⁻¹ * P 1 v - c * P 0 v := by
    simp only [L, P, c, primeRemainder, Real.log_exp]
    push_cast
    ring
  have h_integral : ∫ v : ℝ in Set.Ioi 0, primeRemainder d q (rexp v) * cexp ((1 - s) * v) =
      (∫ v in Set.Ioi 0, L v) -
        (φ q : ℂ)⁻¹ * (∫ v in Set.Ioi 0, P 1 v) - c * ∫ v in Set.Ioi 0, P 0 v := by
    unfold IntegrableOn at hL_int hP_int
    simp (disch := fun_prop) only [h_split, integral_sub, integral_const_mul]
  have hL : ∫ v in Set.Ioi 0, L v =
      (s / (φ q * (s - 1)) + logDerivMean d q s) / (s * (s - 1)) :=
    integral_ladder hd h_cop hs_one
  have hφ : (φ q : ℂ) ≠ 0 := mod_cast (NeZero.ne (φ q))
  rw [h_integral, hL, hP_val, hP_val]
  simp only [c, Nat.factorial]
  push_cast
  field

/-! ### Preliminaries: `G_q` at `1` -/

/-- `G_q` is holomorphic in `re s ≥ 1`, where no `entireL χ` vanishes. -/
lemma analyticAt_logDerivMean {s : ℂ} (hs : 1 ≤ s.re) : AnalyticAt ℂ (logDerivMean d q) s := by
  fun_prop (disch := exact entireL_ne_zero _ hs) [logDerivMean, logDeriv]

omit [NeZero q] in
/-- Conjugation symmetry: `conj L(conj s, χ) = L(s, χ̄)` in `re s > 1`. -/
lemma conj_LFunction {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) {s : ℂ} (hs : 1 < s.re) :
    conj (χ.LFunction (conj s)) = χ⁻¹.LFunction s := by
  rw [LFunction_eq_LSeries χ (by simpa using hs), LFunction_eq_LSeries χ⁻¹ hs, LSeries, LSeries,
    starRingEnd_apply, tsum_star]
  refine tsum_congr fun n ↦ ?_
  obtain rfl | hn := eq_or_ne n 0
  · simp
  rw [LSeries.term_of_ne_zero hn, LSeries.term_of_ne_zero hn, ← starRingEnd_apply, map_div₀,
    ← conj_cpow _ _ (by simp [Complex.natCast_arg, Real.pi_ne_zero.symm]), Complex.conj_natCast,
    starRingEnd_apply, MulChar.star_apply']

omit [NeZero q] in
/-- Conjugation symmetry of the entire functions: `conj E_χ(conj s) = E_χ̄(s)` for all `s`. -/
lemma conj_entireL {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) :
    conj ∘ entireL χ ∘ conj = entireL χ⁻¹ := by
  have h_diff : Differentiable ℂ (conj ∘ entireL χ ∘ conj) := fun z ↦
    differentiableAt_conj_conj_iff.2 (analyticAt_entireL χ (conj z)).differentiableAt
  refine AnalyticOnNhd.eq_of_eventuallyEq (z₀ := 2) (fun z _ ↦ h_diff.analyticAt z)
    (fun z _ ↦ analyticAt_entireL χ⁻¹ z) ?_
  have h_open : ∀ᶠ s : ℂ in 𝓝 2, 1 < s.re :=
    (continuous_re.isOpen_preimage _ isOpen_Ioi).mem_nhds (by simp)
  filter_upwards [h_open] with s hs
  have hs_ne : s ≠ 1 := ne_of_apply_ne re hs.ne'
  have hs_ne' : conj s ≠ 1 := ne_of_apply_ne re (by simpa using hs.ne')
  obtain rfl | hχ := eq_or_ne χ 1
  · have h := conj_LFunction (1 : DirichletCharacter ℂ N) hs
    rw [inv_one] at h
    simp only [Function.comp_apply, entireL, inv_one, ite_true, LFunctionTrivChar₁,
      Function.update_of_ne hs_ne, Function.update_of_ne hs_ne', map_mul, map_sub, map_one,
      Complex.conj_conj, LFunctionTrivChar, h]
  · have hχ' : χ⁻¹ ≠ 1 := inv_ne_one.2 hχ
    simp only [Function.comp_apply, entireL, ite_eq_right hχ, ite_eq_right hχ', conj_LFunction χ hs]

omit [NeZero q] in
/-- `conj ℓ_χ(1) = ℓ_χ̄(1)` for the logarithmic derivatives `ℓ_χ = E_χ' / E_χ`. -/
lemma conj_logDeriv_entireL_one {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) :
    conj (logDeriv (entireL χ) 1) = logDeriv (entireL χ⁻¹) 1 := by
  rw [← conj_entireL χ, logDeriv_apply, logDeriv_apply, deriv_conj_conj]
  simp

omit [NeZero q] in
/-- `conj (ψ χ_d) = conj ψ χ_d`, because `χ_d` is real. -/
lemma quadTwist_inv {N : ℕ} (ψ : DirichletCharacter ℂ N) :
    (quadTwist ψ d)⁻¹ = quadTwist ψ⁻¹ d := by
  have hκ : ((chiK d).ringHomComp (algebraMap ℤ ℂ))⁻¹ = (chiK d).ringHomComp (algebraMap ℤ ℂ) :=
    ((quadraticChar_isQuadratic (ZMod d)).comp (algebraMap ℤ ℂ)).inv
  rw [quadTwist, quadTwist, mul_inv, map_inv]
  congr 1
  rw [← map_inv, hκ]

/-- `G_q(1)` is real, by the conjugation symmetry of the `L`-functions. -/
lemma logDerivMean_one_real :
    ((logDerivMean d q 1).re : ℂ) = logDerivMean d q 1 := by
  rw [← Complex.conj_eq_iff_re, logDerivMean, map_div₀, map_sub, map_sum]
  simp only [map_sub, conj_logDeriv_entireL_one, quadTwist_inv, map_one, map_natCast]
  congr 2
  exact Equiv.sum_comp (Equiv.inv (DirichletCharacter ℂ q))
    (fun ψ ↦ logDeriv (entireL (quadTwist ψ d)) 1 - logDeriv (entireL ψ) 1)

/-! ### Part (iii): the poles -/

/-- `G_q` has at most a simple pole at `ρ`, with residue the mean over `ψ` of
`ord_ρ E_{ψ χ_d} - ord_ρ E_ψ`. -/
lemma tendsto_sub_mul_logDerivMean' (ρ : ℂ) :
    Tendsto (fun z : ℂ ↦ (z - ρ) * logDerivMean d q z) (𝓝[≠] ρ)
      (𝓝 ((∑ ψ : DirichletCharacter ℂ q, (analyticOrderNatAt (entireL (quadTwist ψ d)) ρ -
        analyticOrderNatAt (entireL ψ) ρ : ℂ)) / φ q)) := by
  have h_term (ψ : DirichletCharacter ℂ q) : Tendsto
      (fun z : ℂ ↦ (z - ρ) * (logDeriv (entireL (quadTwist ψ d)) z - logDeriv (entireL ψ) z))
      (𝓝[≠] ρ) (𝓝 (analyticOrderNatAt (entireL (quadTwist ψ d)) ρ -
        analyticOrderNatAt (entireL ψ) ρ)) := by
    simpa only [mul_sub] using
      (tendsto_sub_mul_logDeriv_entireL_analyticOrderNatAt (quadTwist ψ d) ρ).sub
        (tendsto_sub_mul_logDeriv_entireL_analyticOrderNatAt ψ ρ)
  have h_sub : Tendsto (fun z : ℂ ↦ z - ρ) (𝓝[≠] ρ) (𝓝 0) :=
    tendsto_sub_nhds_zero_iff.2 nhdsWithin_le_nhds
  have h_eq (z : ℂ) : (z - ρ) * logDerivMean d q z =
      (∑ ψ : DirichletCharacter ℂ q, (z - ρ) *
        (logDeriv (entireL (quadTwist ψ d)) z - logDeriv (entireL ψ) z) - (z - ρ)) / φ q := by
    simp [logDerivMean, ← mul_sum, field]
  simpa only [h_eq, sub_zero] using
    ((tendsto_finsetSum univ fun ψ _ ↦ h_term ψ).sub h_sub).div_const (φ q : ℂ)

/-- At `ρ ≠ 0, 1` the function `(G_q(z) / z - κ) / (z - 1)` has at most a simple pole, with
residue `∑_ψ (ord_ρ E_ψ - ord_ρ E_{ψ χ_d}) / (φ(q) ρ (1 - ρ))`. -/
lemma tendsto_residue (κ : ℂ) {ρ : ℂ} (hρ₀ : ρ ≠ 0) (hρ₁ : ρ ≠ 1) :
    Tendsto (fun z : ℂ ↦ (z - ρ) * ((logDerivMean d q z / z - κ) / (z - 1))) (𝓝[≠] ρ)
      (𝓝 ((∑ ψ : DirichletCharacter ℂ q,
        (analyticOrderNatAt (entireL ψ) ρ - analyticOrderNatAt (entireL (quadTwist ψ d)) ρ : ℂ)) /
        φ q / (ρ * (1 - ρ)))) := by
  let m : ℂ := (∑ ψ : DirichletCharacter ℂ q, (analyticOrderNatAt (entireL (quadTwist ψ d)) ρ -
    analyticOrderNatAt (entireL ψ) ρ : ℂ)) / φ q
  have h_id : Tendsto (fun z : ℂ ↦ z) (𝓝[≠] ρ) (𝓝 ρ) := tendsto_id.mono_left nhdsWithin_le_nhds
  have h_lim : Tendsto (fun z : ℂ ↦ ((z - ρ) * logDerivMean d q z / z - (z - ρ) * κ) / (z - 1))
      (𝓝[≠] ρ) (𝓝 ((m / ρ - (ρ - ρ) * κ) / (ρ - 1))) :=
    (((tendsto_sub_mul_logDerivMean' ρ).div h_id hρ₀).sub ((h_id.sub_const ρ).mul_const κ)).div
      (h_id.sub_const 1) (sub_ne_zero.2 hρ₁)
  convert h_lim using 2 with z
  · ring
  · simp only [m, sum_sub_distrib]
    field [sub_ne_zero.2 hρ₁, sub_ne_zero.2 hρ₁.symm]

/-- Lemma 5.1 (transform). -/
theorem isPolar_centredResponse {d : ℕ} [Fact d.Prime] {q : ℕ} [NeZero q]
    (hd : d ≠ 2) (h_cop : q.Coprime d) :
    New.IsPolar (fun v : ℝ ↦ New.primeRemainder d q (Real.exp v)) fun s : ℂ ↦
      (∑ ψ : DirichletCharacter ℂ q,
        (analyticOrderNatAt (New.entireL ψ) s -
          analyticOrderNatAt (New.entireL (New.quadTwist ψ d)) s : ℂ)) /
        Nat.totient q / (s * (1 - s)) := by
  let c : ℝ := re (logDerivMean d q 1)
  let F (s : ℂ) : ℂ := logDerivMean d q s / s - c
  have h_meas : Measurable fun v : ℝ ↦ primeRemainder d q (rexp v) := by
    fun_prop [primeRemainder, lambdaKSum]
  have h_mero : Meromorphic fun s : ℂ ↦ F s / (s - 1) := fun _ ↦ by fun_prop [logDerivMean]
  have h_transform (s : ℂ) (hs : 2 < s.re) : F s / (s - 1) =
      ∫ v : ℝ in Set.Ioi 0, primeRemainder d q (rexp v) * cexp ((1 - s) * v) :=
    (integral_centredResponse hd h_cop hs).symm
  have h_growth (v : ℝ) (hv : 0 ≤ v) : |primeRemainder d q (rexp v)| ≤ 2 * (3 + |c|) * rexp v :=
    abs_centredResponse_le hv
  refine ⟨h_meas, 2 * (3 + |c|), fun s ↦ F s / (s - 1), h_mero, h_growth, h_transform,
    fun ρ hρ ↦ ?_⟩
  obtain rfl | hρ₁ := eq_or_ne ρ 1
  · have hF : AnalyticAt ℂ F 1 := ((analyticAt_logDerivMean one_re.ge).div
      analyticAt_id one_ne_zero).sub analyticAt_const
    have hF_one : F 1 = 0 := by simp [F, c, logDerivMean_one_real]
    have h_lim : Tendsto F (𝓝[≠] 1) (𝓝 0) := by
      simpa [hF_one] using hF.continuousAt.continuousWithinAt.tendsto
    simp only [sub_self, mul_zero, div_zero]
    exact h_lim.congr' (eventually_nhdsWithin_of_forall fun z hz ↦
      (mul_div_cancel₀ (F z) (sub_ne_zero.2 hz)).symm)
  · exact tendsto_residue c (ne_zero_of_re_pos hρ) hρ₁

end TwinLadder

end
