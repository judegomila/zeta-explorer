# Recheck of tex/inputs.tex against src/Lib

Scope: the 29 numbered statements of `tex/inputs.tex` (8 definitions, 21 inputs) and the 39
declarations they cover, each read in the Lean file named with it; the cited sources; the
"weaker form" remarks against `GUIDE.md` / `INDEX.md`; the table of folders. Lean source read
only; nothing in it was run. Line counts were made with a Python script kept outside the
repository (`python3 -I`).

Result: 29 statements checked; 22 agree literally; 6 are imprecise; 1 omits a hypothesis.
Outside the statements: 7 names in the table stand under the wrong folder, 2 table entries
misquote their source.

## 1. Statement that needs correction (hypothesis missing)

**Input `CMLattice.chowla_selberg`** (inputs.tex, subsection "Elliptic curves with complex
multiplication", "Let $C$ be a CM lattice for $d$").
`Lib/CM/ChowlaSelberg.lean:253` declares `variable {d : ℕ} [PrimeSevenModEight d]`, in force at
the lemma (line 696; the only `omit` is at line 475, for another lemma). The class
(`Lib/General/NumberTheory/ImaginaryQuadraticField.lean`) says `d` is prime and `d % 8 = 7`.
`chowlaSelbergConst d` and `C.galConjugate σ` also need it. The paper states the input for
every natural number `d`. Add: "Let $d$ be a prime with $d\equiv7\pmod 8$ (class
`PrimeSevenModEight d`)". Everything else in the statement agrees (unit at every `PadicPlace p`,
`area * ‖σ u‖^2 = π * exp(chowlaSelbergConst d) * (2π/√d)`, σ over `Gal(ℂ/QuadField d)`).

## 2. Imprecise statements

1. **Input `vacuumSum_eq_L_div_eulerProd`** (subsection Siegel--Weil). Lean:
   `vacuumSum Unit (card m) (ν * upsilonU1 ^ k) S.conjClosureᶜ`. The first argument `Unit`
   (source index type, rank one) is absent from the displayed formula; "rank one" is only in
   the title. Write `vacuumSum Unit (#m) ...` or say that the index type of the source is
   `Unit`. Right side, hypotheses `ν.HasWeight l ψ`, `ψ w = 1` off `A`, `card m = 2k`, `1 < k`
   agree.
2. **Input `IsPotentiallyCrystalline.exists_hasJumps` / `crysCocycles.finrank_eq`**, preamble
   of the subsection on p-adic Hodge theory, and the remark "The docstring of (1) adds that
   `toGp` has open image". Open image is a field of the class
   (`OverGp.isOpen_range : Fact (IsOpen (toGp.range))`, `Lib/PadicHodge/Crystalline/Basic.lean:56`),
   so it is a hypothesis of both parts, not a docstring remark. State it in the preamble and
   remove the remark from `\notread`. The two statements otherwise agree
   (`J.card = finrank R T`; `finrank = finrank T + toGp.range.index * J.countP (· < 0)`).
3. **Definition `GaloisRep.Attached`**, item (1): "Let $H$ be a topological group". Lean:
   `{H : Type} [Group H] [TopologicalSpace H]`, with no compatibility class. Write "a group
   with a topology".
4. **Remark after Input `GaloisRep.sphericalCompat_std`**: "`IsGoodAt` means trivial on inertia
   if ℓ is a unit at 𝔄 and crystalline on the decomposition group otherwise". Lean
   (`Lib/GaloisRep/Main/LocalConditions.lean:85`) is a conjunction: trivial on inertia if
   `A.valuation ℓ = 1`, **and** crystalline along every `PadicPlaceEmbedding E A ℓ`, with no
   "otherwise". Same remark: "a property that holds for most Frobenius data holds on a dense
   set" is the glossary of `GUIDE.md`, not a docstring.
5. **Remark after Input `exists_length_shaOdd_le`**: 'The guide: "a model of the odd part of
   Sha; no comparison with Sha is proved"'. `GUIDE.md` has no such sentence. The words are in
   the head note of `Lib/Cyclotomic/OddSha.lean` (lines 5, 16) and the title in `CONTENTS.md`.
   Change "The guide" to "The head note of the file". The statement itself agrees
   (`X ≠ 0`, `X ≤ 2 ^ (4 * (N + t + 3) ^ 27) * classNumber E`, quantifier order
   `l, O, roots, e < t, n`).
6. **Input `artinMap_surjective`**: Lean has `Γ` an arbitrary group with a topology,
   `MulSemiringAction Γ Ω` and `IsProGalois Γ K Ω`; the paper sets `Γ = Gal(Ω/K)`. The paper's
   form is a special case. Either keep and say so, or state the class.

## 3. Statements that agree (22)

`IsPolar`; `IsPolar.landau`; `exists_entireL_quadTwist_ne_zero`;
`eventually_abs_le_inv_pow_of_transform`; `eventually_norm_logDeriv_entireL_le`;
`exists_prime_modEq_one_log_mem`; `gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero`;
`det_gram_comp` / `norm_det_formGram_le` / `fischer_det_inequality`;
`isAlgebraic_of_norm_complexToCp_le`; `CMLattice` / `CMLattice.θ`; `jet` / `schurJet`;
`WeilData`; `Space.vacElem` / `finHeisenbergOp` / `IsThetaFunction`; `DescentsVanish`;
`lValueProd`; `rallis_inner_product_cosetTerm`; `IsSharp.petersson_lift_eq_integral`;
`reproducing_formula_modKernel`; `trace_eq_of_isCuspidalAt`; `Rows.IsPeak.le_firstMinimum`;
`chebotarev`; `IsCompatibleAt` / `SphericalCompat` (items 2, 3 of the definition);
`sphericalCompat_std` / `Isotypic.attached_galRep`; `frame_theorem` (all nine fields).

The three statements earlier read in part were read in full:

- `chebotarev` (`Lib/ClassField/Global/Chebotarev.lean:30`, whole file 109 lines): hypotheses
  `IsOpen W`, `W.Nonempty`, `S.Finite`; conclusion
  `∃ v ∉ S, v.q.Prime ∧ ∃ A, IsPlaceOver A v ∧ ∃ σ ∈ W, IsFrob A v.q σ ∧ ∀ τ, IsFrob A v.q τ → τ ∈ W`.
  Agrees, including the nesting of the quantifiers.
- `rallis_inner_product_cosetTerm` (`SharpData.lean:431`): `∃ A ≠ 0` stands before
  `∀ a b ψ ψ' S₀ J F c`, with `[a.HasWeight γ ψ] [b.HasWeight γ' ψ']`, `IsSharp b S₀ F J c`,
  `y : S.Form e` with `HasLevel y J`; injectivity clause `L y = 0 → y = 0`; `HasSum` over
  `Gf E n ⧸ localLevel n S₀ᶜ` of `A * c * cosetTerm (card m) b S₀ᶜ y' y q` with sum
  `T.petersson (L y') (L y)`. `cosetTerm` (`Doubling.lean:106`) is
  `vacuumCoeff M b (cosetRep γ) * inner y' (S.formRep e (cosetRep γ) y)`. Agrees.
- `reproducing_formula_modKernel` (`Reproduction.lean:401`): all hypotheses agree
  (`𝔪.ideal = span {N}`, `Nonempty 𝔪.places`, weights `γ'`, `γ` with tame part `1`,
  `IsKDominant s O (u w)`, `Integrable (holMinorsPi s u)`, `2 * card n < card n'`, `Q₀ ≠ 0`,
  `holomorphicData s 1 O u γ' γ`, span hypothesis with `realPairWeil γ' 0 (1, y)`); the
  coefficients `a` are chosen after `x` and before `ψ`; the right side is
  `∑ i, a i * ∫ g, ψ g * modKernelStdSpace S c b 𝔪 (Pi.single (inclMatrix _ e) 1) (Q i.1 i.2) g i.1.out ∂S.quotMeasure`.
  Agrees.

## 4. Sources

Every source named in the paper is the one in the head note of the Lean file or in `INDEX.md`
(checked entry by entry), and each is the right kind of theorem for its statement: Landau's
theorem (Montgomery--Vaughan Lemma 15.1, Widder); mean values over real characters (Jutila,
Heath-Brown); prime number theorem and zero-free region (MV 6.2, ch. 11); functional equation
(MV Cor. 10.3, 10.8); Chowla--Selberg; Rallis, Li, Shimura, Yang, Harris--Li--Skinner,
Böcherer; Labesse, Arthur--Clozel; Poor--Yuen; Milne, Tate; Mazur--Wiles, Greither; Shin,
Chenevier--Harris, BLGGT; Bloch--Kato Prop. 3.8, Brinon--Conrad; Kisin, Berger, Wach.
Uncertain from memory (numbering only, not the kind of theorem): MV Cor. 11.19 as
Siegel--Walfisz; Widder II Thm 5b; Greither Thm 3.2; Milne VIII 7.4; Poor--Yuen Thm 1.3.
The paper says "Cited by the repository" for the pair of inputs Tauberian / zero-free region
jointly as "Section 6.2 and Chapter 11"; the repository gives 6.2 for the first and ch. 11 for
the second.

## 5. "Weaker form" remarks against GUIDE.md / INDEX.md

Agree with the source: choice of d (guide, index, docstring); zero-free region (index);
primes in a window (docstring); zero symmetry (docstring); trace comparison (docstring,
guide); peaks (docstring); Galois representations (guide sentence; the quotation drops the
parenthesis "(`GaloisRep.Attached`)" without mark); frame theorem (docstring); overview
theorems named by the guide (`artin_reciprocity`, `exists_length_shaOdd_le`,
`GaloisRep.sphericalCompat_std`, `GaloisRep.local_clauses_of_trace_limit`,
`Lift.KummerChart.JumpLattice.frame_theorem`, `Variety.ellAdicCohom.woods_hole`,
`Variety.ellAdicCohom.isCrystalline_and_linearFrob_rel`, `Variety.Model.exists_galois_rep`);
`Lib/Speed` paragraph.

Need correction:

- Table, row `Lib/Cyclotomic`: '"a model of the odd part of Sha; no main conjecture"' is in
  quotation marks but is in neither `GUIDE.md` nor `INDEX.md`. The head note of
  `Lib/Cyclotomic/OddSha.lean` has "a model of the odd part of Ш" and "No equality of
  characteristic ideals (the main conjecture of Mazur and Wiles) is proved". Remove the
  quotation marks or cite the head note.
- Table, row Cohomology/PadicComparison/Shimura: "a holomorphic Lefschetz formula". `INDEX.md`
  line 200 says "Half of the holomorphic Lefschetz (Woods Hole) formula for h-forms and
  correspondences". The word "Half" is the weakening and is dropped.
- Table, row `Lib/CM`: "overview: `CMLattice.chowla_selberg`". The guide names no overview
  theorem for CM; it says "a Chowla–Selberg formula in `Lib/CM/ChowlaSelberg`".
- Rows `Lib/General` ("own definitions of characters and lengths") and `Lib/Weil` ("own
  definitions") are not inside `\notread` and are not sentences of the guide or the index.

## 6. Table of folders

Counts by script (all lines, `.lean` files only):

| folder | files | lines | paper |
|---|---|---|---|
| Adelic | 54 | 27,345 | agrees |
| Analytic | 10 | 3,545 | agrees |
| CM | 16 | 8,818 | agrees |
| ClassField | 42 | 23,657 | agrees |
| Cohomology | 30 | 20,590 | agrees |
| Cyclotomic | 5 | 3,760 | agrees |
| DiscreteSeries | 40 | 24,620 | agrees |
| GLn | 13 | 8,353 | agrees |
| GaloisRep | 31 | 19,133 | agrees |
| General | 68 | 28,299 | agrees |
| LocalGL | 13 | 9,565 | agrees |
| PadicComparison | 18 | 11,766 | agrees |
| PadicHodge | 24 | 17,003 | agrees |
| Shimura | 43 | 29,422 | agrees |
| SiegelWeil | 27 | 14,943 | agrees |
| Weil | 59 | 34,175 | agrees |
| Base.lean, Speed.lean | 2 | 17 + 77 | not in table (mentioned in text) |

Total: 495 files, 285,088 lines. The figure "177,492 lines of code" in the first paragraph is
the count of lines that are neither blank nor comment (reproduced exactly by script; it is the
figure of `INDEX.md`). The folder figures are all lines. Both are stated correctly, but the
two measures differ and the sixteen folder figures sum to 284,994, not 177,492; a clause
saying so would prevent a misreading.

All sixteen folder names are correct and none is missing.

Names listed under a folder that does not define them (column "declarations cited by name"):

| name | row in the table | defined in |
|---|---|---|
| `AreMatched` | Lib/Weil | `Lib/General/LinearAlgebra/PartnerAlgebra` |
| `DescentPair` | Lib/Weil | `New/UpperBound/Objects/AuxiliaryPair` (not in Lib) |
| `Exchange.IsTameFor` | Lib/SiegelWeil | `Lib/ClassField/HeckeCharacter/TameModulus` |
| `selmerModule` | Lib/ClassField | `Lib/GaloisRep/Main/SelmerModules` |
| `KummerChart` | Lib/ClassField (also, correctly, Lib/PadicHodge) | `Lib/PadicHodge/Kisin/KummerChartExistence` |
| `shaOdd` | Lib/Cyclotomic | `Lib/GaloisRep/Main/SelmerModules` |
| `IsTraceNondeg` | Lib/GaloisRep | `Lib/General/LinearAlgebra/MatrixPolynomials` |

The other names of the column are defined in the folder of their row (checked by script on the last component of each name).

## 7. Not verified

- The descriptions of the Mathlib declarations listed after the conventions (Mathlib source
  is not in the repository).
- Theorem numbers in the printed sources (section 4), from memory only.
- "which the folder `New` does not cite directly except for a few auxiliary declarations":
  only imports were counted (`New` imports `Lib.Cohomology` in 2 files, `Lib.Shimura` in 5,
  `Lib.PadicComparison` in none); uses of names were not traced.
