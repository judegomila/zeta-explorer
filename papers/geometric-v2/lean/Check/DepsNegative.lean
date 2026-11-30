import Check.DepsLib
import New.Reduction.PrimeSums

/-!
Test of the checker. Each declaration below uses, directly or through one of our own
declarations, a grh-lean proof that our development may not use. The checker must report each.
-/

open New Finset

namespace TwinLadder.Check.Negative

/-- Direct use of a forbidden name. -/
theorem bad₁ {P : Parameters} (D : Data P) :
    D.totalRemainder =
      D.a * (#D.bPlaces * (primeRemainder P.d P.q₀ D.x - primeRemainder P.d P.q₀ D.x₁) +
        #D.aPlaces * primeRemainder P.d 1 D.x₁) := D.totalRemainder_eq

/-- Indirect use, through one of our own declarations. -/
theorem bad₂ {P : Parameters} (D : Data P) : D.totalRemainder = D.totalRemainder := by
  rw [bad₁ D]

/-- Use of a grh-lean theorem that is not forbidden by name and not in the whitelist. -/
theorem bad₃ {P : Parameters} (D : Data P) : D.x ^ 4 * D.f * D.a ≤ D.mainAmount := D.le_mainAmount

/-- A declaration that uses only whitelisted Imports: the checker must accept it. -/
theorem good {P : Parameters} (D : Data P) : 0 ≤ D.mainAmount := D.mainAmount_nonneg

end TwinLadder.Check.Negative

#check_deps_fails TwinLadder.Check.Negative.bad₁
#check_deps_fails TwinLadder.Check.Negative.bad₂
#check_deps_fails TwinLadder.Check.Negative.bad₃
#check_deps TwinLadder.Check.Negative.good
