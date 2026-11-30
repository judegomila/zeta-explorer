import Mathlib

/-!
# The two-rail criterion (paper, Theorem 5.2), measure form

`two_rail`: let `μ` be a positive measure on the line whose transform
`s ↦ ∫ e^{-s|v|} dμ(v)` converges for real `s > a`, and let `H` be a meromorphic function on `ℂ`
that equals this transform in `re s > a`. If, in `re s > β`, the poles of `H` are at most simple
and the residues at real points have real part `≤ 0`, then `H` has no pole in `re s > β`.

The proof compares Taylor coefficients at the centres `σ` and `σ + iω`, `σ` real:

* one rail (positivity of the measure on the constant function): the Taylor coefficients of `H`
  at a real centre `σ` are `(-1)^n` times moments of a positive measure; hence
  `H ≥ 0` on the real axis to the left of `σ` as far as `H` has no pole, and a real pole with
  residue of real part `≤ 0` cannot be the first one;
* two rails (bridge inequality `|ν̂(ω)| ≤ ν(I)`): the Taylor coefficients at `σ + iω` are bounded
  in absolute value by those at `σ`, so the radius of convergence at `σ + iω` is at least the
  radius at `σ`.

Only Mathlib is used.
-/

noncomputable section

open Filter Topology MeasureTheory Set ProbabilityTheory Metric
open scoped ENNReal NNReal

namespace TwinLadder

/-! ### Removable points -/

/-- `H` has no pole at `ρ`: it agrees on a punctured neighbourhood of `ρ` with a function that is
analytic at `ρ`. -/
def Removable (H : ℂ → ℂ) (ρ : ℂ) : Prop :=
  ∃ G : ℂ → ℂ, AnalyticAt ℂ G ρ ∧ H =ᶠ[𝓝[≠] ρ] G

lemma removable_of_tendsto_zero {H : ℂ → ℂ} {ρ : ℂ} (hH : MeromorphicAt H ρ)
    (h : Tendsto (fun z ↦ (z - ρ) * H z) (𝓝[≠] ρ) (𝓝 0)) : Removable H ρ := by
  let G : ℂ → ℂ := fun z ↦ (z - ρ) • H z
  have hG_mero : MeromorphicAt G ρ := by
    have h1 : MeromorphicAt (fun z : ℂ ↦ z - ρ) ρ := by fun_prop
    exact h1.smul hH
  have hG_cont : ContinuousAt G ρ := by
    rw [continuousAt_iff_punctured_nhds]
    simpa [G] using h
  obtain ⟨p, hp⟩ : AnalyticAt ℂ G ρ := hG_mero.analyticAt hG_cont
  exact ⟨dslope G ρ, hp.has_fpower_series_dslope_fslope.analyticAt,
    ((eqOn_dslope_sub_smul H ρ).eventuallyEq_of_mem self_mem_nhdsWithin).symm⟩

lemma Removable.tendsto_zero {H : ℂ → ℂ} {ρ : ℂ} (h : Removable H ρ) :
    Tendsto (fun z ↦ (z - ρ) * H z) (𝓝[≠] ρ) (𝓝 0) := by
  obtain ⟨G, hG, hHG⟩ := h
  have h1 : Tendsto (fun z : ℂ ↦ (z - ρ) * G z) (𝓝 ρ) (𝓝 ((ρ - ρ) * G ρ)) :=
    ((continuous_id.sub continuous_const).continuousAt.mul hG.continuousAt)
  rw [sub_self, zero_mul] at h1
  refine (h1.mono_left nhdsWithin_le_nhds).congr' ?_
  filter_upwards [hHG] with z hz
  rw [hz]

lemma Removable.eventually {H : ℂ → ℂ} {ρ : ℂ} (h : Removable H ρ) :
    ∀ᶠ s in 𝓝 ρ, Removable H s := by
  obtain ⟨G, hG, hHG⟩ := h
  have h2 : ∀ᶠ s in 𝓝 ρ, ∀ᶠ z in 𝓝 s, z ∈ ({ρ}ᶜ : Set ℂ) → H z = G z :=
    eventually_eventually_nhds.2 (eventually_nhdsWithin_iff.1 hHG)
  filter_upwards [hG.eventually_analyticAt, h2] with s hs1 hs2
  by_cases hs : s = ρ
  · rw [hs]
    exact ⟨G, hG, hHG⟩
  · refine ⟨G, hs1, ?_⟩
    have h3 : ∀ᶠ z in 𝓝 s, H z = G z := by
      filter_upwards [hs2, isOpen_ne.mem_nhds hs] with z hz hz'
      exact hz hz'
    exact h3.filter_mono nhdsWithin_le_nhds

/-! ### Taylor series and poles -/

/-- The Taylor series of `H` at `z`. -/
def taylor (H : ℂ → ℂ) (z : ℂ) : FormalMultilinearSeries ℂ ℂ ℂ :=
  FormalMultilinearSeries.ofScalars ℂ (fun n ↦ iteratedDeriv n H z / (n.factorial : ℂ))

/-- If `H` has no pole in the disc of radius `R` about `z`, its Taylor series at `z` converges in
the disc, to `H` at every point of continuity. -/
lemma taylor_of_removable {H : ℂ → ℂ} {z : ℂ} {R : ℝ} (hR : 0 < R) (hz : AnalyticAt ℂ H z)
    (hrem : ∀ ρ ∈ ball z R, Removable H ρ) :
    ENNReal.ofReal R ≤ (taylor H z).radius ∧
      ∀ s ∈ ball z R, ContinuousAt H s →
        HasSum (fun n : ℕ ↦ iteratedDeriv n H z / (n.factorial : ℂ) * (s - z) ^ n) (H s) := by
  lift R to ℝ≥0 using hR.le
  have hR' : 0 < R := by exact_mod_cast hR
  rw [ENNReal.ofReal_coe_nnreal]
  have hrem' : ∀ ρ ∈ ball z (R : ℝ), ∃ G : ℂ → ℂ, AnalyticAt ℂ G ρ ∧ H =ᶠ[𝓝[≠] ρ] G := hrem
  choose! G hG_an hG_eq using hrem'
  let g0 : ℂ → ℂ := fun ρ ↦ G ρ ρ
  have hA : ∀ ρ ∈ ball z (R : ℝ), g0 =ᶠ[𝓝 ρ] G ρ := by
    intro ρ hρ
    have e1 : ∀ᶠ s in 𝓝 ρ, AnalyticAt ℂ (G ρ) s := (hG_an ρ hρ).eventually_analyticAt
    have e2 : ∀ᶠ s in 𝓝 ρ, ∀ᶠ t in 𝓝 s, t ∈ ({ρ}ᶜ : Set ℂ) → H t = G ρ t :=
      eventually_eventually_nhds.2 (eventually_nhdsWithin_iff.1 (hG_eq ρ hρ))
    have e3 : ∀ᶠ s in 𝓝 ρ, s ∈ ball z (R : ℝ) := isOpen_ball.mem_nhds hρ
    filter_upwards [e1, e2, e3] with s h1 h2 h3
    by_cases hs : s = ρ
    · rw [hs]
    · have hH : H =ᶠ[𝓝[≠] s] G ρ := by
        have h4 : ∀ᶠ t in 𝓝 s, H t = G ρ t := by
          filter_upwards [h2, isOpen_ne.mem_nhds hs] with t ht ht'
          exact ht ht'
        exact h4.filter_mono nhdsWithin_le_nhds
      have hGG : G s =ᶠ[𝓝[≠] s] G ρ := (hG_eq s h3).symm.trans hH
      have t1 : Tendsto (G s) (𝓝[≠] s) (𝓝 (G s s)) :=
        (hG_an s h3).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
      have t2 : Tendsto (G ρ) (𝓝[≠] s) (𝓝 (G ρ s)) :=
        h1.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
      exact tendsto_nhds_unique (t1.congr' hGG) t2
  have hB : ∀ ρ ∈ ball z (R : ℝ), AnalyticAt ℂ g0 ρ :=
    fun ρ hρ ↦ (hG_an ρ hρ).congr (hA ρ hρ).symm
  have hz_mem : z ∈ ball z (R : ℝ) := mem_ball_self hR
  have hval : ∀ s ∈ ball z (R : ℝ), ContinuousAt H s → H s = g0 s := by
    intro s hs hcont
    have t1 : Tendsto H (𝓝[≠] s) (𝓝 (H s)) := hcont.tendsto.mono_left nhdsWithin_le_nhds
    have t2 : Tendsto (G s) (𝓝[≠] s) (𝓝 (G s s)) :=
      (hG_an s hs).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
    exact tendsto_nhds_unique t1 (t2.congr' (hG_eq s hs).symm)
  have hC : H =ᶠ[𝓝 z] g0 := by
    have h1 := eventually_nhdsWithin_iff.1 (hG_eq z hz_mem)
    filter_upwards [h1, hA z hz_mem] with s hs1 hs2
    by_cases hs : s = z
    · rw [hs]
      exact hval z hz_mem hz.continuousAt
    · rw [hs2]
      exact hs1 hs
  have h_taylor : HasFPowerSeriesAt H (taylor H z) z := hz.hasFPowerSeriesAt
  -- On every smaller closed disc, Cauchy's formula gives the power series.
  have hr : ∀ r : ℝ≥0, 0 < r → r < R → HasFPowerSeriesOnBall g0 (taylor H z) z r := by
    intro r hr0 hrR
    have hd : DifferentiableOn ℂ g0 (closedBall z r) := fun ρ hρ ↦
      (hB ρ (closedBall_subset_ball (by exact_mod_cast hrR) hρ)).differentiableAt.differentiableWithinAt
    have hfps := hd.hasFPowerSeriesOnBall hr0
    have heq : cauchyPowerSeries g0 z r = taylor H z :=
      (hfps.hasFPowerSeriesAt.congr hC.symm).eq_formalMultilinearSeries h_taylor
    rwa [heq] at hfps
  refine ⟨ENNReal.le_of_forall_nnreal_lt fun r hrR ↦ ?_, fun s hs hcont ↦ ?_⟩
  · rcases eq_or_ne r 0 with rfl | h0
    · simp
    · exact (hr r (pos_iff_ne_zero.2 h0) (by exact_mod_cast hrR)).r_le
  · obtain ⟨r, hr1, hr2⟩ := exists_between (mem_ball.1 hs)
    lift r to ℝ≥0 using (dist_nonneg.trans hr1.le)
    have hr0 : 0 < r := by exact_mod_cast dist_nonneg.trans_lt hr1
    have hmem : s ∈ Metric.eball z (r : ℝ≥0∞) := by
      rw [Metric.eball_coe]
      exact hr1
    have hsum := (hr r hr0 (by exact_mod_cast hr2)).hasSum_sub hmem
    rw [← hval s hs hcont] at hsum
    simp only [taylor, FormalMultilinearSeries.ofScalars_apply_eq, smul_eq_mul] at hsum
    exact hsum

/-- If the Taylor series of a meromorphic function `H` at `z` has radius at least `R`, then `H`
has no pole in the disc of radius `R` about `z`. -/
lemma removable_of_le_radius {H : ℂ → ℂ} {z : ℂ} {R : ℝ} (hR : 0 < R)
    (hmero : ∀ ρ : ℂ, MeromorphicAt H ρ) (hz : AnalyticAt ℂ H z)
    (hrad : ENNReal.ofReal R ≤ (taylor H z).radius) {ρ : ℂ} (hρ : ρ ∈ ball z R) :
    Removable H ρ := by
  lift R to ℝ≥0 using hR.le
  rw [ENNReal.ofReal_coe_nnreal] at hrad
  obtain ⟨p, hp⟩ : ∃ p, p = taylor H z := ⟨_, rfl⟩
  rw [← hp] at hrad
  have hp_pos : 0 < p.radius := lt_of_lt_of_le (by exact_mod_cast hR) hrad
  have h0 : HasFPowerSeriesOnBall p.sum p 0 p.radius := p.hasFPowerSeriesOnBall hp_pos
  let g : ℂ → ℂ := fun s ↦ p.sum (s - z)
  have hg : HasFPowerSeriesOnBall g p z p.radius := by
    have h1 := h0.comp_sub z
    simpa [g] using h1
  have hg_an : ∀ s ∈ ball z (R : ℝ), AnalyticAt ℂ g s := by
    intro s hs
    have hmem : s ∈ Metric.eball z (R : ℝ≥0∞) := by
      rw [Metric.eball_coe]
      exact hs
    exact hg.analyticAt_of_mem (lt_of_lt_of_le (Metric.mem_eball.1 hmem) hrad)
  have hHg : H =ᶠ[𝓝 z] g := by
    have h1 : HasFPowerSeriesAt H p z := by
      rw [hp]
      exact hz.hasFPowerSeriesAt
    filter_upwards [h1.eventually_hasSum_sub, hg.hasFPowerSeriesAt.eventually_hasSum_sub]
      with s a b using a.unique b
  have hU : IsPreconnected (ball z (R : ℝ)) := (convex_ball z R).isPreconnected
  have hmero_sub : MeromorphicOn (H - g) (ball z (R : ℝ)) :=
    fun s hs ↦ (hmero s).sub (hg_an s hs).meromorphicAt
  have hz_mem : z ∈ ball z (R : ℝ) := mem_ball_self hR
  have order_z : meromorphicOrderAt (H - g) z = ⊤ :=
    meromorphicOrderAt_eq_top_iff.mpr <| eventually_nhdsWithin_of_eventually_nhds <| by
      filter_upwards [hHg] with s hs
      simp [hs]
  have key : H =ᶠ[𝓝[≠] ρ] g :=
    eventuallyEq_iff_sub.mpr <| meromorphicOrderAt_eq_top_iff.mp <| by_contra fun hne ↦
      hmero_sub.meromorphicOrderAt_ne_top_of_isPreconnected hU hρ hz_mem hne order_z
  exact ⟨g, hg_an ρ hρ, key⟩

/-! ### The transform of a positive measure -/

/-- The rails of Definition 2.7 are the vectors `1` and `e^{-iωτ}` of `L²(ν)`; their Gram matrix
has the diagonal entries `ν(I)` and the off-diagonal entry `ν̂(ω)`, the transform below. -/
def railTransform (ν : Measure ℝ) (ω : ℝ) : ℂ :=
  ∫ τ, Complex.exp (-(Complex.I * ω * τ)) ∂ν

/-- **Corollary 2.8 (bridge inequality).** `|ν̂(ω)| ≤ ν(I)` for a positive finite measure `ν`. -/
theorem bridge (ν : Measure ℝ) [IsFiniteMeasure ν] (ω : ℝ) :
    ‖railTransform ν ω‖ ≤ ν.real Set.univ := by
  calc ‖railTransform ν ω‖ ≤ ∫ τ, ‖Complex.exp (-(Complex.I * ω * τ))‖ ∂ν :=
        norm_integral_le_integral_norm _
    _ = ∫ _τ, (1 : ℝ) ∂ν := by
        refine integral_congr_ae (Eventually.of_forall fun τ ↦ ?_)
        beta_reduce
        rw [Complex.norm_exp]
        simp
    _ = ν.real Set.univ := by simp

/-- The determinant of the Gram matrix of the two rails is non-negative
(Lemma 2.6 (i) for the rails). -/
theorem rail_gram_det_nonneg (ν : Measure ℝ) [IsFiniteMeasure ν] (ω : ℝ) :
    0 ≤ ν.real Set.univ ^ 2 - ‖railTransform ν ω‖ ^ 2 := by
  have h1 := bridge ν ω
  have h2 := norm_nonneg (railTransform ν ω)
  nlinarith

/-- The moments `∫ |v|^n e^{-σ|v|} dμ(v)` of the measure `e^{-σ|v|} dμ(v)`. -/
def moment (μ : Measure ℝ) (n : ℕ) (σ : ℝ) : ℝ :=
  ∫ v, |v| ^ n * Real.exp (σ * -|v|) ∂μ

lemma moment_nonneg (μ : Measure ℝ) (n : ℕ) (σ : ℝ) : 0 ≤ moment μ n σ :=
  integral_nonneg fun v ↦ by positivity

/-- One rail: at a real centre the derivatives of the transform are `(-1)^n` times the moments of
a positive measure. -/
lemma iteratedDeriv_transform_real {μ : Measure ℝ} {σ : ℝ}
    (hσ : σ ∈ interior (integrableExpSet (fun v : ℝ ↦ -|v|) μ)) (n : ℕ) :
    iteratedDeriv n (complexMGF (fun v : ℝ ↦ -|v|) μ) (σ : ℂ) =
      (((-1) ^ n * moment μ n σ : ℝ) : ℂ) := by
  have hσ' : (σ : ℂ).re ∈ interior (integrableExpSet (fun v : ℝ ↦ -|v|) μ) := by simpa using hσ
  calc iteratedDeriv n (complexMGF (fun v : ℝ ↦ -|v|) μ) (σ : ℂ)
      = ∫ v, (((-1) ^ n * (|v| ^ n * Real.exp (σ * -|v|)) : ℝ) : ℂ) ∂μ := by
        rw [iteratedDeriv_complexMGF hσ' n]
        refine integral_congr_ae (Eventually.of_forall fun v ↦ ?_)
        beta_reduce
        push_cast
        rw [neg_pow ((|v| : ℝ) : ℂ) n]
        ring
    _ = (((-1) ^ n * moment μ n σ : ℝ) : ℂ) := by
        rw [integral_complex_ofReal, integral_const_mul]
        rfl

/-- Two rails: at any centre `σ + iω` the derivatives of the transform are bounded in absolute
value by the moments at the real centre `σ`. This is the bridge inequality `|ν̂_N(ω)| ≤ ν_N(I)`
for the positive measure `dν_N(v) = |v|^N e^{-σ|v|} dμ(v)`, in the form of the triangle
inequality for the integral (`bridge`). -/
lemma norm_iteratedDeriv_transform_le {μ : Measure ℝ} {z : ℂ}
    (hz : z.re ∈ interior (integrableExpSet (fun v : ℝ ↦ -|v|) μ)) (n : ℕ) :
    ‖iteratedDeriv n (complexMGF (fun v : ℝ ↦ -|v|) μ) z‖ ≤ moment μ n z.re := by
  rw [iteratedDeriv_complexMGF hz n]
  refine (norm_integral_le_integral_norm _).trans (le_of_eq ?_)
  refine integral_congr_ae (Eventually.of_forall fun v ↦ ?_)
  beta_reduce
  rw [norm_mul, norm_pow, Complex.norm_exp, Complex.norm_real, Real.norm_eq_abs, abs_neg, abs_abs,
    Complex.re_mul_ofReal]

lemma re_nonneg_im_zero_of_hasSum {f : ℕ → ℂ} {c : ℂ} {t : ℕ → ℝ} (ht : ∀ n, 0 ≤ t n)
    (hf : ∀ n, f n = (t n : ℂ)) (h : HasSum f c) : 0 ≤ c.re ∧ c.im = 0 := by
  have h1 : HasSum (fun n ↦ (f n).re) c.re := by simpa using Complex.reCLM.hasSum h
  have h2 : HasSum (fun n ↦ (f n).im) c.im := by simpa using Complex.imCLM.hasSum h
  constructor
  · refine h1.nonneg fun n ↦ ?_
    rw [hf n, Complex.ofReal_re]
    exact ht n
  · have h3 : (fun n ↦ (f n).im) = fun _ ↦ (0 : ℝ) := funext fun n ↦ by
      rw [hf n, Complex.ofReal_im]
    rw [h3] at h2
    exact h2.unique hasSum_zero

/-! ### The criterion -/

/-- **Theorem 5.2 (two-rail criterion), measure form.** -/
theorem two_rail {μ : Measure ℝ} {a β : ℝ} {H : ℂ → ℂ}
    (hμ : Ioi a ⊆ integrableExpSet (fun v : ℝ ↦ -|v|) μ)
    (hH : ∀ ρ : ℂ, MeromorphicAt H ρ)
    (hHeq : ∀ s : ℂ, a < s.re → H s = complexMGF (fun v : ℝ ↦ -|v|) μ s)
    (hsimple : ∀ ρ : ℂ, β < ρ.re →
      ∃ c : ℂ, Tendsto (fun z ↦ (z - ρ) * H z) (𝓝[≠] ρ) (𝓝 c))
    (hreal : ∀ (x : ℝ) (c : ℂ), β < x →
      Tendsto (fun z ↦ (z - x) * H z) (𝓝[≠] (x : ℂ)) (𝓝 c) → c.re ≤ 0)
    {ρ : ℂ} (hρ : β < ρ.re) : Removable H ρ := by
  obtain ⟨F, hF⟩ : ∃ F, F = complexMGF (fun v : ℝ ↦ -|v|) μ := ⟨_, rfl⟩
  have hint : Ioi a ⊆ interior (integrableExpSet (fun v : ℝ ↦ -|v|) μ) :=
    interior_maximal hμ isOpen_Ioi
  have hFan : ∀ z : ℂ, a < z.re → AnalyticAt ℂ F z := fun z hz ↦ by
    rw [hF]
    exact analyticAt_complexMGF (hint hz)
  have hHF : ∀ z : ℂ, a < z.re → H =ᶠ[𝓝 z] F := fun z hz ↦ by
    filter_upwards [(isOpen_lt continuous_const Complex.continuous_re).mem_nhds hz] with s hs
    rw [hF]
    exact hHeq s hs
  have hHan : ∀ z : ℂ, a < z.re → AnalyticAt ℂ H z :=
    fun z hz ↦ (hFan z hz).congr (hHF z hz).symm
  -- One rail: the Taylor coefficients at a real centre.
  have hcoeff : ∀ σ : ℝ, a < σ → ∀ n : ℕ,
      iteratedDeriv n H (σ : ℂ) = (((-1) ^ n * moment μ n σ : ℝ) : ℂ) := fun σ hσ n ↦ by
    rw [(hHF (σ : ℂ) (by simpa using hσ)).iteratedDeriv_eq n, hF]
    exact iteratedDeriv_transform_real (hint hσ) n
  -- Two rails: the radius of convergence at `σ + iω` is at least the radius at `σ`.
  have hbridge : ∀ z : ℂ, a < z.re →
      (taylor H (z.re : ℂ)).radius ≤ (taylor H z).radius := by
    intro z hz
    refine FormalMultilinearSeries.radius_le_of_le fun n ↦ ?_
    rw [taylor, taylor, FormalMultilinearSeries.ofScalars_norm,
      FormalMultilinearSeries.ofScalars_norm, norm_div, norm_div]
    gcongr
    rw [(hHF z hz).iteratedDeriv_eq n, hcoeff z.re hz n, hF]
    refine (norm_iteratedDeriv_transform_le (hint hz) n).trans (le_of_eq ?_)
    rw [Complex.norm_real, Real.norm_eq_abs, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
      abs_of_nonneg (moment_nonneg μ n z.re)]
  -- The abscissa `θ` to the right of which `H` has no pole.
  let S : Set ℝ := {θ | β ≤ θ ∧ ∀ ρ : ℂ, θ < ρ.re → Removable H ρ}
  have hS_mem : max a β ∈ S := ⟨le_max_right _ _, fun ρ hρ ↦
    ⟨F, hFan ρ ((le_max_left _ _).trans_lt hρ),
      (hHF ρ ((le_max_left _ _).trans_lt hρ)).filter_mono nhdsWithin_le_nhds⟩⟩
  have hS_bdd : BddBelow S := ⟨β, fun θ hθ ↦ hθ.1⟩
  have hS_ne : S.Nonempty := ⟨_, hS_mem⟩
  obtain ⟨θ, hθ_def⟩ : ∃ θ, θ = sInf S := ⟨_, rfl⟩
  have hβθ : β ≤ θ := by
    rw [hθ_def]
    exact le_csInf hS_ne fun t ht ↦ ht.1
  have hθ : ∀ ρ : ℂ, θ < ρ.re → Removable H ρ := fun ρ hρ ↦ by
    rw [hθ_def] at hρ
    obtain ⟨t, ht, htρ⟩ := exists_lt_of_csInf_lt hS_ne hρ
    exact ht.2 ρ htρ
  suffices h : θ = β by exact hθ ρ (h ▸ hρ)
  by_contra hne
  have hβlt : β < θ := lt_of_le_of_ne hβθ (Ne.symm hne)
  -- The first centre `σ`, real, to the right of `a` and of `θ`.
  obtain ⟨σ, hσ_def⟩ : ∃ σ, σ = max a θ + 1 := ⟨_, rfl⟩
  have hσa : a < σ := by
    have := le_max_left a θ
    linarith
  have hσθ : θ < σ := by
    have := le_max_right a θ
    linarith
  obtain ⟨L, hL_def⟩ : ∃ L, L = σ - θ := ⟨_, rfl⟩
  have hL : 0 < L := by linarith
  have hσa' : a < (σ : ℂ).re := by simpa using hσa
  have hball : ∀ s : ℂ, s ∈ ball (σ : ℂ) L → θ < s.re := by
    intro s hs
    rw [mem_ball, dist_eq_norm] at hs
    have h1 : |(s - σ).re| ≤ ‖s - σ‖ := Complex.abs_re_le_norm _
    rw [Complex.sub_re, Complex.ofReal_re] at h1
    have h2 := (abs_le.1 h1).1
    linarith
  obtain ⟨-, hsum⟩ := taylor_of_removable hL (hHan σ hσa') (fun s hs ↦ hθ s (hball s hs))
  -- One rail: the point `θ` is not a pole.
  obtain ⟨c, hc⟩ := hsimple (θ : ℂ) (by simpa using hβlt)
  have hc_re : c.re ≤ 0 := hreal θ c hβlt hc
  have tendsto_real : Tendsto (fun x : ℝ ↦ (x : ℂ)) (𝓝[>] θ) (𝓝[≠] (θ : ℂ)) :=
    tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _
      (Complex.continuous_ofReal.continuousAt.tendsto.mono_left nhdsWithin_le_nhds)
      (by
        filter_upwards [self_mem_nhdsWithin] with x hx
        exact fun h ↦ (LT.lt.ne' hx) (Complex.ofReal_injective h))
  have hpos : ∀ᶠ x : ℝ in 𝓝[>] θ,
      0 ≤ (((x : ℂ) - θ) * H x).re ∧ (((x : ℂ) - θ) * H x).im = 0 := by
    have e1 : ∀ᶠ x : ℝ in 𝓝[>] θ, AnalyticAt ℂ H x :=
      tendsto_real.eventually (hH θ).eventually_analyticAt
    filter_upwards [e1, Ioo_mem_nhdsGT hσθ] with x hx1 hx2
    have hxball : (x : ℂ) ∈ ball (σ : ℂ) L := by
      rw [mem_ball, dist_eq_norm, ← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs,
        abs_lt]
      constructor <;> linarith [hx2.1, hx2.2]
    have hs := hsum x hxball hx1.continuousAt
    obtain ⟨h_re, h_im⟩ := re_nonneg_im_zero_of_hasSum
      (t := fun n ↦ moment μ n σ / n.factorial * (σ - x) ^ n)
      (fun n ↦ by
        have h1 := moment_nonneg μ n σ
        have h2 : 0 ≤ σ - x := by linarith [hx2.2]
        positivity)
      (fun n ↦ by
        rw [hcoeff σ hσa n]
        push_cast
        rw [show (σ : ℂ) - x = -((x : ℂ) - σ) by ring, neg_pow ((x : ℂ) - σ) n]
        ring) hs
    constructor
    · rw [← Complex.ofReal_sub, Complex.re_ofReal_mul]
      exact mul_nonneg (by linarith [hx2.1]) h_re
    · rw [← Complex.ofReal_sub, Complex.im_ofReal_mul, h_im, mul_zero]
  have c_re : 0 ≤ c.re :=
    ge_of_tendsto ((Complex.continuous_re.tendsto c).comp (hc.comp tendsto_real))
      (hpos.mono fun x h ↦ h.1)
  have c_im : c.im = 0 :=
    tendsto_nhds_unique ((Complex.continuous_im.tendsto c).comp (hc.comp tendsto_real))
      (tendsto_const_nhds.congr' (hpos.mono fun x h ↦ h.2.symm))
  have c0 : c = 0 := Complex.ext (le_antisymm hc_re c_re) c_im
  rw [c0] at hc
  have hremθ : Removable H θ := removable_of_tendsto_zero (hH θ) hc
  obtain ⟨δ, hδ, hδ_ball⟩ := Metric.eventually_nhds_iff.1 hremθ.eventually
  -- A larger disc about `σ` without poles.
  obtain ⟨ε, hε_def⟩ : ∃ ε, ε = min 1 (δ ^ 2 / (2 * L + 2)) := ⟨_, rfl⟩
  have hε : 0 < ε := by
    rw [hε_def]
    exact lt_min one_pos (by positivity)
  have hε1 : ε ≤ 1 := by
    rw [hε_def]
    exact min_le_left _ _
  have hε2 : ε * (2 * L + 2) ≤ δ ^ 2 := by
    have h1 : ε ≤ δ ^ 2 / (2 * L + 2) := by
      rw [hε_def]
      exact min_le_right _ _
    exact (le_div_iff₀ (by positivity)).1 h1
  have hσ' : σ = θ + L := by linarith
  have hrem2 : ∀ s : ℂ, s ∈ ball (σ : ℂ) (L + ε) → Removable H s := by
    intro s hs
    by_cases h : θ < s.re
    · exact hθ s h
    · refine hδ_ball ?_
      rw [not_lt] at h
      rw [mem_ball, dist_eq_norm] at hs
      rw [dist_eq_norm]
      have hs2 : ‖s - σ‖ ^ 2 < (L + ε) ^ 2 := pow_lt_pow_left₀ hs (norm_nonneg _) two_ne_zero
      rw [Complex.sq_norm, Complex.normSq_apply] at hs2
      simp only [Complex.sub_re, Complex.sub_im, Complex.ofReal_re, Complex.ofReal_im,
        sub_zero] at hs2
      rw [hσ'] at hs2
      have hgoal : ‖s - θ‖ ^ 2 < δ ^ 2 := by
        rw [Complex.sq_norm, Complex.normSq_apply]
        simp only [Complex.sub_re, Complex.sub_im, Complex.ofReal_re, Complex.ofReal_im, sub_zero]
        nlinarith [mul_nonneg hL.le (sub_nonneg.2 h), mul_le_mul_of_nonneg_left hε1 hε.le]
      exact lt_of_pow_lt_pow_left₀ 2 hδ.le hgoal
  have hLε : 0 < L + ε := by linarith
  have hrad : ENNReal.ofReal (L + ε) ≤ (taylor H (σ : ℂ)).radius :=
    (taylor_of_removable hLε (hHan σ hσa') hrem2).1
  -- Two rails: no pole in `re s > θ - ε`.
  have hall : ∀ ρ : ℂ, θ - ε < ρ.re → Removable H ρ := by
    intro ρ hρ'
    by_cases h : θ < ρ.re
    · exact hθ ρ h
    · rw [not_lt] at h
      have hz : a < (⟨σ, ρ.im⟩ : ℂ).re := hσa
      have hrad' : ENNReal.ofReal (L + ε) ≤ (taylor H ⟨σ, ρ.im⟩).radius :=
        hrad.trans (hbridge ⟨σ, ρ.im⟩ hz)
      refine removable_of_le_radius hLε hH (hHan _ hz) hrad' ?_
      rw [mem_ball, dist_eq_norm]
      have h_eq : ρ - (⟨σ, ρ.im⟩ : ℂ) = ((ρ.re - σ : ℝ) : ℂ) := by
        apply Complex.ext <;> simp
      rw [h_eq, Complex.norm_real, Real.norm_eq_abs, abs_lt]
      constructor <;> linarith
  have hmem : max β (θ - ε) ∈ S :=
    ⟨le_max_left _ _, fun ρ hρ' ↦ hall ρ ((le_max_right _ _).trans_lt hρ')⟩
  have h1 : θ ≤ max β (θ - ε) := hθ_def.trans_le (csInf_le hS_bdd hmem)
  have h2 : max β (θ - ε) < θ := max_lt hβlt (by linarith)
  linarith

end TwinLadder
