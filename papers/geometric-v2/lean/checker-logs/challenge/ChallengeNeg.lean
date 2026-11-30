import Statements

/-! Negative control for stmtcompare: the second statement is deliberately altered
(`s.re = 1 / 3`). The comparison against `Main` must reject it. -/

theorem riemannHypothesis : RiemannHypothesis := by
  sorry

theorem riemannZeta_eq_zero_re :
    ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 3 := by
  sorry

theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := by
  sorry

theorem LFunction_eq_zero_re : DirichletLZerosOnLine := by
  sorry

theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine := by
  sorry
