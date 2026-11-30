import TwinLadder

/-! Axioms of the final theorems and of the main intermediate statements. -/

#print axioms TwinLadder.riemannHypothesis
#print axioms TwinLadder.riemannZeta_eq_zero_re
#print axioms TwinLadder.LFunction_ne_zero_of_half_lt_re
#print axioms TwinLadder.LFunction_eq_zero_re
#print axioms TwinLadder.LFunction_eq_zero_re_of_isPrimitive
#print axioms TwinLadder.main_inequality
#print axioms TwinLadder.totalRemainder_eq'
#print axioms TwinLadder.one_sided_bound
#print axioms TwinLadder.two_rail
#print axioms TwinLadder.IsPolar.two_rail
#print axioms TwinLadder.two_rail_function
#print axioms TwinLadder.isPolar_centredResponse
#print axioms TwinLadder.hadamard
#print axioms TwinLadder.criterion

-- The types of the final theorems are those of grh-lean's `Statements.lean` and of Mathlib.
example : RiemannHypothesis := TwinLadder.riemannHypothesis
example : RiemannZetaZerosOnLine := TwinLadder.riemannZeta_eq_zero_re
example : DirichletLNonvanishingRightOfHalf := TwinLadder.LFunction_ne_zero_of_half_lt_re
example : DirichletLZerosOnLine := TwinLadder.LFunction_eq_zero_re
example : PrimitiveDirichletLZerosOnLine := TwinLadder.LFunction_eq_zero_re_of_isPrimitive
