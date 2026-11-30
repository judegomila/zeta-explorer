# Recheck of `tex/front.tex` against the Lean source and the notes

Date: 26 November 2026. Scope: title, abstract, introduction, leitfaden, "What this document is and is not", licence notice
(`tex/front.tex`, 585 lines).

Compared with: `src/Statements.lean`, `src/Main.lean`, `src/New/Main.lean`, `New/Reduction/MainInequality.lean`,
`OneSidedBound.lean`, `ShortAndEnough.lean`, `PrimeSums.lean`, `IntegralTargetForms.lean`, `Zeros/{PrimeError,Criterion,PrimeNumberTheorem}.lean`,
`Data/{AdmissibleData,Existence,LevelAndTwists,Magnitudes}.lean`, `Lattices/{Heights,TwistedLattice}.lean`,
`New/Determinant/Twist/{LongForms,FitTwists}.lean`, `New/Determinant/Chain/NormOfChain.lean`, `New/OneLift/LiftVolumeHeight.lean`,
`New/UpperBound/Size/ArchimedeanSize.lean`, `New/UpperBound/Seesaw/SeesawIdentity.lean`, `New/UpperBound/Objects/{LabelsAndIndexTypes,Rows,RowChain,Columns}.lean`,
`New/Spanning/SecondMoment/FewTranslates.lean`, `New/Congruences/FitTwistsExist.lean`, `Lib/Analytic/{EntireLFunction,Landau,QuadraticTwist,ZeroSymmetry}.lean`,
`Lib/Analytic/PrimeNumberTheorem/ZeroFreeRegion.lean`; the repository files `README.md` (top level and `grh/`), `grh/NOTICE`, `grh/LICENSE`,
`grh/ATTRIBUTION.md`, `grh/GUIDE.md`; `notes/pNN.verify.md`, `notes/pNN.md`, the folder's `README.md` and `OUTLINE.md`.

Nothing was run from the Lean directory. Counts were made with `wc`, `grep` and two Python scripts kept in a temporary directory
(run with `python3 -I` from outside the Lean tree). No file other than this one was changed.

## Result

| | count |
|---|---:|
| items checked | 73 |
| faithful | 63 |
| imprecise | 9 |
| false | 1 |
| unclear or missing points (number theorist's reading; not errors) | 8 |

All 96 distinct forward references of the file (`\leanref`, `\ref`) resolve to a label, and each label sits in the statement or
subsection that the text describes (list at the end).

## Items needing correction

### False (1)

F1. `front.tex` 288–293, third cancellation: "and, inside Theorem C, the sizes of the m single lifts against the level N".
The cancellation named in the head note of `MainInequality.lean` ("The excesses a log(κ̄ M rd_E/2π) of the m lifts, against a log N")
is `mul_jetSize_sub_mainPrimeSum_sub_le`, in `New/UpperBound/Size/ArchimedeanSize.lean:105`. Its only use is
`card_aPlaces_mul_excess_le` (:130) → `chainSize_sub_le` (:338) → the size bound of the restricted chain and of the composite lift
(`weylNormSq_compositeLift_le`). It belongs to the archimedean size of the composite lift, hence to Theorem A(a), not to Theorem C.
No file of `New/Determinant`, `New/OneLift` or `New/Congruences` uses it. The head note does not attribute it to Theorem C.
The same attribution is in the caption of Table `tab:p1-cancel` (`p01.tex` 1930–1931: "they concern the proof of Theorem C").
Correction: "inside the size bound of Theorem A(a), the excesses of the m lifts against a log N".

### Imprecise (9)

I1. Title (`front.tex` 6–8; `main.tex` title and `pdftitle`): "The short Lean proof of the Riemann Hypothesis for Dirichlet
L-functions". This names the object as a proof of the hypothesis in the document's own voice, against line 478 ("this document does not
assert in its own voice that the Riemann Hypothesis ... has been proved"). No other sentence of the file makes the assertion: the
abstract says "have the types of", the introduction is framed at 59–63 as a description of how the file arrives at `grh`, and the
status section reports the authors' statement (top-level `README.md` 33–34: "The proof has passed machine checks only ... No
mathematician has read it through"). Suggested title: "The Lean development grh-lean (readable edition): a reader's edition of the
argument".

I2. Abstract, 24: "the folder `src/New` at commit 72fead10 (308 files, 192,036 lines)". `src/New` has 306 files and 191,998 lines
(README of `grh`: "`src/New` (306 files)"). The figures 308 and 192,036 include `src/Statements.lean` (16 lines) and `src/Main.lean`
(22 lines), which are not in `src/New`. The status section (456–459) and the first row of the leitfaden table say this correctly; the
abstract and the table header "folder of `src/New`" with total 308 do not.

I3. 53–57: the passage to the strip and to ζ "uses the reflection s ↦ 1−s of zeros (Input
`gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero`)". Only `zeros_on_line` uses that input. `zeta_zeros_on_line` uses Mathlib's
`completedRiemannZeta_one_sub` and `Gammaℝ_eq_zero_iff`, and applies the hypothesis with N = 1, χ = 1.

I4. 70–72: `c_q` is described as "the real part at s=1 of a mean over the characters ψ modulo q of differences of logarithmic
derivatives of L(s,ψχ_K) and L(s,ψ)". Lean (`logDerivMean`, `PrimeError.lean:59`):
`(∑_ψ (logDeriv (entireL (ψχ_K)) − logDeriv (entireL ψ)) − 1) / φ(q)`. The term −1/φ(q) is omitted, and the functions are the
entire ones (L times s−1 for a principal character); with L itself the value at s = 1 is not defined for principal ψ. The words "with
the L-functions made entire" come only later (78–79) and refer to the orders.

I5. 72–73: "The sum counts prime powers in the class of 1 modulo q that are not split in K". The weight is Λ(n)(1 − χ_K(n)): it is
2Λ(n) for χ_K(n) = −1, Λ(n) for d | n, and 0 for χ_K(n) = 1. A power p^k of an inert prime with k even has weight 0. Correct wording:
"prime powers n ≡ 1 modulo q with χ_K(n) ≠ 1, with weights 1 − χ_K(n)".

I6. 73–74: "The Laplace transform of v ↦ R_q(e^v)". The transform of `IsPolar` is ∫₀^∞ E(v) e^{(1−s)v} dv = ∫₁^∞ R_q(y) y^{−s} dy,
the Laplace transform at s − 1. With the Laplace transform in the variable s the poles would be at ρ − 1 and the residue formula of 76–77
would not hold as written. Also Lean gives a meromorphic function on ℂ; the statement on poles is for re s > 0.

I7. 257–259: "Theorem A is an upper bound: the image of a source form under the normalised Poincaré map followed by the chain of lifts
is small at every archimedean conjugate". Theorem A(a) states that the ramified source forms are spanned by integral forms with this
property, not that every (integral) source form has it.

I8. 302–303: "so that the two terms at x₁ are at most x^{−2}". Lean (`eventually_primeRemainder_natCast_le`): |R_{q₀}(x₁)| ≤ x^{−2} and
|R₁(x₁)| ≤ x^{−2}; the second term of the bound is log b · |R₁(x₁)| ≤ 2 x^{ε−2}. The constant 64φ(q₀)+3 uses this (1 + 2).

I9. 342–346: "form a spread family (Definition `IsSpread`, ...): a second moment over γ ∈ Ḡ of the Petersson products of Poincaré series is
close to that of an isometry". The text after the colon is the hypothesis of `isSpread_of_second_moment`, not the definition. `IsSpread B η`
(`FewTranslates.lean:41`): for every subspace F of the target, of share α of the dimension, some B_s has preimage of F of dimension at most
((1+α)/2 + η) dim V.

## Unclear or missing points (not errors)

G1. 66, 73: "Let d be a prime ... K = Q(√−d)" with χ_K "the quadratic character modulo d". The Legendre symbol modulo d is the character
of Q(√−d) only for d ≡ 3 mod 4; the condition d mod 8 = 7 appears at 78. Say so at 66 or define K after the condition.

G2. 150–153: the prime sum. Lean: `placeOfInt (−ν)` is the identity place when ν is not prime to q₁. The convention matters for the powers
of primes dividing q₁ and is not mentioned; lines 62–63 promise that suppressed hypotheses are announced.

G3. 154–155: "a period Ω of Chowla–Selberg type" is not defined in the introduction (Lean: Ω = exp(γ − re L'/L(1,χ_K)) · 2π / rd_E); the
cancellation of c₁ against it is the fourth row of the head note and is not mentioned at 288–293.

G4. 56–57: "There is no separate argument for ζ" should say that ζ is the case N = 1, χ = 1 of `grh`.

G5. 371–374: the height bound quoted for `Data.heightLe_liftDeterminant_ratio` is d_T·(f a log⁴b/m − k·h_dir). The Lean statement has
d_T·k·(log b · `denominatorBudget` − h_dir); the quoted form is that of `Data.exists_hasSmallRatios_heightLe_liftDeterminant_div`
(`LongForms.lean:139`), equal by the definition of `denominatorBudget`.

G6. 508: the library is given in "lines of code" (177,492; confirmed as non-blank, non-comment lines), `src/New` in all lines (192,036;
122,391 lines of code by the same count). `src/Lib` has 285,088 lines in all. Give both figures in one measure.

G7. 499–500: "541 numbered statements". Sections 1–10 contain 551 numbered environments; the 10 not examined are 9 remarks and one
notation (parts 1, 3, 4, 7). The two imprecisions in unnumbered text of part 7 are outside the 36 defects (the folder's README says so; the
document does not).

G8. Licence notice, 574–584: the Apache boilerplate ("you may not use this file ...") follows the statement of changes without saying
whether "this file" is the original work or the present document, and the licence of the document's own new text is not stated.

## Items found faithful

Final statements: four propositions of `Statements.lean`; five declarations of `Main.lean` (one of type `RiemannHypothesis`, four of the
types of the propositions); all from `New.grh`; the type of `grh` (N ≠ 0, χ mod N, re s > 1/2, χ ≠ 1 ∨ s ≠ 1, L(s,χ) ≠ 0).

Remainder and criterion: λ_q, R_q(x) for x > 0; residue (1/(φ(q) ρ (1−ρ))) ∑_ψ (ord_ρ L(ψ) − ord_ρ L(ψχ_K)) for d mod 8 = 7, q coprime
to d; criterion (q₀ ≠ 0, 8 | q₀, d₀ coprime to q₀, d₀ mod 8 = 7, β > 1/2, hypothesis for every prime d ≡ d₀ mod q₀, eventual in real x,
bound x^{β−1}; conclusion for every ψ mod q₀ and ρ ≠ 1 with re ρ > β); the proof sketch (box re s ≥ β, |im s| ≤ |im ρ|; residues ≥ 0 at
real points right of β; Landau); |R_q(y)| ≤ (log y)^{−B} for d ≠ 2, q coprime to d, every natural B; the one-sided bound
R_{q₀}(y) ≤ y^{−1/2+ε} (18480 | q₀, d ≡ q₀/2 − 1 mod q₀, every ε > 0, large real y).

Data: `Parameters` (18480 | q₀, d prime, q₀ | 2(d+1), q₀ ∤ d+1; d mod 8 = 7 follows); 42 fields of `Data` (counted); the five
inequalities of `scale_inequalities` with constants 100, 10⁶, 10⁶, 6, 10¹²; existence: x₁ = ⌊exp(x^{ε/6})⌋, x^ε ≤ log b ≤ x^ε + 1 for
0 < ε < 1/100; q₁ = q₀·T, T = 3 l₀ 2^s; f = T·φ(q₀); a-places of class 1, b-places of class −1, sparse, #Φ_a ≤ #Φ_b log b;
√x ≤ m ≤ 2√x (power of 2), x⁵ ≤ r ≤ 3x⁵ (power of 3), k = r+1−m, t = 5r, n_j = k + j(t+1); a = x b; weight b on Φ_b and a/x₁ elsewhere;
κ_j = κ + (2j+1) r⁸; levels p₀, p₁, M, π_M, chosen places, N, π_N.

Quantities: s_fin(y,τ) (sum over 1 ≤ ν ≤ a of Λ_K(ν)·(y/ν − κ((−ν)·τ))₊); s_∞(j) = log j! + j log(M/Ω); h_dir; h_main = m·k·h_dir;
x⁴ f a ≤ h_main; rem = a(#Φ_b(R_{q₀}(x) − R_{q₀}(x₁)) + #Φ_a R₁(x₁)); error unit f a log³ b.

Forms and lattices: ranks of X_j and Y_j (Y_m of rank n_m − 1); source, ramified source and target forms; twists (weight 0, tame part
non-trivial exactly on Q, Q disjoint from its conjugate, norms prime to M N), m-fold twists; Θ_ϑ; Z(ϑ) = (normDet Θ_ϑ)²; `HeightLe`
(H ≠ 0, α, h(ℓ) ≥ 0, three conditions, finite sets of primes); `nonneg_of_one`; `TwistedLattice`, integral vectors, `IndexLe`,
`CovolumeLe`; target lattice (allowed at ℓ iff ℓ coprime to the norm of Q); normalised Poincaré map c_B · #Ḡ · e₀ γ 𝒫(c_ss⁻¹ φ);
c_B = ∏ ℓ^{−g_ℓ} over primes ℓ < ⌈x₁⌉ with χ_K(ℓ) ≠ 1 and ℓ = N; g_ℓ = ⌊gain_ℓ − err_ℓ⌋.

Theorems A(a), A(b), B, C: hypotheses, quantifiers, constants and exponents agree with `span_short_integralRamified_eq_top`,
`indexLe_normalizedPoincare`, `enough_forms`, `integral_forms_long` (exponent h_main − m·rem + f a log⁴b; index #𝒢·d_ram·2 f a log³b;
5 d_T log(1+2b²); (1 − 4/b²) d_T; d_T(h_main − 3 f a log⁴b) ≤ c + 2δ). "rem occurs in Theorem A(a) only": yes.

Main inequality and its derivation: m·rem ≤ f a log⁵b for all parameters and data; loss = f a log⁴b; covolume n(h_main − m rem + loss);
index d_T·10 log(1+2b²)·f a log³b; the inequality from Theorem C; n ≤ d_T and h_main + loss ≥ 0; the terms d_T·h_main cancel;
n·m·rem ≤ d_T(4 loss + 20 log(1+2b²)·f a log³b); d_T ≤ 2n; final comparison by the size mechanism. Directions of all inequalities agree.

One-sided bound: division by m a #Φ_b, f = #Φ_a φ(q₀), #Φ_a ≤ #Φ_b log b;
R_{q₀}(x) ≤ φ(q₀) log⁶b/m + |R_{q₀}(x₁)| + log b·|R₁(x₁)|; log b ≤ 2x^ε, m ≥ √x, log x₁ ≥ x^{ε/12}; (64φ(q₀)+3) x^{−1/2+6ε} at large
integers; 26/y for real arguments; passage to `grh` (ρ = 1 from Mathlib; 1/2 < β < re ρ; q₀ = 18480 q, d₀ = 9240 q − 1; ε = β − 1/2;
induced character; Euler factors).

"How the three theorems are obtained": seesaw identity (constant c ≠ 0, chain datum for every twist, ramified source forms); size of the
composite lift with exponent h_main − m rem + 2∑ gain_ℓ log ℓ + f a log³b; divisibility on a submodule of bounded colength; product
formula `covolume_add_index_nonneg`; regular families (small ratios and denominator bounds; modulus prime to ℓ); sum over the m lifts
d_T(f a log⁴b − h_main) (`LongForms.lean:196`). The descriptions of the content of Sections 2, 5, 6, 9, 10 beyond these statements were not
compared line by line with Lean.

Status section: commit hash and date; quotations of the README; axioms and checkers as reported by the README; 308 files, 57 units
(G001–G057), 192,036 lines, 9,190 declarations (9,181 in `src/New` + 4 + 5 by a text count); per part
55/51/54/55/73/58/69/42/65/19 = 541 examined, 54/50/52/54/69/57/69/40/61/19 = 525 faithful, 1/1/2/1/3/0/0/2/4/0 = 14 imprecise,
0/0/0/0/1/1/0/0/0/0 = 2 false, 0/3/4/5/2/3/0/2/1/0 = 20 proof steps, 36 defects (all from `notes/pNN.verify.md`); 759 tags `\lean` and
`\leanalso` in `p01.tex`–`p10.tex` (121/70/66/68/88/62/94/65/101/24); 29 numbered statements (21 inputs, 8 definitions) and 39 tags in
`inputs.tex`; library 495 files; "about nine tenths not stated" (759 of 9,190 stated).

Leitfaden: table rows 20/23/55/91/33/24/53/9 files and 6,256/12,391/35,318/59,251/21,707/17,323/34,811/4,979 lines agree with the tree;
sums 308 and 192,036.

Licence notice: the quoted NOTICE agrees word for word with `grh/NOTICE`; Apache License 2.0 (`grh/LICENSE`, 201 lines, standard text);
the description of `ATTRIBUTION.md` (table by declaration, table of copyright lines of the Mathlib files) is accurate; the three files in
`third-party/grh-lean/` are byte-identical with the originals; the boilerplate at 574–584 is the standard appendix text.

## Forward references

96 distinct keys (68 `\leanref`, 28 `\ref`), none undefined. Labels set inside a statement that carries several declarations:
`Data.scale_inequalities` (lemma headed `Data.le_of_hasLogBound`, p01), `Parameters.IsSparse` (definition headed
`Parameters.constantBound`), `Data.le_mainAmount` (lemma headed `Data.jetSize_sub_primeSum_mem_Icc`), `Data.MFoldTwist` (definition headed
`Data.TameChar`), `HeightLe` (definition headed `PrimePadicIso`), `TwistedLattice.IndexLe` (definition headed
`TwistedLattice.integralVectors`), `Data.normalizedPoincare` (definition headed `Data.gainExponent`), `Data.gain` (definition headed
`Data.localPrimeSum`, p04), `Data.Θ` and `Data.chainDeterminant` (definition headed `Data.liftDeterminant`, p07),
`Data.weylNormSq_compositeLift_le` (theorem headed `Data.weylNormSq_restrictedChain_le`, p04), `Data.lowerChainAtLevel_injective` (theorem
headed `Data.inner_lowerChainAtLevel`, p07), `Data.IsRegularFamily` (definition headed `Data.HasSmallRatios`, p07), `IsSpread` (definition
headed `hilbertSchmidtNorm`, p05). In each case the kind named in the text (Definition, Lemma, Theorem, Proposition, Input) is the kind of
the environment. Subsections: `ssec:p1-zeros` (criterion), `ssec:p1-lattices` (product formula at p01 757), `ssec:p1-data` (existence at
p01 1338), `ssec:p1-twists` (identity for rem at p01 1474), `ssec:p1-ABC`, `ssec:p1-main`, `ssec:p1-onesided` (bound and `grh`),
`ssec:p7-twist` (Theorem C at p07 259), `ssec:p2-sharp`, `ssec:p4-eldiv`, `ssec:p0-analytic`, `ssec:p0-cft`–`ssec:p0-hodge` (contain
`exists_length_shaOdd_le` and `GaloisRep.sphericalCompat_std`).
