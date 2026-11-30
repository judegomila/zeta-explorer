import New.Reduction.Zeros.PrimeError

/-! Setup test: one grh-lean module is imported and one of its definitions is used. -/

namespace TwinLadder

noncomputable example (d : ℕ) [Fact d.Prime] (q : ℕ) [NeZero q] (x : ℝ) : ℝ := New.primeRemainder d q x

end TwinLadder
