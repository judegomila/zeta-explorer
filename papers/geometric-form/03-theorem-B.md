# Crux, line 3: Theorem B (enough forms) in geometric form

> **Correction (3 December 2026).** This is a working note that precedes the refereed manuscript. It still carries
> two claims that the internal check withdrew: (1) row (a) of the table of verdicts ("frame form of `enough_forms`
> ... Exact") and Section 8 read the frame form as equivalent to the Lean statement: the near-tight-frame statement
> is a consequence of the inputs and does not imply Theorem B (a rank-one map can have an exactly tight orbit and
> need as many translates as the dimension of the target; S3); (2) "A method that loses a constant factor `C` ...
> gives only the share `1/C`" and "any proof of (H2) must establish the upper bound of 2.6" (Section 5): shown only
> for arguments that use the near-isometry and a bound for the frame operator with constant `C > 1`; other methods
> are not excluded (S4).
> The internal check (`REFEREE.md`) did not read or correct this note; where it differs from the manuscript
> (`tex/main.tex`, `Geometric_Form_Of_The_Argument.pdf`), the manuscript holds. `short-proof/tex/...` is the folder
> `papers/short-proof/tex/` of this repository; `memcap.sh` is a memory-cap wrapper that is not part of this folder.
> The text below the line is as written on 2 December 2026, apart from the path and reference edits recorded in
> `papers/RELEASE_NOTES_V3.md`.

---

Source: grh-lean, commit 72fead10, read-only. Files: `New/Spanning/**` (91 files, 59,251 lines,
2,800 declarations; reading units G019-G034), `New/Reduction/ShortAndEnough.lean` (Theorem B
itself), `New/Appendix/DiscreteSeries/*` (4,979 lines, used at the real place). Reader's edition:
`short-proof/tex/p05.tex`, `p06.tex`, `p10.tex`, `p01.tex`.

Labels. THEOREM: proved here (the proof is on the page) or exact reference. IDENTITY: checked
with digits or by exact arithmetic. IMPORT: a Lean declaration; "checked" means the Lean statement
was opened and compared in this pass, "reader's edition" means the statement is quoted from
`short-proof/tex` (which was itself compared with Lean earlier) and the Lean text was not reopened.
ANALOGY: with the place where it breaks. OPEN: not decided.

Nothing below asserts the Riemann Hypothesis. grh-lean passed machine checks; no human referee
report has been published.

## 0. Verdicts

| objective | label | verdict |
|---|---|---|
| (a) frame form of `enough_forms` / `isSpread_of_second_moment` | THEOREM (2.2-2.6) + IMPORT (checked) | Exact. The two hypotheses of the Lean theorem say that the frame operator of the orbit of the Poincare map is `(dim S/dim T0)·pr0` up to Hilbert-Schmidt error `sqrt(3 eps)`. The inequality used in Lean is Cauchy-Schwarz of `pr_W` against the frame operator, not the rank inequality `rank >= (tr F)^2/tr F^2`; the rank inequality is a corollary but does not give the count of translates that the main inequality needs. |
| (b) the second moment as a known trace formula / large sieve | THEOREM (dictionary) + ANALOGY + precise obstruction | It is the Hilbert-Schmidt form of a Petersson/Kuznetsov formula for Bessel periods of the Gan-Gross-Prasad pair `U(r) ⊃ U(k)`, `r - k = 2ϱ+1`. It is not an instance of a published theorem. The main term is not the diagonal: it sits in the big Bruhat cell and equals the Cauchy-Schwarz minimum. Missing from the literature: sharp constant `1+O(b^-4)` at unbounded rank, principal level at two primes, the open-cell/Siegel evaluation. |
| (c) the real place | IDENTITY + IMPORT + ANALOGY | Three classical objects: (i) the stationary point is the moment-map point of the orbit method for the Bessel subgroup, and its first frame vector is the divided-difference functional (digits, 4.2); (ii) the mean value inequality is the noncompact corner-density formula with exponent `r-2n = k-1`; (iii) the Schur bound is the reproducing property of a discrete series coefficient. Not Harish-Chandra-Itzykson-Zuber and not Duistermaat-Heckman (those are exact; this is a one-sided Laplace bound). |
| (d) compression | precise obstruction | Restated geometrically: 1,130 lines (linear algebra layer) completely, and the statement-level architecture of the other 58,121. Proved more shortly: 0 lines. A geometric proof of the second moment would need a sharp upper bound for the open-cell term by other means; none is known. |

Lines affected (unit list `units.json`, G019-G034; total of `New/`: 191,998 lines):

| block | files | lines | status under this note |
|---|---|---|---|
| SecondMoment (FewTranslates, SpanningTheorem, PositiveType) | 3 | 1,130 | restated as 2.2-2.6; proof on half a page; no shorter than the reader's edition already is |
| Multiplicities | 2 | 902 | unchanged (rests on the library trace comparison) |
| Bessel (real place) | 12 | 6,513 | identified (section 4), not shortened |
| Unfolding | 19 | 14,824 | identified as relative trace formula unfolding (section 3), not shortened |
| RemainingTerms | 23 | 14,117 | identified as counting of sublattices by discriminant (3.5), not shortened |
| MainTerm | 10 | 5,833 | identified as one-sided Poisson + Siegel's formula (3.4), not shortened |
| Frames (two frames at one place) | 22 | 15,932 | no classical counterpart found; OPEN |
| total | 91 | 59,251 | 30.9 percent of `New/` |

## 1. The statement (IMPORT, checked)

`New.Data.enough_forms` (`New/Reduction/ShortAndEnough.lean:448`):

    0 < D.targetDim ∧ ∃ t : Finset D.chosenGL,
      #t * finrank ℂ D.ramifiedSourceForms ≤ 5 * D.targetDim * log (1 + 2 * D.b ^ 2) ∧
      (1 - 4 / D.b ^ 2) * D.targetDim ≤ finrank ℂ ↥(⨆ s ∈ t, (D.normalizedPoincare s).range)

Here `D.chosenGL = Ḡ = ∏_w GL_r(F_w)` over the chosen places above the two level primes;
`normalizedPoincare s` is a nonzero scalar multiple of `e0 ∘ ρ(s) ∘ P` restricted to the ramified
source forms. It is used once, in `star_inequality` (`New/Reduction/MainInequality.lean:86`): the
second conjunct gives the number `n >= (1-4/b^2) d_T` of independent short integral forms, and the
first conjunct bounds the index, because each translate costs `2·errorUnit` per dimension of the
source (`indexLe_normalizedPoincare`). So both the share and the count are used.

It follows from three declarations, all checked:

* `New.isSpread_of_second_moment` (`FewTranslates.lean:320`): finite group `Γ`, unitary `ρ` on
  `T`, symmetric projection `pr0` commuting with `ρ`, `B : S → T`, `eps >= 0`,
  (H1) `IsNearIsometry (pr0 ∘ B) eps`, i.e. `dim U - eps·dim S <= ‖pr0 B pr_U‖²_HS` for all `U ⊂ S`,
  (H2) `dim(range pr0) · Σ_s ‖B* ρ(s) B‖²_HS <= #Γ · (1+eps)(dim S)²`.
  Conclusion: `IsSpread (s ↦ pr0 ρ(s) B) (3/2·eps)`: for every `L ⊂ range pr0`, of share `α`, some
  `s` has `dim (pr0 ρ(s) B)^{-1}(L) <= ((1+α)/2 + 3eps/2)·dim S`.
* `New.IsSpread.exists_few_le_finrank_iSup_range` (`FewTranslates.lean:479`): spread with defect
  `3eps/2`, `0 < eps < 1/16` gives `t` with `#t·dim V <= (5/2)(1+log(1/(16 eps)))·dim W` and span
  of dimension `>= (1-16 eps) dim W`.
* `New.Data.isSpread_goodPoincare` (`SpanningTheorem.lean:339`) with `eps = (8b²)^{-1}`, from
  `isNearIsometry_e₀_comp_scaledPoincare` (defect `5 b^{-4}`),
  `sum_hilbertSchmidtNorm_scaledPoincare_sq_le` (`Σ_s ‖P*ρ(s)P‖² <= (1+9/b⁴)·D_main`),
  `targetDim_le_card_mul_besselDegree_mul_mass` (`d_T <= #Ḡ · deg · mass(E,r)`), where
  `D_main = d_S²/(deg·mass)` (`Filling.mainSecondMoment`, `Setup.lean:477`) and
  `d_S = #Cl_S · #I_S` is the dimension of the source (`sourceDim`).

## 2. Objective (a): the frame form

Notation: `T` a finite-dimensional Hilbert space, `Γ` a finite group acting unitarily by `ρ`, `pr0`
the orthogonal projection on a `Γ`-stable subspace `T0`, `d0 = dim T0`, `B : S → T` linear,
`s = dim S`, `c = s/d0`. Norms of operators are Hilbert-Schmidt; `⟨X,Y⟩ = tr(X*Y)`.

**Definition.** The frame operator of the family `(ρ(γ)B)_{γ∈Γ}` is

    F = (1/#Γ) Σ_γ ρ(γ) B B* ρ(γ)^{-1}.

It is positive, commutes with `Γ`, and `tr F = ‖B‖²`. In frame theory this is the frame operator
of a group-generated operator-valued frame (a fusion frame; Casazza-Kutyniok 2004, Sun 2006,
Vale-Waldron 2005 for the group case; references from memory). The family is tight on `T0` when
`F = c·pr0`.

**2.1 Lemma (THEOREM; the Lean step `h_norm` of `sq_sum_hilbertSchmidtNorm_orthoProj_comp_le`).**
`‖F‖² = (1/#Γ) Σ_σ ‖B* ρ(σ) B‖²`.

Proof. `‖F‖² = #Γ^{-2} Σ_{γ,δ} tr(ρ(γ)BB*ρ(γ)^{-1} ρ(δ)BB*ρ(δ)^{-1})
= #Γ^{-2} Σ_{γ,δ} ‖B*ρ(γ^{-1}δ)B‖²`. ∎

So hypothesis (H2) reads `‖F‖² <= (1+eps)·s²/d0`, and (H1) at `U = S` reads
`tr(pr0 F) = ‖pr0 B‖² >= (1-eps)·s`.

**2.2 Theorem (tight frame up to `3 eps`; THEOREM).** Under (H1) at `U = S` with defect
`eps_1` and (H2) with `eps_2`:

    ‖F - c·pr0‖² <= (eps_2 + 2 eps_1)·s²/d0,   that is   ‖(d0/s)·F - pr0‖² <= (eps_2 + 2 eps_1)·d0.

Proof. `‖F - c pr0‖² = ‖F‖² - 2c·tr(pr0 F) + c² d0 <= (1+eps_2)s²/d0 - 2(1-eps_1)s²/d0 + s²/d0`. ∎

Conversely, if `‖F - c pr0‖² <= η s²/d0` then `‖F‖² <= (1+sqrt η)² s²/d0` and
`tr(pr0 F) >= (1 - sqrt η) s` (Cauchy-Schwarz against `pr0`). So (H2) together with the case
`U = S` of (H1) is equivalent, up to the change `eps ↔ sqrt eps`, to: *the normalised frame
operator is `pr0` up to relative Hilbert-Schmidt error `O(sqrt eps)`*. The remaining content of
(H1), for `U ≠ S`, is that `B` itself is close to an isometry (`‖B*B - 1‖² <= eps² s` suffices,
`isNearIsometry_of_hilbertSchmidtNorm_le`).

For the data: `eps_1 = 5b^{-4}`, `eps_2 = 9b^{-4}`, so

    ‖(d_T/d_S)·F - e0‖²_HS <= 19·b^{-4}·d_T.                                   (2.2D)

**2.3 Theorem (second moment ⇒ spread; the two-line proof; THEOREM = `isSpread_of_second_moment`).**

Line 1. For `W ⊂ T0` with `dim W = α d0`:
`(1/#Γ) Σ_γ ‖pr_W ρ(γ) B‖² = tr(pr_W F) <= ‖pr_W‖·‖F‖ <= sqrt(α d0)·sqrt(1+eps)·s/sqrt(d0)
= s·sqrt(α(1+eps)) <= s·(1+α+eps)/2`.
So some `γ` has `‖pr_W ρ(γ) B‖² <= s(1+α+eps)/2`.

Line 2. For that `γ` let `W' = (pr0 ρ(γ) B)^{-1}(W)`. On `W'`, `ρ(γ) pr0 B = pr_W ρ(γ) B` (because
`pr0` commutes with `ρ(γ)` and `W ⊂ T0`), so by (H1)
`dim W' - eps s <= ‖pr0 B pr_{W'}‖² <= ‖pr_W ρ(γ) B‖² <= s(1+α+eps)/2`. ∎

The exact inequality used in Lean is the first one of line 1: Cauchy-Schwarz for the pair
`(pr_W, F)` in the Hilbert-Schmidt inner product
(`sq_sum_hilbertSchmidtNorm_orthoProj_comp_le`, checked:
`(Σ_s ‖pr_W ρ(s) B‖²)² <= dim W · #Γ · Σ_s ‖B*ρ(s)B‖²`), followed by the arithmetic-geometric
mean. The step `sqrt(α(1+eps)) <= (1+α+eps)/2` discards information: before it, the bound is
`dim W' <= s(sqrt(α(1+eps)) + eps)`.

**2.4 Corollary (rank inequality; THEOREM).** `rank(pr0 F pr0) >= (tr pr0 F)²/‖pr0 F pr0‖²
>= (1-eps_1)²/(1+eps_2)·d0 >= (1 - 2eps_1 - eps_2)·d0`.

This is the inequality `rank >= (tr G)²/tr(G²)` proposed in the task. It gives the share spanned
by *all* translates (for the data: at least `1 - 19 b^{-4}`, better than the `1 - 4/b²` of
Theorem B), but no bound for the number of translates. Lean does not use it; it uses 2.3 for
every intermediate subspace and then a greedy choice (`IsSpread.exists_codim_le`): while the
missing share exceeds `16 eps`, one more translate multiplies the codimension by at most
`1 - 2s/(5 d0)`. The count `#t·s <= (5/2)(1+log(1/(16 eps)))·d0` is what the index bound of the
main inequality consumes.

**2.5 Spectral form (THEOREM; Schur's lemma).** Decompose `T0 = ⊕_π V_π ⊗ M_π` over the
irreducible representations `π` of `Γ` occurring in `T0`, `M_π = Hom_Γ(V_π, T0)`. Averaging over
`Γ` is the orthogonal projection of `End(T)` on the commutant, so

    pr0 F pr0 = ⊕_π 1_{V_π} ⊗ Φ_π,   Φ_π = (dim V_π)^{-1}·tr_{V_π}(pr_π B B* pr_π),
    ‖pr0 F pr0‖² = Σ_π dim V_π·‖Φ_π‖²,   ‖pr0 F pr0 - c pr0‖² = Σ_π dim V_π·‖Φ_π - c·1_{M_π}‖².

So near-tightness is a statement about multiplicity spaces only: for each type `π` of the finite
group `Ḡ`, the Gram operator `Φ_π` of the `π`-components of the Poincare images, acting on
`M_π`, is close to the scalar `c`, in the mean over `π` with weight `dim V_π`. For the data,
`M_π` is the space of automorphic forms on `Y_0` of principal level and `Ḡ`-type `π`.

**2.6 Sharpness (THEOREM, from the imports of section 1).** By 2.1 and Cauchy-Schwarz,
`Σ_s ‖P*ρ(s)P‖² = #Ḡ·‖F‖² >= #Ḡ·(tr e0 F)²/d_T >= #Ḡ·(1-5b^{-4})²·d_S²/d_T`. With the two upper
bounds of section 1:

    #Ḡ·(1-5b^{-4})²·d_S²/d_T  <=  Σ_s ‖P*ρ(s)P‖²  <=  (1+9b^{-4})·d_S²/(deg·mass),
    hence   (1 - 19 b^{-4})·#Ḡ·deg·mass  <=  d_T  <=  #Ḡ·deg·mass.

Two consequences. (i) The analytic theorem `sum_hilbertSchmidtNorm_scaledPoincare_sq_le` is an
upper bound that agrees with the unconditional lower bound up to the factor `1 + O(b^{-4})`:
the second moment of the Poincare map is at its Cauchy-Schwarz minimum. There is no slack to
lose in any reformulation. (ii) The dimension of the target is determined to relative precision
`19 b^{-4}` by the two counts; the lower bound for `d_T` is not stated in Lean in this form (the
proportion of good types is proved separately, `bad_types_rare`), and here it is a by-product.

**2.7 Redundancy (THEOREM from IMPORTs, reader's edition).** For `t` in `R̄_0` (the reduction of
the Bessel subgroup), `P*ρ(st)P = P*ρ(s)P ∘ r_ψ(t)` with `r_ψ(t)` norm-preserving
(`HasAmplitudeBlocks.adjoint_comp_rep_mul_right`), so the orbit has at most `#Ḡ/#R̄_0` distinct
ranges, and its redundancy is `(#Ḡ/#R̄_0)·d_S/d_T >= d_S/(#R̄_0·deg·mass) = D_main/D_id`, where
`D_id = #R̄_0·d_S` (`identitySecondMoment`). Admissibility conditions (7), (8) of the filling
(`Filling.IsAdmissible`) are

    b^{11kf} <= D_main/D_id <= (M/b⁶)^{kf}.

So the frame is oversampled by a factor at least `b^{11kf}`, and Theorem B selects from it a
subfamily of redundancy at most `5 log(1+2b²)`.

**2.8 What "second moment" means here.** `Σ_s ‖P*ρ(s)P‖²` is `#Ḡ·tr(F²)`; `(tr F)²/d_T` is its
least possible value. The quantity `tr(F²)·d_T/(tr F)² - 1` is the variance of the eigenvalues of
`F` on `T0` relative to their mean. Theorem B's analytic input is: *this variance is at most
`O(b^{-4})`*.

**Twin-ladder terms.** None of the owner's twin-ladder vocabulary applies exactly in this
section; the statement is a statement about one orbit of one operator. (The earlier notes
already record that the intertwiner reading has no reach here; that is not repeated.)

## 3. Objective (b): the second moment as a trace formula

### 3.1 Dictionary (IDENTITY of definitions; Lean files named)

| grh-lean | standard name |
|---|---|
| shape `(ϱ, κ, k0)`, `r = 2ϱ+k+1`, form = `ϱ` hyperbolic planes ⊕ `diag(1,…,1,-N)` on `κ ⊔ {z}` | hermitian space `V` of rank `r` with a subspace `W = ⟨x_i⟩` of rank `k`, `W^⊥` = `ϱ` hyperbolic planes ⊕ a line: the Bessel case of Gan-Gross-Prasad, `dim V - dim W = 2ϱ+1` odd |
| `besselU` (block unitriangular for the levels, `Lib/General/Groups/BesselGroups.lean:275`, checked), `besselH`, `besselS = U·H` | unipotent radical of the parabolic fixing the isotropic flag `e_1 ⊂ … ⊂ e_ϱ`; `H = U(W)`; the Bessel subgroup |
| `simpleRootSum` (`Lib/DiscreteSeries/Bruhat/FloorGroups.lean:907`, checked): sum of the entries at consecutive frame vectors `e_1,…,e_ϱ,z`; `wave(c) = exp(c - c̄)` | the generic character of `U` whose stabiliser in the Levi is `U(W)` |
| `IsBesselFunction` (`F(uy) = wave(σ(u))F(y)`, `F(h y) = rep(h)F(y)`) of discrete series type | a vector in the Bessel model of a discrete series of `U(V)(R)` |
| source `C^{Cl_S × I_S}` | automorphic forms on the definite group `U(W)` of level `K_X`, tensor the local Bessel coordinates |
| `Filling.Fits.poincareSeries` (`PoincareSeries.lean:307`, checked): `g ↦ Σ_a φ_a Σ_{γ∈Γ} cutBessel_a(γ g)` | Bessel-Poincare series attached to a form on `U(W)` |
| adjoint `P*` | Bessel period (Fourier-Bessel coefficient along `U`, paired with forms on `U(W)`) |
| `petersson_poincare` (`PoincareSeries.lean:734`, checked): `⟨k P_{a'}, P_a⟩ = vol(K(M))·A_univ(c,s,c')_{(i,i')}` | Petersson formula: geometric side of the relative trace formula for `(R,ψ)\G/(R,ψ)` |
| big cell `γ = u^{-1} w_p σ u'`, heads `p`, `kloostermanSum`, `besselOrbitalIntegral` | Bruhat decomposition, Kloosterman sums, Bessel transforms (orbital integrals at infinity) |
| `siegel_sum_le_lintegral_sphere` | Siegel's formula for representation numbers of the rank-`k` hermitian form, as an upper bound |
| `Filling.sieve` | Poisson summation in the torus entries, one entry at a time, in one-sided form |

So `Σ_s ‖P*ρ(s)P‖²` is the squared Hilbert-Schmidt norm of the geometric side of a
Kuznetsov-type relative trace formula, summed over the finite group at the level primes.
By 2.5 it equals a weighted sum over `Ḡ`-types of squared Gram operators of Bessel periods.

### 3.2 Where the main term is (THEOREM from IMPORTs, reader's edition)

The sum over rational `γ` splits (p05, "The moments"):

* `γ ∈ R_0`: the identity block, `A_{R_0}(c,1,c')_{ij} = ν_S·δ` (`amplitudeSum_besselS_one_eq_ite`).
  Contribution to the second moment: `D_id = #R̄_0·d_S`.
* characters disagree: zero (`amplitudeSum_eq_zero_of_not_charsAgree`).
* remaining terms with degenerate reduction: at most `b^{-12}·D_id` near the Bessel subgroup
  (`secondMoment_compl_besselS_le`), and a share `b^{-4}` of the total elsewhere
  (`sum_leadingMinor_eq_zero_le`, by the positive-type lemma `card_mul_sum_det_eq_zero_le`).
* open reductions, `γ` in the big cell with nonzero discriminant: at most
  `(1+b^{-4})·D_main·ν²` (`linkSecondMoment_isOpenElement_le`).

By 2.7, `D_main >= b^{11kf}·D_id`. So the main term is **not** the diagonal. It is the
Kloosterman (big cell) term, and by 2.6 it must be there: a frame of redundancy `R` has
`tr(F²)` equal to `R` times its diagonal part when it is tight. The theorem to prove is therefore
an *upper bound with sharp constant* for the full `ℓ²` mass of the Kloosterman side. This is the
reverse of the usual use of Petersson/Kuznetsov, where the Kloosterman side is an error term.

### 3.3 Large sieve reading (ANALOGY)

`F ≈ c·e0` says: for `Φ` in the target, `(1/#Ḡ) Σ_γ ‖P* ρ(γ)^{-1} Φ‖² ≈ c‖Φ‖²`, i.e. the Bessel
periods of the `Ḡ`-translates of `Φ` against all forms of level `K_X` on `U(W)` satisfy an
approximate Parseval identity. In the classical setting this is the dual large sieve inequality
`Σ_n |Σ_f c_f λ_f(n)|² <= (N + O(Q))‖c‖²` in the range `N >> Q`, where the constant is
asymptotically exact (Deshouillers-Iwaniec 1982, Duke-Friedlander-Iwaniec 1994 for Fourier
coefficients of cusp forms; from memory). The redundancy `b^{11kf}` of 2.7 is the ratio `N/Q`.

Where the analogy breaks. (i) The large sieve is an operator-norm inequality; here only the
Hilbert-Schmidt deviation is bounded (2.2), which is weaker and is all the spanning argument
needs. (ii) Classical large sieves average over frequencies `n <= N` at fixed level; here the
frequency (the character `ψ_S` of conductor `M`) is fixed and the average is over `#Ḡ/#R̄_0`
conjugates ("cusps") and over the automorphic spectrum of the smaller group `U(W)`. (iii) No
form of the classical proofs (duality plus Weil's bound for Kloosterman sums) gives the constant
`1+O(b^{-4})` on the Kloosterman side; grh-lean obtains it from positivity (Gram matrices at the
top of the sieve, `SieveSystem` field 3) and from Siegel's formula.

Second analogy: by the refined Gan-Gross-Prasad conjecture in the Bessel case (Ichino-Ikeda,
N. Harris, Y. Liu; proved for tempered cuspidal data on unitary groups by Beuzart-Plessis-Liu-
Zhang-Zhu 2021 for corank one and Beuzart-Plessis-Chaudouard, Forum Math. Pi 2025, for Bessel
periods; the second reference verified by search, the statements from memory) the eigenvalue of
`F` on a Hecke eigenspace is a sum over forms `σ` on `U(W)` of `L(1/2, π × σ)` times local
factors. Under that reading 2.8 says that the first moment over `σ` of these central values has
small variance in `π`. Where it breaks: grh-lean does not use and does not prove any period
formula; the target contains non-tempered and endoscopic forms to which the formula does not
apply as stated; the ranks (`r` of size about `x^5`, with `k >= 1000(2ϱ+2)^9`) are outside any
quantitative published result. This reading is recorded because it explains the earlier note in
an earlier working note of the author (not published) that the exchange constant is a quotient of L-values; it is not used.

### 3.4 Is it an instance of a published theorem? (precise obstruction)

No. Candidates and what each lacks:

* Petersson / Kuznetsov on GL(2); Duke-Friedlander-Iwaniec large sieve. Lacks: rank; and the
  GL(2) analogue of 2.7 is false at fixed weight (the orbit of one Poincare series under
  `SL_2(Z/M)` spans at most `[SL_2(Z/M):N̄] ≍ M²` dimensions, the space has dimension `≍ kM³`):
  the oversampling comes from the automorphic forms on `U(W)` in the source, which have no GL(2)
  counterpart.
* Sarnak-Xue density; Blomer, "Density theorems for GL(n)" (Invent. 2023); Assing-Blomer, "The
  density conjecture for principal congruence subgroups" (Duke 173 (2024)); Assing-Blomer-Nelson
  (arXiv:2404.05561) (titles and venues verified by search; contents from memory). Same
  mechanism: a Kuznetsov-type formula at principal level with bounds for Kloosterman sums. They
  give upper bounds with unspecified constants depending on the rank, for GL(n), and bound the
  Kloosterman side as an error. Needed here: unitary groups with a Bessel (not Whittaker)
  period, the constant `1+O(b^{-4})`, uniformity for rank growing with the level.
* Jacquet-Rallis and Bessel relative trace formulas (Y. Liu, arXiv:1012.4538, verified by
  search; W. Zhang; Beuzart-Plessis-Chaudouard-Zydor). They compare two trace formulas to prove
  period identities; they do not evaluate or bound the geometric side.
* Nelson-Venkatesh, "The orbit method and analysis of automorphic forms" (Acta Math. 226 (2021),
  verified by search): asymptotic formula for averages of Gan-Gross-Prasad periods in arbitrary
  fixed rank, corank one, family size about the fourth root of the conductor. Closest in method
  to the real place (section 4). Lacks: higher corank `2ϱ+1`, level aspect at principal level,
  growing rank, and it gives first moments, not the Hilbert-Schmidt bound.
* Mass formulas (Siegel; Braun for hermitian forms; Gan-Hanke-Yu 2001; from memory). These are
  inputs: `mass(E,r)` in `D_main` and in the dimension count, and Siegel's formula at the top of
  the sieve (`classSum_eq_mul_normDensity`, library). They cover the two ends of 2.6, not the
  passage between them.

What is missing in one sentence: a theorem that the open-cell term of the Bessel relative trace
formula on `U(r)`, at principal level `M = p_0 p_1` and discrete series weight with a large gap,
has `ℓ²` mass at most `(1+o(1))` times `(source dimension)²/(formal degree × mass)`, uniformly in
the rank. In grh-lean this is `Filling.linkSecondMoment_isOpenElement_le` with its 21,765 lines
of support (MainTerm + Frames).

### 3.5 The geometric content of the two analytic blocks (ANALOGY, with exact Lean anchors)

Main term (5,833 lines). After the big-cell decomposition, a block is a sum over heads
`p ∈ (E^×)^ϱ` and a last entry `t`; the vector of middle entries `x` satisfies
`N·x*x = t t̄ - N²`, a representation of a number by the hermitian form of rank `k`. The count
of such `x`, class by class, is a product of local densities (Siegel). The entries of the head
are then integrated out one at a time by Poisson summation on `E ⊂ ∏_v C × E_T`, in the
one-sided form valid for positive-definite kernels. Geometrically: *the number of rational
points of the open Bruhat cell with given frame Gram matrix is at most `1+b^{-6}` times its
adelic volume*, and the adelic volume is `1/(deg·mass)` per unit of source dimension squared.
This is an equidistribution statement for integral points on the affine homogeneous variety
`{Z(γ) = Z}`; equality `D_main·deg·mass = d_S²` is a comparison of Tamagawa measures.

Remaining terms (14,117 lines + part of Unfolding). The degenerate `γ` (frame and its image meet,
or lie in a proper sublattice) are counted by sublattices of the frame lattice ordered by
discriminant: `sum_discriminant_inv_le`, `tsum_submoduleIndex_inv_pow_le`, `siegel_lemma`,
`sum_pairDiscriminant_inv_le`. In Arakelov terms these are bounds for the number of saturated
hermitian sublattices of given rank and bounded degree (W. Schmidt 1968 over Q, Thunder 1993
over number fields; from memory), used here as convergent sums `Σ disc^{-s}` with explicit
constants rather than asymptotics. The published asymptotics do not have constants uniform in
the rank, which the proof needs (`r` grows).

## 4. Objective (c): the real place

### 4.1 The stationary point is the moment-map point (THEOREM from IMPORT, reader's edition)

`IsStationary.trace_eq_and_phase_eq` (`New/Appendix/DiscreteSeries/Positions`): for a stationary
position `(v, i_0)` and `Y` in the Lie algebra of the conjugated Bessel group (`Y` lowers the
flag of `v` with sum `σ`, `Y†` with sum `σ'`, and `Y` induces `Y'` on `i_0`):

    tr(μ_l Y) - tr(μ_k Y') = σ + conj(σ').

Read as a statement about linear functionals: the element `μ_l` of the coadjoint orbit of the
discrete series (the diagonal matrix of the lowest K-type), transported by `x_0`, restricts on
the Lie algebra of the Bessel group `R = U ⋊ H` to `dψ + μ_k`. In the orbit method this is the
condition that the coadjoint orbit of `π` meets the preimage of the orbit of `(ψ, σ)` under
`g* → r*`; the Bessel period `∫_R c_l(x_0^{-1} s x_0)·conj(c_{l_H}(s))·ψ^{-1}(s) ds` then
localises at `s = 1`, and Laplace's method gives its size
(`IsStationary.period_lower_bound_of_surjective`: volume of a ball `<= β^{20(r+k)²}·|period|`).
This is the mechanism of Nelson-Venkatesh (Acta 2021, Part III, "stability") in the special case
of a discrete series with a large gap, where the matrix coefficient is explicit (Flensted-Jensen
integral, `HCParam.dsCoeff`) and no microlocal calculus is needed. It is not the
Harish-Chandra-Itzykson-Zuber formula and not Duistermaat-Heckman: those are exact evaluations
of orbit integrals on compact groups; the Lean statement is a one-sided inequality on a
noncompact group, proved by localisation (`norm_dsCoeff_pow_four_le`: `|c_l(g)|⁴ <=
(1+‖y(g)‖²)^{-h}`) and a second-order expansion at the identity.

Branching interpretation (ANALOGY): existence of the stationary position is the orbit-method
shadow of the nonvanishing of the Bessel model for a pair of discrete series (Gan-Gross-Prasad
at the real place; H. He 2017 for discrete series of `U(p,q)`; from memory). It breaks in that
Lean needs a quantitative lower bound for one explicit period, not existence of a functional.

### 4.2 The stationary frame is a divided difference (IDENTITY, digits)

`IsStationary` requires `μ_l v_a = v_{a+1}` (`a < d`), and `IsPosition` requires the Gram matrix
`v† J_ε v` to vanish except for the entry `(d,d) = ±1`. So `v_a = μ^a v_0` (a Krylov frame) and
`Σ_i ε_i |c_i|² μ_i^j = 0` for `j < 2d`, `= ±1` for `j = 2d`, where `v_0 = (c_i)` is supported
on the steep indices. On `2d+1` nodes the unique solution is
`ε_i|c_i|² = ± 1/∏_{j≠i}(μ_i - μ_j)`: the divided-difference functional of order `2d`. Its
weights alternate in sign when the nodes are ordered. This is the hypothesis `IsSteep`: signs
`ε_{e(i)} = (-1)^i` with `i ↦ μ_l(e(i))` strictly decreasing. In `exists_isStationary` the number
of steep indices is `L = L' + 2d + 1`; in the application (`exists_stationary_point`) `d = ϱ`
and `L' = 1`, so there are `2ϱ+2` nodes and the admissible signed measures are
`a·dd[μ_0..μ_{2ϱ}] - b·dd[μ_1..μ_{2ϱ+1}]` with `a, b >= 0`, `a - b = ±1` (both terms have the
sign pattern `(-1)^i`); the remaining parameter is fixed by the condition
`i_0† μ_l i_0 = μ_k` on the compression. The case `L' = 0` is the one checked in digits. Check (`scripts/b03_stationary_toy.py`, 40 digits, `d =
1, 2, 4, 7`): signs alternate; largest Gram entry off `(d,d)` is below `2e-34`; entry `(d,d)` is
`1.000000000000`.

Geometric statement: *the isotropic flag of the Bessel subgroup in stationary position is the
flag of polynomials of degree `< d` in `L²` of the signed measure `Σ ε_i|c_i|² δ_{μ_i}`, which
annihilates polynomials of degree `< 2d`.* (The library file used in the Lean proof is
`Lib/General/Algebra/ResidueSums`; residue sums of `1/∏(z-μ_j)` are divided differences. The
Lean proof text was not re-read in this pass.)

### 4.3 The mean value inequality is the corner-density formula (IDENTITY at `ϱ = 0`; ANALOGY in general)

`RealPlace.lintegral_gramSection_le` (`Bessel/MeanValue.lean:588`, checked):

    ∫_{Z ∈ Ω} c_G·g(Z)^{k-1} ∫∫ f(s' γ_Z s) dη(s) dη(s') dZ  <=  ∫_{G_1} f,
    g(Z) = |det Z|² - |leading minor of order ϱ|²,   c_G = vol U(k)/vol U(r) × 2π^k/(k-1)!.

It says that the image of Haar measure under the frame Gram map `γ ↦ Z(γ) = (h(f_α, γ f_β))`
dominates `c_G·g(Z)^{k-1} dZ`. For the compact group `U(N)` the corner map `u ↦` (top-left
`n × n` block) sends Haar measure to a constant times `det(1 - Z*Z)^{N-2n} dZ` on `‖Z‖ < 1`
(Hua 1958; Zyczkowski-Sommers 2000, arXiv chao-dyn/9910032, title verified by search; exponent
checked here against the case `n = 1`, where `|u_11|²` has the Beta(1, N-1) law, density
`∝ (1-|z|²)^{N-2}` on the disc). With `N = r`, `n = ϱ+1`: `N - 2n = k - 1`, the Lean exponent.
At `ϱ = 0` the frame is the single negative vector `z`, `G_1 = U(k,1)`, `Z = -γ_zz`,
`g(Z) = |Z|² - 1`, and the Lean density `(|Z|²-1)^{k-1}` on `|Z| > 1` is the noncompact dual of
`(1-|z|²)^{N-2}`, `N = k+1`. For `ϱ > 0` the frame contains isotropic vectors and the defining
function is `|det Z|² - |d|²` instead of `det(Z*Z - 1)`; the exponent is the same (it is the
dimension count of the fibre), the function is not, and Lean proves an inequality, not an
equality.

### 4.4 The Schur bound and orthonormality (THEOREM, classical)

`IsBesselFunction.hasSchurBound_of_convolve_eq` and
`formalDegree_mul_integral_norm_sq_besselAverage` are the Schur orthogonality relations for a
discrete series: `d_l c_l` is a convolution idempotent, so right convolution with it is a
projection of norm one, and `‖W‖²_{L²(U\G)} · d_l` equals the value of the period at the base
point. The constant `deg^{-1}·#I` in `HasSchurBound` is the formal degree; it is the same `deg`
that appears in `D_main` and in the dimension count, and the cancellation of 2.6 is the
cancellation of this formal degree (Harish-Chandra's formula = Weyl's dimension polynomial,
library `Orbital.harish_chandra_degree_and_orbital`).

### 4.5 Two frames at one place (OPEN)

The 22 files of `Frames/` (15,932 lines) bound the forms `I_j(p,q)`: integrals of products of two
correlations of a Bessel function at two Weyl translates, with a gain from oscillation in one
torus entry (`formIntegrandL1Norm_sq_le_of_char`, Plancherel on a quadric) summed over dyadic
shells of positions. The decay is `dampedPower(k - n⁷, |ξ|^{-1})`, a power of order about `k`
in the frequency: the counterpart of `J_{k-1}(x) << x^{k-1}/Γ(k)` for small argument in the
classical Petersson formula, where `k` is the weight. Beyond this exponent match no classical
theorem was identified that implies the sieve-system axioms (`SieveSystem`, six fields) at `C`
or at the finite places. This block is local harmonic analysis specific to the proof.

## 5. Objective (d): compression

**What a geometric proof would look like.** Statement to prove (2.2D): the frame operator of the
`Ḡ`-orbit of the Bessel-Poincare map equals `(d_S/d_T)·e0` up to Hilbert-Schmidt error
`sqrt(19) b^{-2} sqrt(d_T)·(d_S/d_T)`. By 2.6 this is equivalent to one upper bound: the `ℓ²`
mass of the geometric side is at most `(1+O(b^{-4}))·#Ḡ·d_S²/d_T`. A proof has four steps:

1. linear algebra: 2.1-2.4 and the greedy count. Half a page. (Lean: 1,130 lines.)
2. unfolding: Petersson formula for Bessel-Poincare series at principal level. In a paper that
   may cite the standard unfolding and strong approximation, 6-10 pages. (Lean: 14,824.)
3. the open cell: Bruhat decomposition, local factorisation into Kloosterman sums and Bessel
   transforms, one-sided Poisson in the torus variables, Siegel's formula at the top; plus the
   local bounds feeding the sieve. No citation replaces the local bounds. Reader's edition:
   about 35 pages for statements and proof sketches (p06 §§3-5). (Lean: 21,765.)
4. the degenerate terms: counting sublattices by discriminant with constants uniform in the
   rank; real-place bounds for Bessel functions. Reader's edition: about 30 pages. (Lean:
   20,630 = RemainingTerms + Bessel.)

Plus equality of multiplicities (902 lines; from the library's trace comparison) to move the
dimension count to the definite space.

**Honest length.** The reader's edition already states and sketches all of this in p05 + p06,
4,085 lines of TeX (about 80 pages). A version in standard automorphic language, with the
dictionary of 3.1 and the frame form of section 2, would not be shorter in proof; it would be
shorter in definitions (the notions "filling", "spread", "near isometry", "amplitude block",
"sieve system" would become "Bessel datum", "frame operator", "relative trace formula kernel",
"positive-definite family with Poisson descent"). Estimated saving in the reader's edition:
definitions and notation only, of the order of 10 percent; no theorem is removed.

**What can be cited.** Schur orthogonality and formal degrees; Siegel's formula and the mass
formula (already library inputs, not counted in the 59,251 lines); the Bruhat decomposition;
Poisson summation; the corner-density formula (4.3) as motivation only, since Lean needs the
indefinite, isotropic-frame version. None of these citations removes a declaration of
`New/Spanning`.

**Why no shortcut through the spectral side.** By 2.5 one could try to bound
`Σ_π dim V_π ‖Φ_π‖²` directly. This requires the individual sizes of the Gram operators of Bessel
periods on each `Ḡ`-type, i.e. period formulas and second moments of central L-values in a
range where nothing is known (3.3). The geometric side is the only side on which the proof has
positivity and an exact count. Precise obstruction: any proof of (H2) must establish the upper
bound of 2.6, which is sharp to `1+O(b^{-4})`. A method that loses a constant factor `C` on the
Kloosterman side gives only the share `1/C` (2.4), and 2.3 becomes
`dim W' <= s(sqrt(αC) + eps)`, which is empty for `α >= 1/C`: the greedy choice stops at share
`1/C`. The main inequality uses the share `1 - 4/b²`, so the constant must be `1 + O(b^{-2})`.

**Relation to the slope method (ANALOGY).** In the arrangement A/B/C read as a slope inequality
for the map `⊕_{γ∈t} (source lattice) → (target lattice)`, Theorem A bounds the heights of the
map, Theorem C bounds the degree of the target from below, and Theorem B is the statement that
the map has generic rank `>= (1-4/b²) d_T` with source rank `<= 5 log(1+2b²) d_T`. In
transcendence proofs this slot is the zero estimate. It breaks in that zero estimates are
algebraic (intersection theory); here the rank is obtained by an `L²` argument on a finite group
orbit, and no algebraic proof is known.

## 6. Numerical check of the frame inequality

`scripts/b03_frame_toy.py` (output in `scripts/b03_frame_toy.out`; numpy; run through
`memcap.sh 8`). Model: `Γ = Z/n` acting on `C^n` by shifts, `T0` = span of `d0` frequencies,
`B` random with `pr0 B` an isometry (or with singular values spread by 5 percent), `eps` the
least number satisfying (H1) and (H2), computed exactly (`eps_1 = Σ_i max(0, 1-λ_i(B*pr0 B))/s`).

| case | n, d0, s | eps | 2.1 rel. error | `‖F-c pr0‖²` vs `3 eps s²/d0` | rank vs `(tr F)²/tr F²` | greedy `#t` vs bound | span vs `(1-16eps)d0` |
|---|---|---|---|---|---|---|---|
| generic | 240, 200, 60 | 0.0108 | 8e-16 | 0.195 <= 0.584 | 200 >= 197.9 | 3 <= 23.0 | 180 >= 165.4 |
| generic | 360, 300, 100 | 0.0065 | 4e-16 | 0.218 <= 0.655 | 300 >= 298.0 | 3 <= 24.4 | 300 >= 268.6 |
| generic | 1200, 1000, 200 | 0.0038 | 2e-16 | 0.151 <= 0.453 | 1000 >= 996.2 | 5 <= 47.6 | 1000 >= 939.6 |
| isometry defect 5% | 1200, 1000, 200 | 0.0233 | 4e-16 | 0.152 <= 2.80 | 1000 >= 996.2 | 4 <= 24.8 | 800 >= 627.0 |
| small source | 600, 500, 20 | 0.0445 | 1e-15 | 0.036 <= 0.107 | 500 >= 478.7 | 8 <= 83.8 | 160 >= 144.1 |
| concentrated on half of T0 | 240, 200, 60 | 1.011 | 4e-16 | 18.2 <= 54.6 | 100 >= 99.5 | n/a (eps > 1/16) | n/a |

Also checked in every case: `tr(pr_W F) <= s·sqrt(α(1+eps))` for the worst stable `W` (the `m`
frequencies with largest eigenvalue of `F`, all `m`) and for the running span of the greedy
choice; the spread inequality on the running span. All hold. The last row shows the failure
mode: (H2) fails by a factor 2 and the span is exactly half. The constants `5/2` and `16` of the
greedy count are far from attained in this model (3-8 translates against bounds 23-84): the
count in Theorem B is not sharp, the share is. In the first three rows `eps` is `≈ 1/s·(1 - s/d0)`
(the variance of the diagonal of a random projection), so `eps` is reached and 2.2 is an
equality when `pr0 B` is an isometry: `‖F - c pr0‖² = eps_2·s²/d0`.

## 7. Open items

* OPEN. A direct proof that the open-cell term has `ℓ²` mass `<= (1+o(1))·#Ḡ d_S²/d_T` from
  equidistribution of integral points on `{Z(γ) = Z}` with a rate uniform in the rank (3.5),
  replacing MainTerm + Frames. No route found.
* OPEN. Whether (H2) is needed: Theorem B needs only spread, which is implied by a one-sided
  bound `tr(pr_W F) <= (α + o(1))·s` for all `W ⊂ T0` (an operator-norm upper frame bound
  `F <= (1+o(1)) c` on `T0` would do, and is neither implied by nor implies (H2)). An
  operator-norm bound is a large sieve inequality proper (3.3); it is not proved in grh-lean and
  no proof is known.
* OPEN. The classical counterpart, if any, of the two-frame forms `I_j(p,q)` (4.5).
* Not done in this pass: the Lean proofs (as opposed to statements) of the declarations marked
  "reader's edition"; the unit readings G019-G034 were used through `units.json` and p05/p06,
  not re-read one by one.

## 8. Most promising statement

Theorem 2.2 with 2.6: **the `Ḡ`-orbit of the Bessel-Poincare map is a tight frame for the target
up to relative Hilbert-Schmidt error `sqrt(19)/b²`, and this is equivalent to the agreement,
within `1+O(b^{-4})`, of two counts: the `ℓ²` mass of the geometric side of the Bessel relative
trace formula, at most `(1+9b^{-4})·d_S²/(deg·mass)` (Siegel's formula and Poisson summation),
and its Cauchy-Schwarz minimum `#Ḡ·d_S²/d_T`, where `d_T <= #Ḡ·deg·mass` (formal degree times
mass).** It reorganises all 59,251 lines of `New/Spanning` under
one inequality with no slack, and it identifies the objects (Gan-Gross-Prasad Bessel pair,
Petersson formula, moment-map stationary point, divided-difference frame) in terms a number
theorist can check against the literature. It does not shorten any proof.

## References

Verified by search in this pass (title, authors, venue): Nelson-Venkatesh, Acta Math. 226 (2021)
1-209, arXiv:1805.07750; Assing-Blomer, Duke Math. J. 173 (2024) 1359-1426, arXiv:2204.08868;
Assing-Blomer-Nelson, arXiv:2404.05561; Blomer, "Density theorems for GL(n)", arXiv:1906.07459;
Beuzart-Plessis-Chaudouard, "The global Gan-Gross-Prasad conjecture for unitary groups II: from
Eisenstein series to Bessel periods", Forum Math. Pi (2025); Y. Liu, "Relative trace formulae
toward Bessel and Fourier-Jacobi periods of unitary groups", arXiv:1012.4538;
Zyczkowski-Sommers, "Truncations of random unitary matrices", arXiv:chao-dyn/9910032.

From memory, not verified in this pass: Deshouillers-Iwaniec (1982); Duke-Friedlander-Iwaniec
(1994); Sarnak-Xue (1991); Gan-Hanke-Yu (2001); Siegel (1935), Braun (1941); W. Schmidt (1968),
Thunder (1993); Hua (1958); Casazza-Kutyniok (2004), Sun (2006), Vale-Waldron (2005);
Ichino-Ikeda (2010), N. Harris (2014); Beuzart-Plessis-Liu-Zhang-Zhu (2021); H. He (2017);
Flensted-Jensen (1980). The contents attributed to all references are from memory.
