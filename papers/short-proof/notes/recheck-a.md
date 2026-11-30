# Recheck A: parts p01 to p05 against the Lean source (2026-11-26)

Scope. (i) Every defect and proof gap listed in `notes/pNN.verify.md` (NN = 01..05) was looked up in the
current `tex/pNN.tex`, together with the "Changes of 2026-11-26" section of `notes/pNN.md`, and the corrected
text was compared again with the Lean declaration and proof body it names. (ii) In each part a further set of
numbered statements that the first check classed as faithful was compared with Lean as a control.
Lean source: `grh-lean/grh/src` (read only; nothing was run from it). Statement numbers are those of
the verify notes (N-th numbered environment of the part).

## Result

| | count |
|---|---:|
| items checked | 101 (27 listed corrections, 74 control statements) |
| agree with Lean | 100 |
| imprecise | 1 (p01, Table 1.1, "used in" column; no mathematical content) |
| false | 0 |
| proof gaps remaining | 0 |

All 27 listed defects and gaps are fixed in the current text, and each fix agrees with Lean. None of the 74
control statements differs from Lean. Statement 5.38 is now correct.

## Items needing correction

1. **p01, Table 1.1 (`tab:p1-zeros`), row `analyticAt_logDerivMean_of_one_le_re`** (p01.tex:352-353). The
   "used in" column gives `isPolar_primeRemainder` only, and `notes/p01.md` (item 2 of the changes) says this is
   its only use. In Lean the lemma is used twice: in `ofReal_re_logDerivMean_one` (`PrimeError.lean:342`, inside
   the lemma starting at :335) and in `isPolar_primeRemainder` (:433). Correction: add
   `ofReal_re_logDerivMean_one` to the "used in" cell and correct the sentence in the notes. The statement in
   the row is right.

Optional precision (not counted): p03, proof of Theorem 3.52 (p03.tex:2096-2099). The sentence "an entry of
B joining the indices i and j vanishes at the conjugate place" cites `evalAt_neighbourLift_eq_zero`. That lemma
is about the matrix `D.neighbourLift` (rows `ι ⊕ ι''`, columns `PairIndex X X''`); the entry of
`B = D.latticeLift` vanishes because it has the entry of `neighbourLift` as a factor
(`mul_eq_zero_of_left` in `conjTranspose_latticeLift_mulVec_mem`, AdmissibleEvaluation.lean:437-438). The
sentence is true as written; "an entry of `neighbourLift`, a factor of the entry of B" would match the lemma.

## Corrections re-verified

### p01 (5 of 5 fixed)
- 1.32 file attribution: the closing sentence of the lemma gives `Magnitudes` for `r_add_one` (:440),
  `k_le_r` (:445), `hundred_mul_m_le_k` (:572), `M_mem_Icc` (:508); `LevelAndTwists` for `weight_mem_Icc` (:57),
  `log_N_mem_Icc` (:234); `Sizes` for the other seven (:46, :52, :58, :63, :103, :125, :219). Agrees.
- R1 Table 1.1: `analyticAt_logDerivMean` is in the second block with its two hypotheses
  (`PrimeNumberTheorem.lean:152`), used at :205 inside `eventually_norm_logDerivMean_div_le` ("last row").
  Agrees, apart from item 1 above.
- R2 Table 1.2: matrix types per lemma agree with `TwistedLattice.lean:375-376, :389, :414`.
- R3 proof of 1.35: the nine fields of `Parameters.IsLargeScale` (`Existence.lean:621-640`) are listed with
  the right constants; step 4 follows `exists_isSparse_of_ranks` (:488-506), `IsLargeScale.two_pow_le` (:699),
  `l₀_le_mul`, `mul_rank_lt_two_pow` (:405). Agrees.
- R4 Definition 1.13(1): `conj`, `integers` are at `TwistedLattice.lean:52, :58`. Agrees.

### p02 (4 of 4 fixed)
- I1 Proposition 2.28: the three fields `mem_finitePart`, `differentiable`, `entireTheta_translate` of
  `IsResolutionProduct` (`TightFrames.lean:697-706`) are stated.
- G1 proof of 2.26: general lemma `norm_gal_periodFactor_div_mul_areaScale_sq` (`IntegralVacuum.lean:472`),
  `galConjugate_a₁`, `CMLattice.area_eq_of_a₁_eq` (`Scale.lean:84`), `latticeModule_cmCurve`; as in
  `Scale.lean:140-151`. Choice 2.24 now says `galConjugate 1` is not `C_P` by definition
  (`ConjugateCurve.lean:398-403`). The proof of 2.33 cites the general lemma (`IntegralVacuum.lean:629`).
- G2 proof of 2.38: the induction carries "m prime to p with F in M_k for all nonzero multiples k of m";
  generator = product of the m_j, sum = product, scalar = same m, witness k = m, `resolutionVectors w (b m)`,
  multiplicities m·m. As in `StandardDataProducts.lean:485-546`.
- G3 proof of 2.47: case p ≤ k split into Φ₁ empty (includes p = d, `IsNearPair.ne_d`) and nonempty
  (`IsNearPair.inert`, second bound of 2.45); 13 ≤ p from `thirteen_le_of_chiK_ne_one`. As in
  `Cases.lean:594-611, :619-672`.

### p03 (6 of 6 fixed; unnumbered remarks applied)
- I1 Definition 3.20: "finite field" (`[Finite k]`, `LabelsAndIndexTypes.lean:49`).
- I2 Theorem 3.44: conclusion with `Y.ratBessel.quotMeasure`; (4) with `Y.besselMeasure`
  (`IntegralAsCosetSum.lean:367-376`).
- G4 proof of 3.5: `jet_jetSeries_mul`, Q' formed from Q(cX), z = c·σ⁻¹∘(t ȳ)∘e, use of hypotheses (2), (3)
  at R = |y|²/(2L+2); as in `JetConjugatesAndBounds.lean:615-660`.
- G2 proof of 3.19(2): `omega_fockDatum_star` (:996) with the character `levelChar`, Φ(x,g) = L_g(ρ(x)v⁺),
  `integral_mul_eq_classIntegral` (with `isHCParam_paramV`), invariance of g ↦ L_g(Ξ(g)),
  `classIntegral_eq_classSum`; as in `AuxiliaryPair.lean:1048-1084`.
- G1 proof of 3.37(3): `descentCentres`, `isParam_paramW`, `isParam_paramV` with l' − 2u,
  u = m − j + w_j(τ) − ⌊r/2⌋, weights −w_j + ⌊r/2⌋ and −w_j + ⌊(r+t)/2⌋, `IsBlockRule.shift u 0`; as in
  `Rows.lean:695-839` and `BlockRule.lean:351`. The same repair in the proof of 3.29 agrees with
  `Parameters.lean:835-938`.
- G3 proof of 3.52: four steps with ζ, x = ι*y', `conjTranspose_iFin_mulVec_mem` as the use of
  `MatchesDenominators`; as in `AdmissibleEvaluation.lean:596-636` (see the optional precision above).
- Counts 14 / 48 / 74 declarations, the gloss of `Kernel`, `lastGrading`, `normUnit_smul`: agree with the files.

### p04 (6 of 6 fixed)
- I1 gloss of `rootSL`: only the four entries with both indices in {a, a'} are free (`RootLemma.lean:203`).
- GAP 1 Theorem 4.3 step (2): instance of the P3 theorem (grading `gradingY (k+1)`, A = K₀, J = J_{k+1}),
  four hypotheses with `fixesLeft_ratBessel_unfoldStage`, `integrable_unfoldStage_mul`,
  `isStageCut_cutPoints`, fields `mem_iff_smul_mem`, `ne_zero_of_hasBoundedOrbit`, and the fibre identity from
  `unfoldStageOn_succ`, `unfoldStage_update`, `integral_unfoldStageOn_mul_transposedLiftY`; as in
  `SeesawIdentity.lean:413-485`.
- GAP 2 Lemma 4.17: δ from `exists_mem_inducedPlace_one_le_norm` (:100), standard data for δ, factor ≤ 1 from
  `mem_raises_of_standardData`, loss from `smul_mem_raises`; as in `ValuationAtLevel.lean:157-213`.
- GAP 3 Lemma 4.18: hypotheses of `gaugeLe_chain` listed, `omega_schrodingerOpAtN_directDatum` (:456).
- GAP 4 Lemma 4.19: `integralFormsAt_one_le`, `ColengthDvd.comap`, `ColengthDvd.trans`; as in
  `ColengthAtLevel.lean:240-262`.
- GAP 5 Theorem 4.51: Av = `partialAverage n r ℓ I univ`, independent of g; `letterRep_mul_frobContraction`,
  `contractOtherCopies`, `abs_weight_div_sub_defect_le`, induction over subsets with
  `pow_dvd_pairing_partialAverage_insert_sub`; as in `AveragingMap.lean:201-622`.
- Added citations in 4.21 (`le_loss`, factor (‖ι δ̄‖/‖ι(δ̄ d)‖)^boxes) agree with
  `LocalDivisibility.lean:150-260`.

### p05 (6 of 6 fixed)
- **5.38** (`Filling.mem_link_iff_linkIsometry`, `Link.lean:735`). Current text: p = (y₀ + λ'z, y₀' + λz),
  p^src = y₀ + λz, p^tgt = y₀' + λ'z, and p is in the link iff Υ_γ(p^src) = p^tgt. Lean:
  `linkSource = funLeft (Sum.elim (inl ∘ inl) (inr ∘ inr))` (κ-coordinates of the first component, z-coordinate
  of the second), `linkTarget = funLeft (Sum.elim (inr ∘ inl) (inl ∘ inr))` (κ-coordinates of the second,
  z-coordinate of the first); `linkIsometry : (MiddleIndex → E) ≃ₗ[E] (MiddleIndex → E)`; statement
  `p ∈ link γ ↔ linkIsometry γ (linkSource E 𝔰 p) = linkTarget E 𝔰 p`. The text agrees literally. The proof
  follows :646-741 (`linkSourceEquiv`, `linkTargetEquiv`, `linkIsometry_linkSource`,
  `exists_mem_link_linkSource_eq`, `eq_of_linkSource_eq_of_linkTarget_eq`); the invariance of diag(1,…,1,N) is
  `dotProduct_positiveGram_mulVec_linkIsometry` (:676) with `positiveGram = diagonal (1 ⊕ᵥ N)`.
- 5.30: 17 fields / 19 inequalities by the log-bound lemmas, the two bounds from `levelPrime_mem`, `card_X₀`
  in the six places named, p_i ≠ N; agrees with `FillingData.lean:461-518`.
- 5.69: subframe indices e₁, …, e_i, z (`subframeIndex`, `subframeBlock`, `OneRealPlace.lean:325, :357, :928`).
- 5.72: no root of unity; standing sentence of 5.8 changed accordingly.
- Gap 1 proof of 5.9(3): q = p_i, M = q₂, ε = (1 + q₂ + 2r)/p_i, L = 9·logB, four hypotheses, result
  f·ε + exp(−9·logB) ≤ (b⁸)⁻¹/2; as in `SpanningTheorem.lean:221-236` and `BadTypes.lean:228`.
- Gap 2 proof of 5.41: Γ the image of `S.classUnipotent c`; `tsum_classCutoff_eq_one`,
  `lintegral_classCutoff_eq_measure`, `measurePreserving_rowCoords`, `exists_box_existsUnique_rowCoords_mem`;
  as in `CutoffIntegral.lean:305-745`.

## Control statements (first check: faithful; this check: all agree)

- p01 (17): 1.1, 1.6, 1.8, 1.9, 1.10, 1.15, 1.23, 1.29, 1.33, 1.34, 1.46, 1.48, 1.49, 1.51, 1.54, 1.56, 1.57.
- p02 (14): 2.1, 2.2, 2.3, 2.4, 2.6, 2.7, 2.11, 2.13, 2.14, 2.20, 2.33, 2.37, 2.41, 2.51.
- p03 (15): 3.3, 3.4, 3.7, 3.8, 3.9, 3.12, 3.13, 3.18, 3.25, 3.26, 3.29, 3.40, 3.41, 3.43, 3.51.
- p04 (14): 4.1, 4.3, 4.5, 4.6, 4.17, 4.18, 4.19, 4.20, 4.21, 4.24, 4.25, 4.50, 4.51, 4.56.
- p05 (14): 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.9, 5.10, 5.12, 5.31, 5.37, 5.40, 5.41, 5.71.

For each, hypotheses, binder order, constants, exponents, types and the conclusion were compared with the
Lean signature and the `variable` lines in force (for example: 1.23 eleven hypotheses and
`0 ≤ c + 2δ + n'(b_short + b_denom) + b_volume`; 2.7 the exponent
`ch(i') − (γ_p B − ε_p D − |Φ| N³ (⌊log_p B⌋ + 1))` with D cut at e ≤ ⌊log_p B⌋; 3.13 the two weights
`centre + ⌊#n/2⌋` and `−centre + ⌊(#n+1)/2⌋`; 4.25 clauses (a)-(d) with
`S ≤ integralSourceForms ⊓ ramifiedSourceForms`; 5.1 the factor `q^|m| · √(q^|n|)`).

## Not covered

Statements of p01-p05 outside the two lists above were not reopened. Library declarations under `Lib/` were
opened only where a corrected sentence or a control statement names them.
