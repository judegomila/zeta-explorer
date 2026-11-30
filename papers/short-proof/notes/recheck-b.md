# Recheck B: corrections and controls in p06 to p10 (2026-11-26)

Scope: `tex/p06.tex` to `tex/p10.tex` as they stand now, against `grh-lean/grh/src` (read only; nothing
run from that directory). For each part: (a) every defect of `notes/pNN.verify.md` and every entry of the change log
of `notes/pNN.md` was looked up in the current tex and compared again with the Lean declaration or proof body;
(b) at least 12 numbered statements that the first checker marked faithful were compared again with the Lean
signature (with the `variable`, `omit` and `open Norms.*` lines in force where they matter).

Result: no item needs correction.

| part | corrections rechecked | fixed | new error nearby | controls | controls faithful |
|---|---|---|---|---|---|
| p06 | 10 | 10 | 0 | 13 | 13 |
| p07 | 3 | 3 | 0 | 12 | 12 |
| p08 | 6 | 6 | 0 | 12 | 12 |
| p09 | 9 | 9 | 0 | 12 | 12 |
| p10 | 0 (first check found none) | n/a | n/a | 12 | 12 |
| total | 28 | 28 | 0 | 61 | 61 |

Counts: 89 items checked; 89 faithful; 0 imprecise; 0 false; 0 gaps.

## p06

Corrections.

- F1, Definition of `Floors.IntegralPlace.IsLatticeData` (tex line 1776). Now
  `P_F = {y^{-1} u y : y in G, u in U} · K(g_F)`. Lean (`StandardLevel.lean`, field
  `volume_le_and_boxSet_closePairs_positions_eq`):
  `F.positions = {y⁻¹ * u * y | (y : T.G) (u ∈ T.besselU)} * F.congruenceSubgroup`. `y` ranges over the group, `u`
  over `besselU`; no `y` is bound earlier in the file's `variable` line, so the set-builder binds it. Agrees. The other
  clauses were reread against the structure: `IsUnimodular integers T.splitGram`, `IsIntMatrix`, level unit integral
  and fixed by the involution; `volume intUnits ≤ topFloorMeasure boxSet`, `boxSet = unitaryLevel integers 1`,
  `measureH boxSet = 1`, `closePairs = congruentPairs 𝔰 levelUnit`; the isotropic vector
  (`star u ᵥ* splitGram = Pi.single (besselFrame top) 1`, `u (besselFrame top) = 0`); for "large":
  `PlaceData ι T (m + 1)`, `idealZeta integers m ^ n ≤ ofReal (1 + 2⁻¹ ^ n)`, `m < 9 n`, `53 n ≤ card ι`,
  `ψ (x + star x) = 1`, unimodularity. `IntermediateGroup`, `unipotentMass`, `massIntegral` (inner integral over
  `Z` of `χ(y x y⁻¹)`), `massRatio` agree with `BesselVector.lean:184-224`. No other place of the part describes the
  position set (search for `y^{-1}uy`, `P_F=`, `U·K`); line 1814 (`x ∈ U K(g_F)` for the support of `χ`) is a
  different statement and is unchanged.
- GAP 1, proof of `encard_setOf_isNearTermAt_and_le_termLattice_le` (lines 156-173): the three fields of `IsFrameSet`
  are as in `FramesOverLattice.lean:108` (near; over a block `(c, s, c_p)` for some `s`; separation modulo moves
  `u, u' ∈ classUnipotent₀ c`); cell rank named as a separate hypothesis of `IsFrameSet.encard_le`; exponents `2`,
  `270 n³`, `366 n⁴ + 2 n³(ϱ + l n + n ϱ)` as in the Lean `calc`. Fixed.
- GAP 2, proof of `HasCellRank.linearIndependent_mkQ_frameImage_and_sup_eq` (lines 293-327): hypotheses (i)-(iii) of
  `linearIndependent_mkQ_col_and_colSpan_sup_eq` as in `Denominators.lean:54`; for `γ f` the three Lean terms
  `commonIsotropic_le_colSpan_frameImage_coe`, `HasCellRank.eq_zero_of_mem_commonIsotropic` (top coefficient zero,
  `frameProducts_mulVec_eq_zero_of_shared` with its two cases, `paddedLeading` and the nonzero leading minor),
  `HasCellRank.exists_mem_commonIsotropic`; for `1 f` the proof body at `Denominators.lean:213-221`. Fixed.
  The sentence "(R) is a binder of the statement for `1 f` only; the lemmas cited for that case are stated in Lean
  without it" is correct: `HasCellRank.inv` (`BorderedDeterminant.lean:492`, inside the section whose line 480 is
  `omit [HasPrimitiveRoot5040 E]`), `HasCellRank.flagSpan_one_sup_commonIsotropic` (`TermStructure.lean:673`) and
  `frameImage_one_mulVec_mem_commonIsotropic_iff` carry no such instance. The first report's suggested sentence
  ("(R) enters through `HasCellRank.inv` ...") was not right; the paper's text is.
- GAP 3, proof of the gains theorem (lines 1586-1597): `Gauge.sq_lintegral_le_mul_lintegral` (`Gains.lean:65`) is
  stated with `B, B'` measurable, left invariant under `R_j` (`partialUnitriangularGroup j`), zero off the near
  points, the bound required where `f(g) ≠ 0`, constant `(∏_{a<j} μ_a(p_a⁻¹) · Λ^{10⁶n³})²`
  (`floorsConst = loss ^ (10^6 * n^3)`, `Depth.lean:296`) and measure `θ_{j-1} * ... * θ_0`
  (`descConv σ 0 j`, `FloorMeasures.lean:831`, unfolds to that order). Fixed.
- R1 (`meetNorm`, line 441: product over pairs (chosen place, Boolean), `Climbing.lean:216`; `actionAt` uses
  `idOrInvAdjoint`), R2 (squares of side 1/2, `Frequencies.lean:120-124`), R3 and the three further keyword lines
  (`exists_intermediateGroup_sieveSystem`, `exists_hasLocalBounds_of_isCutBessel`, `integral_lastEntryDensity` are
  `lemma`; `volume_integers_diff_intUnits_le` is `theorem`), R4 (`floorForm`: one integral against
  `groupMeasure.prod (partialGroupMeasure 0 j)`, `Densities.lean:106`), R5 (sentence on `evalFiber` removed): fixed.

Controls (all faithful): `Filling.sum_discriminant_inv_le` ((R) in force: the `omit` of line 682 ends with its
section at 763), `Filling.sum_pairDiscriminant_inv_le`, `Filling.secondMoment_remainingTerms_le`,
`sum_height_inv_cube_le`, `Filling.sieve` (the `omit [WeilData E] [T.StarStable]`, the two `let`s, the right side),
`Filling.linkSecondMoment_isOpenElement_le`, `Floors.Gauge.parseval_heisenbergMeasure_le` (with `CongrBelow`),
`Floors.Gauge.lintegral_weightedSquareIntegral_le` and `headDensity_mul_lintegral_le_mul_pairingNormSq`
(`floorConst`), `Floors.Gauge.lintegral_le_of_shells` (with `IsShell`, `FloorMassLe`, `shellNormalization`),
`Floors.IntegralPlace.exists_isLatticeData`, `...IsLargeLatticeData.enorm_floorForm_le`,
`...massIntegral_le_main_add_error`, `Filling.volume_integers_diff_intUnits_le`.

## p07

No change log in `notes/p07.md`; the editor applied the two corrections of the report.

- Table `tab:p7-moduli`, row `CriticalPair.isTameFor_mul_and_lValueProd_eq` (lines 1292-1297): the last factor is
  now `(lRatioProd ν z₀ ϑ)²`, as `Moduli.lean:412-414` (`D.lRatioProd p.character p.z ξ.toTameChar ^ 2`). Fixed.
- Standard data (line 540): "they are matched when z has entries in O
  (`areMatched_stdRowDatum_stdColDatum`)", as `LineGaussSums.lean:153` (`hs : IsIntMatrix O s`). Fixed.
- Proof of the Gram theorem, part (1) (lines 1543-1545): `S_{ϑ,i}` is `R_{i+1}(ϑ)` divided by the number of
  `Y 1 × RowIndex` matrices over the residue ring of `twistModulus ϑ 1`, as `NormOfChain.lean:171-189`. Fixed.

The other proof remarks of the report (wording of Table `tab:p7-lift`, use of hypothesis (1) in the parity step,
notation of the character in the grid square, the lemma through which the period identity is reached,
`exists_contDiff_witt_and_bump`) were listed as "none is a gap" and are unchanged in the tex. No class changes.

Controls (all faithful): `Data.integral_forms_long`, `Data.exists_hasSmallRatios_heightLe_liftDeterminant_div`,
`Data.mul_completion_cost_le`, `Data.HasSmallRatios` / `Data.IsRegularFamily`, `Data.singleLift_injective`,
`Exchange.exchange_identity` / `exchange_theorem` (quantifier order; `γ γ` on the right of `exchange_theorem`),
`Exchange.IsTriangle` (with `SquareCommutes`, `SquareAdjoint`, `HasSquareModuli`),
`Data.HasSmallRatios.heightLe_inv_rpow_mul_prod`, `Data.exists_chainDeterminant_pos_and_div_chainDeterminant_one_eq`,
`Exchange.norm_poincare_period_sub_le`, `Data.exists_lowerChain_integral_and_weylNormSq_le`,
`Data.exists_span_short_lifts_eq_top`.

## p08

Corrections.

- I1, Definition of `comparisonOp` (line 239): "the integer `hookNumberMinus j` (of type ℤ, read in ℂ)", positive by
  `hookNumber_pos`; `LiftVolumeHeight.lean:200-202`. Fixed.
- I2, Proposition `prop:p8-false-periods` (2), (3): `h₁` arbitrary, `x ∈ supportedOn n O.places`
  (`PeriodsOfFalseLifts.lean`, `(h₁ : Gf E N) {x : Gf E n} (hx : ...)`; `Gf.supportedOn` is component 1 outside
  `S ∪ S̄`). The rest of (2) and (3) was reread against both signatures (rank conditions `2#r + 2#N + 3 < #n` and
  `2#N + 5 < #n`, `projOn ... conjClosureᶜ φ = φ`, the conclusion with `rightStabilizer`). Fixed.
- G1, proof of `prop:p8-first` (2): compared line by line with `exists_isIntegralAndSmall_leftSideSeries`
  (`FirstFactors.lean:657-790`): scale `cgo² c₂ H c₀ conj(c₁) c`; data `1`, conjugated indicator, `addedDatum`;
  first and third kernel integral at `ιₚ ∘ conj`, second at `ιₚ`; sizes `e^{x₁}`, `e^{x₁}`, `e^{x₁} · N · B`;
  `q = card Φ · (natB + offWeight + gap + m · gap)`; duality lemma; `firstFactorSize_sq_le_exp`. Fixed.
- G2, proof of `prop:p8-carrier` (1): three inputs, the transport to the negated space
  (`exists_stdClassSum_modKernelStdSpace_neg_eq_one`, `‖n‖ = 1`, factor `(χ η ^ m)⁻¹`), the two absolute values
  attributed to `γ₁` (character `c υ^{m/2}`, point `m/2`) and `γ₂` (character `c⁻¹ υ^m`, point `m`),
  `γ = γ₂ · conj γ₁ · n / χ(η)^m`, `C = C₁ C₂`; `ThreeExchanges.lean:284-352`. Fixed.
- R1 ("(i)-(iv)", line 1184) and R2 (`L_inv_mul`, `TwistedRatio.lean:119`; `exists_ne_zero_algPart_eq_mul_L` at
  :173 has `(p.character * ϑ.toAutChar).L`): fixed.

Controls (all faithful): `Selmer.DenominatorLe`, `DescentPair.normSqAt_starProjection_le`,
`Data.heightLe_liftDeterminant_ratio`, `Data.IsIntegralAndSmall`, `Data.heckeValueProd` (with `exchangePair`,
`mainPairPoint`, `signPoint`), `Rows.exists_mul_stdClassSum_eq_carrierForm` (statement),
`Rows.descentsVanish_hyperbolicSum`, `Data.CriticalPair.ratio_eq_algPart_div` / `lValueProd_eq_mul_prod_ratio_sq`,
`Selmer.DenominatorLe.norm_inner_starProjection_le`, `Data.exists_isTestForm_le_norm_inner_trivialLift`,
`Data.heightLe_inv_ratio`, `Data.exists_heckeValueProd_eq_mul_prod_ratio` / `heightLe_inv_heckeValueProd_div`.

## p09

Corrections.

- I1, gloss of `IsFromU1` (lines 1090-1100): now the Lean condition for general `(Σ, I)`
  (`SelmerModules.lean:112-121`: trivial on principal ideles and on ideles in `idelesUnitOff (conjClosure S)` that
  are `≡ 1` at `I \ conjClosure S`), with its reading for `Σ = {v | ℓ}`. Fixed.
- I2, hypothesis (OL): "off the empty level", fourth clause for eigensystems of the empty level and their forms in
  `F_∅`, eigenvalues `x.heckeEigenvalues w_j` (`TaylorWiles.lean:180`). Fixed.
- I3, Lemma "Local defects" (2), and the same wording in (1): decomposition group of the chosen place of Ω over `v`
  (`TraceRelations.lean`, `decompGroup (AbsGal D) (placeOver v)` in both declarations). The whole of (1) and (2) was
  reread against the two signatures. Fixed.
- I4, `finrank_crysCocycles_eq_add_neg_jumps` (lines 2368-2370): sum over the distinct embeddings, each once;
  multiplicity is that of the multiset (`∑ σ with ∃ g, ..., (J σ).countP (· < 0)`). Fixed.
- G1, proof of `hasTriangleCost_tateTwist`, part (b): case `e = 0` separate (`relLength_bot`, monotonicity,
  `S ≤ shaOdd`), the even-part argument for `e > 0` only; `TateTwistCocycles.lean:232-300`. Fixed.
- R1 ("monoid homomorphism" for `IsLatticeIn`, `IsTwistedLattice`), P2 (`#s ≤ y²⁰` under `ℓ ≤ y²`,
  `OddSha.lean:264`), P3 ("diagonalisable" removed): fixed. Items 10 and 11 of the change log (two lemma names added
  to proof sketches) were not reopened.

Controls (all faithful): `exists_isRegularFamily`, `Selmer.DenominatorLe.clearsProjection`,
`Selmer.sum_clearingBound_add_padicValNat_le`, `Selmer.range_goodLift_le_span_hasLiftHeckePolynomial`,
`Selmer.exists_mFoldTwist_selmerLengthLe_inv_ratio_le`, `Selmer.exists_mFoldTwist_hasDenominatorsLe`,
`Selmer.HasDivisibleSelmerLengthLe` (with `IsTwistedLattice`, `crystallineSelmerLength`, `twistRep`),
`Selmer.exists_isCommonRibetElement_addVal_le`, `Selmer.hasTriangleCost_tateTwist` (statement, with
`HasTriangleCost`), `Selmer.exists_isPrimeTriangle`, `Selmer.exists_operator_det_clearingBound` /
`denominatorLe_clearingBound`, `Lift.KummerChart.dualDefect_eq_zero_and_dualDefect_le` with
`hasCupExponent_any_pattern` and `hasCupExponent_sparse_thick` (items (1), (2) of the theorem; item (3) not reopened).

## p10

The first check found no defect and `notes/p10.md` has no change log. Remarks R1, R2 of the report (two optional
lemma names in the proof of Laplace's method) are not in the tex; they do not change a class.

Controls (all faithful): `DiscreteSeries.IsSteep`, `HCParam.laplaceIntegrand` / `HCParam.phase`,
`DiscreteSeries.IsLaplaceDatum`, `norm_dsCoeff_pow_four_le`,
`IsLaplaceDatum.exists_laplaceIntegrand_eq_and_norm_subOnePair_le`, `exists_det_one_add_proj_mul_eq_exp` (with
`crossTraceSum`), `exists_norm_dsCoeff_div_cexp_sub_le` (Frobenius norm: `open Norms.Frobenius` at
`GaussianShape.lean:85` after the section that opens the operator norm closes at 83; `logOneAdd`),
`IsStationary.trace_eq_and_phase_eq`, `IsLaplaceDatum.laplace_method` (operator norm: `Periods.lean:351`, the
Frobenius `open` of line 262 ends with section `Cone` at 349), `positionGroup`,
`IsStationary.integrable_periodIntegrand_and_measure_le`, `IsSteep.exists_volume_le_mul_norm_integral_dsCoeff`.

## Limits of this recheck

- Controls were compared at the level of the statement (binders, instance arguments, constants, exponents, order of
  quantifiers, placement of factors). Proof bodies were opened only for the corrected proofs.
- Glosses of notation defined earlier in each part (for example `A_0`, `F_turn`, `y(g)`, `Z(x)` for the frame Gram
  matrix, `m_j`, `θ_j`) were taken from the part's own notation and checked against Lean only where listed above.
- Not reopened: p09 change-log items 10 and 11; item (3) of the cup-exponent theorem of p09; the proof remarks of
  p07 and p10 that the first report classed as optional.
