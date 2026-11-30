import Lib.Analytic.EntireLFunction
import TwinLadder.TwoRail

/-!
# The two-rail criterion (paper, Theorem 5.2), for a function `g` and for `IsPolar`

* `two_rail_function`: Theorem 5.2 in the formulation of the paper: `g` measurable on `[0, ∞)`
  with `|g(τ)| ≤ K e^{aτ}`, its transform `∫₀^∞ g(τ) e^{-sτ} dτ` continued to a meromorphic
  function `M`, and hypotheses (T1), (T2), (T3). It is deduced from the measure form
  `TwinLadder.two_rail`, applied to the positive measure `(C' e^{βτ} - g(τ)) dτ` on `τ > 0`, where
  the constant `C' ≥ C` is so large that (T1) holds on the whole half-line.
* `IsPolar.two_rail`: the same with the statement of grh-lean's library declaration
  `New.IsPolar.landau` (Remark 5.3 (a): `E(v) = e^{-v} g(v)`, `C = 1`). grh-lean's file
  `Lib.Analytic.Landau` is not imported.
-/

noncomputable section

open Complex Filter Topology MeasureTheory Set ProbabilityTheory
open scoped ENNReal NNReal

namespace TwinLadder

/-- Hypothesis (T1) on the whole half-line, with a larger constant. -/
lemma exists_majorant {g : ℝ → ℝ} {a K β C τ₀ : ℝ}
    (hgrowth : ∀ τ ≥ (0 : ℝ), |g τ| ≤ K * Real.exp (a * τ))
    (T1 : ∀ τ ≥ τ₀, g τ ≤ C * Real.exp (β * τ)) :
    ∃ C' : ℝ, ∀ τ : ℝ, 0 < τ → g τ ≤ C' * Real.exp (β * τ) := by
  refine ⟨max C (|K| * Real.exp (|a| * |τ₀|) * Real.exp (|β| * |τ₀|)), fun τ hτ ↦ ?_⟩
  obtain hle | hlt := le_or_gt τ₀ τ
  · exact (T1 τ hle).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) (Real.exp_pos _).le)
  · have hτ₀ : τ ≤ |τ₀| := hlt.le.trans (le_abs_self τ₀)
    have h1 : a * τ ≤ |a| * |τ₀| :=
      (mul_le_mul_of_nonneg_right (le_abs_self a) hτ.le).trans
        (mul_le_mul_of_nonneg_left hτ₀ (abs_nonneg a))
    have h2 : -(|β| * |τ₀|) ≤ β * τ := by
      have h3 : -|β| * τ ≤ β * τ := mul_le_mul_of_nonneg_right (neg_abs_le β) hτ.le
      have h4 : |β| * τ ≤ |β| * |τ₀| := mul_le_mul_of_nonneg_left hτ₀ (abs_nonneg β)
      linarith
    have h5 : g τ ≤ |K| * Real.exp (|a| * |τ₀|) :=
      (le_abs_self _).trans ((hgrowth τ hτ.le).trans
        (mul_le_mul (le_abs_self K) (Real.exp_le_exp.2 h1) (Real.exp_pos _).le (abs_nonneg K)))
    have h6 : (1 : ℝ) ≤ Real.exp (|β| * |τ₀|) * Real.exp (β * τ) := by
      rw [← Real.exp_add]
      exact Real.one_le_exp (by linarith)
    have h7 : 0 ≤ |K| * Real.exp (|a| * |τ₀|) := mul_nonneg (abs_nonneg K) (Real.exp_pos _).le
    calc g τ ≤ |K| * Real.exp (|a| * |τ₀|) * 1 := by rw [mul_one]; exact h5
      _ ≤ |K| * Real.exp (|a| * |τ₀|) * (Real.exp (|β| * |τ₀|) * Real.exp (β * τ)) :=
          mul_le_mul_of_nonneg_left h6 h7
      _ = |K| * Real.exp (|a| * |τ₀|) * Real.exp (|β| * |τ₀|) * Real.exp (β * τ) := by ring
      _ ≤ max C (|K| * Real.exp (|a| * |τ₀|) * Real.exp (|β| * |τ₀|)) * Real.exp (β * τ) :=
          mul_le_mul_of_nonneg_right (le_max_right _ _) (Real.exp_pos _).le

/-- **Theorem 5.2 (two-rail criterion).** Let `g` be measurable with `|g(τ)| ≤ K e^{aτ}` for
`τ ≥ 0`, and let `M` be a meromorphic function on `ℂ` that equals `∫₀^∞ g(τ) e^{-sτ} dτ` for
`re s > a`. Let `β < a`, and suppose
(T1) `g(τ) ≤ C e^{βτ}` for `τ ≥ τ₀`;
(T2) every pole of `M` in `re s > β` is at most simple (the limit of `(z - ρ) M(z)` exists);
(T3) at every real point `x > β` the residue of `M` has real part `≥ 0`.
Then `M` has no pole in `re s > β`. -/
theorem two_rail_function {g : ℝ → ℝ} (hg : Measurable g) {a K : ℝ}
    (hgrowth : ∀ τ ≥ (0 : ℝ), |g τ| ≤ K * Real.exp (a * τ))
    {M : ℂ → ℂ} (hM : ∀ ρ : ℂ, MeromorphicAt M ρ)
    (hMeq : ∀ s : ℂ, a < s.re → M s = ∫ τ : ℝ in Ioi 0, (g τ : ℂ) * Complex.exp (-s * τ))
    {β C τ₀ : ℝ} (hβ : β < a)
    (T1 : ∀ τ ≥ τ₀, g τ ≤ C * Real.exp (β * τ))
    (T2 : ∀ ρ : ℂ, β < ρ.re → ∃ c : ℂ, Tendsto (fun z ↦ (z - ρ) * M z) (𝓝[≠] ρ) (𝓝 c))
    (T3 : ∀ (x : ℝ) (c : ℂ), β < x →
      Tendsto (fun z ↦ (z - x) * M z) (𝓝[≠] (x : ℂ)) (𝓝 c) → 0 ≤ c.re)
    {ρ : ℂ} (hρ : β < ρ.re) : Removable M ρ := by
  obtain ⟨C', hC'⟩ := exists_majorant hgrowth T1
  -- The positive measure `(C' e^{βτ} - g(τ)) dτ` on `τ > 0`.
  let density (v : ℝ) : ℝ := C' * Real.exp (β * v) - g v
  let μ : Measure ℝ := (volume.restrict (Ioi 0)).withDensity fun v ↦ (density v).toNNReal
  have hμ_key : ∀ s : ℂ, a < s.re →
      s.re ∈ integrableExpSet (fun v : ℝ ↦ -|v|) μ ∧
      complexMGF (fun v : ℝ ↦ -|v|) μ s = C' / (s - β) - M s := by
    intro s hs
    have hsβ : (β - s).re < 0 := by
      rw [Complex.sub_re, Complex.ofReal_re]
      linarith
    have int_exp :
        Integrable (fun v : ℝ ↦ C' * Complex.exp ((β - s) * v)) (volume.restrict (Ioi 0)) :=
      (integrableOn_exp_mul_complex_Ioi hsβ 0).const_mul C'
    have int_g : IntegrableOn (fun v : ℝ ↦ (g v : ℂ) * Complex.exp (-s * v)) (Ioi 0) := by
      refine ((integrableOn_exp_mul_Ioi (sub_neg.2 hs) 0).const_mul K).mono' (by fun_prop)
        (ae_restrict_of_forall_mem measurableSet_Ioi fun v hv ↦ ?_)
      calc ‖(g v : ℂ) * Complex.exp (-s * v)‖ = |g v| * Real.exp (-s.re * v) := by
            simp [Complex.norm_exp]
        _ ≤ K * Real.exp (a * v) * Real.exp (-s.re * v) :=
            mul_le_mul_of_nonneg_right (hgrowth v (le_of_lt hv)) (Real.exp_pos _).le
        _ = K * Real.exp ((a - s.re) * v) := by
            rw [mul_assoc, ← Real.exp_add]
            ring_nf
    have integrand_eq :
        (fun v : ℝ ↦ C' * Complex.exp ((β - s) * v) - (g v : ℂ) * Complex.exp (-s * v))
          =ᵐ[volume.restrict (Ioi 0)]
          fun v : ℝ ↦ (density v).toNNReal • Complex.exp (s * (-|v| : ℝ)) := by
      filter_upwards [ae_restrict_mem measurableSet_Ioi] with v (hv : 0 < v)
      rw [NNReal.smul_def, Real.coe_toNNReal (density v) (sub_nonneg.2 (hC' v hv))]
      simp only [density, abs_of_pos hv, Complex.real_smul]
      push_cast
      have e1 : Complex.exp (((β : ℂ) - s) * v) =
          Complex.exp ((β : ℂ) * v) * Complex.exp (s * -(v : ℂ)) := by
        rw [← Complex.exp_add]
        congr 1
        ring
      have e2 : Complex.exp (-s * v) = Complex.exp (s * -(v : ℂ)) := by
        congr 1
        ring
      rw [e1, e2]
      ring
    have int_μ : Integrable (fun v : ℝ ↦ Complex.exp (s * (-|v| : ℝ))) μ :=
      (integrable_withDensity_iff_integrable_smul (by fun_prop)).2
        ((int_exp.sub int_g).congr integrand_eq)
    refine ⟨int_μ.norm.congr (by simp [Complex.norm_exp]), ?_⟩
    calc
      complexMGF (fun v : ℝ ↦ -|v|) μ s
          = ∫ v : ℝ in Ioi 0, (density v).toNNReal • Complex.exp (s * (-|v| : ℝ)) :=
        integral_withDensity_eq_integral_smul (by fun_prop) _
      _ = ∫ v : ℝ in Ioi 0,
            (C' * Complex.exp ((β - s) * v) - (g v : ℂ) * Complex.exp (-s * v)) :=
        (integral_congr_ae integrand_eq).symm
      _ = C' / (s - β) - M s := by
        rw [integral_sub int_exp int_g, integral_const_mul, integral_exp_mul_complex_Ioi hsβ,
          ← hMeq s hs, ← neg_sub s, neg_div_neg_eq]
        simp [div_eq_mul_inv]
  have hμ : Ioi a ⊆ integrableExpSet (fun v : ℝ ↦ -|v|) μ := fun t ht ↦ by
    simpa using (hμ_key (t : ℂ) (by simpa using ht)).1
  -- The function `H(s) = C' / (s - β) - M(s)` and its residues.
  have hres : ∀ (ρ c : ℂ), β < ρ.re → Tendsto (fun z ↦ (z - ρ) * M z) (𝓝[≠] ρ) (𝓝 c) →
      Tendsto (fun z ↦ (z - ρ) * ((C' : ℂ) / (z - β) - M z)) (𝓝[≠] ρ) (𝓝 (-c)) := by
    intro ρ c hρ hc
    have hK' : ContinuousAt (fun s : ℂ ↦ (C' : ℂ) / (s - β)) ρ := by
      fun_prop (disch := exact sub_ne_zero.2 fun h_eq ↦ by simp [h_eq] at hρ)
    have h1 : Tendsto (fun z : ℂ ↦ (z - ρ) * ((C' : ℂ) / (z - β))) (𝓝[≠] ρ) (𝓝 0) := by
      simpa using ((tendsto_id.sub_const ρ).mul hK').mono_left nhdsWithin_le_nhds
    simpa [mul_sub] using h1.sub hc
  have hRem : Removable (fun s : ℂ ↦ (C' : ℂ) / (s - β) - M s) ρ :=
    TwinLadder.two_rail (a := a) hμ (fun x ↦ by fun_prop)
      (fun s hs ↦ (hμ_key s hs).2.symm)
      (fun ρ hρ ↦ by
        obtain ⟨c, hc⟩ := T2 ρ hρ
        exact ⟨-c, hres ρ c hρ hc⟩)
      (fun x c' hx hc' ↦ by
        obtain ⟨c, hc⟩ := T2 x (by simpa using hx)
        have h_eq := tendsto_nhds_unique hc' (hres x c (by simpa using hx) hc)
        have h_re := T3 x c hx hc
        rw [h_eq, Complex.neg_re]
        linarith) hρ
  -- `M = C' / (s - β) - H` has no pole at `ρ`.
  obtain ⟨G, hG, hHG⟩ := hRem
  have hρβ : ρ - (β : ℂ) ≠ 0 := sub_ne_zero.2 fun h_eq ↦ by simp [h_eq] at hρ
  refine ⟨fun s ↦ (C' : ℂ) / (s - β) - G s, ?_, ?_⟩
  · exact (analyticAt_const.div (analyticAt_id.sub analyticAt_const) hρβ).sub hG
  · filter_upwards [hHG] with z hz
    rw [← hz]
    ring

/-- **Theorem 5.2 in the form of `IsPolar`.** Suppose `IsPolar E r`: `|E v| ≤ C e^v` for `v ≥ 0`
and the transform `∫₀^∞ E(v) e^{(1-s)v} dv` has a meromorphic continuation with at most simple
poles of residue `r ρ` in `re ρ > 0`. Let `β > 0`. If `E(v) ≤ e^{(β-1)v}` for all large `v` and
the residues at real points to the right of `β` have real part `≥ 0`, then there is no pole in
`re s > β`: `r ρ = 0`. -/
theorem IsPolar.two_rail {E : ℝ → ℝ} {r : ℂ → ℂ} (h : New.IsPolar E r) {β : ℝ} (hβ : 0 < β)
    (hr : ∀ x : ℝ, β < x → 0 ≤ (r x).re)
    (hE_le : ∀ᶠ v : ℝ in atTop, E v ≤ Real.exp ((β - 1) * v)) {ρ : ℂ} (hρ : β < ρ.re) :
    r ρ = 0 := by
  obtain ⟨hE, C, Φ, hΦ, hE_growth, Φ_eq, Φ_res⟩ := h
  obtain ⟨τ₀, hτ₀⟩ := eventually_atTop.1 hE_le
  -- The function `g(v) = E(v) e^v`, with growth exponent `a = β + 2`.
  have hRem : Removable Φ ρ := by
    refine two_rail_function (g := fun v ↦ E v * Real.exp v) (a := β + 2) (K := |C|) (β := β)
      (C := 1) (τ₀ := τ₀) (hE.mul Real.measurable_exp) (fun v hv ↦ ?_) (fun x ↦ hΦ x)
      (fun s hs ↦ ?_) (by linarith) (fun v hv ↦ ?_)
      (fun ρ hρ ↦ ⟨r ρ, Φ_res ρ (hβ.trans hρ)⟩) (fun x c hx hc ↦ ?_) hρ
    · rw [abs_mul, Real.abs_exp]
      have h1 : Real.exp v * Real.exp v ≤ Real.exp ((β + 2) * v) := by
        rw [← Real.exp_add]
        exact Real.exp_le_exp.2 (by nlinarith)
      calc |E v| * Real.exp v ≤ C * Real.exp v * Real.exp v :=
            mul_le_mul_of_nonneg_right (hE_growth v hv) (Real.exp_pos _).le
        _ ≤ |C| * Real.exp v * Real.exp v := by
            gcongr
            exact le_abs_self C
        _ = |C| * (Real.exp v * Real.exp v) := by ring
        _ ≤ |C| * Real.exp ((β + 2) * v) := mul_le_mul_of_nonneg_left h1 (abs_nonneg C)
    · rw [Φ_eq s (by linarith)]
      refine integral_congr_ae (Eventually.of_forall fun v ↦ ?_)
      beta_reduce
      push_cast
      rw [mul_assoc, ← Complex.exp_add]
      congr 2
      ring
    · rw [one_mul]
      calc E v * Real.exp v ≤ Real.exp ((β - 1) * v) * Real.exp v :=
            mul_le_mul_of_nonneg_right (hτ₀ v hv) (Real.exp_pos v).le
        _ = Real.exp (β * v) := by rw [← Real.exp_add, sub_one_mul, sub_add_cancel]
    · have h_eq := tendsto_nhds_unique hc (Φ_res x (by simpa using hβ.trans hx))
      rw [h_eq]
      exact hr x hx
  exact tendsto_nhds_unique (Φ_res ρ (hβ.trans hρ)) hRem.tendsto_zero

end TwinLadder
