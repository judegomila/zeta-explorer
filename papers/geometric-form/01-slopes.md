# 01-slopes: the combination of Theorems A, B, C as one degree inequality

> **Correction (3 December 2026).** This is a working note that precedes the refereed manuscript. It still carries
> claims that the internal check withdrew: (1) the sign of the prime-sum identity: Section 6 and the paragraph
> "Where it is an identity" write `m rem = Arch - h_main - 2 deg Dv`; the correct identity is
> `m rem = 2 deg Dv - (Arch - h_main)` (referee item S1; the note's own check (D4) has the right sign), and
> `Arch - h_main` is not an archimedean constant; (2) verdict (b) and Section 3.4, "`star_inequality` is the equal-rank
> case of Bost's slope inequality": withdrawn; what is proved is a degree identity for an isomorphism, under the
> descent hypothesis, and the relation to Bost's inequality is an analogy (S2); (3) the obstruction on maximal slopes
> (Section 3.5) is a theorem for abstract twisted lattices only and open for the target lattice (S5); (4) the defect
> formula is for the lattice of one twist, not for the inequality of grh-lean as stated (M1).
> The internal check (`REFEREE.md`) did not read or correct this note; where it differs from the manuscript
> (`tex/main.tex`, `Geometric_Form_Of_The_Argument.pdf`), the manuscript holds. `short-proof/tex/...` is the folder
> `papers/short-proof/tex/` of this repository; `memcap.sh` is a memory-cap wrapper that is not part of this folder.
> The text below the line is as written on 2 December 2026, apart from the path and reference edits recorded in
> `papers/RELEASE_NOTES_V3.md`.

---

Date 2026-12-02. Line 1 of the study "the crux of the geometric compression". Nothing outside the folder of this study was edited; nothing was committed.

This file does not say that the Riemann Hypothesis is proved. grh-lean (commit 72fead10) passed machine checks; no human referee report has been published. "IMPORT: name" means that grh-lean contains a declaration of that name and that its statement was compared here with the Lean file named beside it. The Lean sources were read as text; nothing of grh-lean was built or run.

Labels (binding): THEOREM (proved here, or exact reference), IDENTITY (verified numerically, digits or "exact" stated), IMPORT, ANALOGY (with the place where it breaks), OPEN, REFUTED.

Sources read. Reader's edition `short-proof/tex/p01.tex` (subsections on colength, heights, twisted lattices; prime sums; target lattice, Theorems A, B; main inequality), `p07.tex` (first subsection: regular families, auxiliary forms, Theorem C and its derivation). Lean: `New/Reduction/Lattices/{Heights,TwistedLattice}.lean` (definitions, `covolume_add_index_nonneg`), `New/Reduction/MainInequality.lean` (whole file), `New/Reduction/PrimeSums.lean`, `New/Reduction/Data/AdmissibleData.lean` (definitions of `primeSum`, `jetSize`, `directionAmount`), `New/UpperBound/Size/{ShortColumns,ArchimedeanSize,Estimates}.lean` (definitions of `localPrimeSum`, `gain`, `IsShort`; statements of `two_mul_sum_gain_mul_log`, `mainAmount_sub_add_two_mul_sum_gain`, `weylNormSq_compositeLift_le`, `primeSum_eq_sum_localPrimeSum`), `New/OneLift/LiftVolumeHeight.lean` (statement of `heightLe_liftDeterminant_ratio`). Owner's side: `geometric-v2/notes/SUB_LADDER_SCOPE.md` and its script. Not opened: the proofs of Theorems A, B and of the inputs of Theorem C (parts P2 to P10).

Scripts (all under `scripts/`, run through `memcap.sh 8`, logs alongside):
`slope_toy.py` (exact rational arithmetic; 13 checks), `degree_of_divisor.py` (exact coefficients and mpmath 40 digits; 13 checks), `count_reach.py` (line counts).

## 0. Result

| # | objective | label | verdict |
|---|---|---|---|
| a | Dictionary: twisted lattice, index, covolume, height as a hermitian bundle with Arakelov degree | THEOREM under a stated descent hypothesis (D); the frame-free form is IMPORT | Section 2. `(c, delta)` with `CovolumeLe y c`, `IndexLe y delta` certifies a sub-lattice of rank `n` and normalised degree `>= -(c + 2 delta)/2`. `HeightLe` bounds a sum of local logarithms over the finite places. Hypothesis (D) is not checked in the Lean, which is written so as not to need it |
| b | `star_inequality` is an instance of Bost's slope inequality | THEOREM for the equal-rank (determinant) case; REFUTED for the filtered form with `mu_max` | Section 3, 4. The combination is `0 <= deg(F^theta) + h(det phi)` for `phi = (y, z) : O^D -> F^theta`, with `deg(F^theta) <= (1/2) h_fin(Z(1)/Z(theta))`. A filtered version is obstructed: the two hermitian forms are compared only on the top exterior power (3.5) |
| b' | exact defect of `covolume_add_index_nonneg` | THEOREM (K = Q) + IDENTITY (exact, 8 toy lattices) | `c + 2 delta + b_volume = sum_p (2 len_p(F_p/(F_p cap Y_p)) + v_p disc(F_p, H_{theta_p})) log p` (3.3) |
| c | Stepanov parallel as a table | ANALOGY with 2 exact rows | Section 7. Exact: the divisor of guaranteed vanishing and its degree. Breaks: no auxiliary function is selected by a dimension count; the comparison is with `deg F`, not with `0` |
| d | prime sum = arithmetic degree of a divisor | THEOREM (IMPORT `two_mul_sum_gain_mul_log`) + IDENTITY (exact) | Section 6. `sum_n Lambda(n)(1 - chi(n))(y/n - kappa)_+ = 2 deg(sum_p s_p [p])`; the factor 2 is the squared norm |
| e | one-page proof of the main inequality from A, B, C; reason for the cancellation | THEOREM (conditional on the bundle forms of A, B, C) | Section 4, 5 |

Lean affected (Section 8): restated in bundle language: 7 files, 2,006 lines, 110 declarations (1.04% of `src/New`). Proved in bundle language here: 12 declarations, 353 lines (0.18%). Lines of Lean saved: 0 (Mathlib has no Arakelov degree; the Lean proof of the combination is already 75 lines). The proofs of A, B and of the inputs of C are not touched.

The statement to keep (Section 5): the main inequality is Hadamard's inequality for the height of one subspace. The image `Theta(V)` of the target forms under the chain of `m` theta lifts is a subspace of the hermitian lattice of integral forms on `Y_m`; Theorem C bounds its height from below by `D h_main / 2`; Theorems A and B exhibit `(1 - 4/b^2) D` independent integral vectors in it of logarithmic length `(h_main - m rem)/2`.

## 1. The objects of grh-lean (IMPORT)

Places. An archimedean "place" is a ring automorphism `sigma` of `C` (not assumed continuous). A finite "place" is `iota = (l, C ≅ Qbar_l)` (`PrimePadicIso`), with valuation ring `O_iota` in `C`; `iotabar` is `iota` composed with complex conjugation.

IMPORT `HeightLe` (`Heights.lean`, lines 41-49). A family `(y_iota)` of complex numbers has height at most `c` if there are `H != 0`, `alpha`, `h : N -> R_{>=0}` with `|sigma H| <= e^alpha` for all `sigma`, `|iota(H y_iota)| <= l^{h(l)}` for all `iota | l`, and `alpha + sum_{l in T} h(l) log l <= c` for every finite set `T` of primes.

IMPORT `TwistedLattice` (`TwistedLattice.lean`, lines 109-134). A complex vector space `V`, a set `T` of twists with an element `1`, for each `xi` an inner product space `Space(xi)` and a linear map `Theta_xi : V -> Space(xi)`, a relation "`xi` allowed at `l`", for each `(xi, iota)` an `O_iota`-submodule `lattice(xi, iota)` of `Space(xi)`, with `|iota <phi, phi'>| <= 1` for `phi in lattice(xi, iotabar)`, `phi' in lattice(xi, iota)`, `xi` allowed at `l`; coordinates on `Space(1)` in which the inner product has a rational positive definite matrix `G`.

IMPORT `integralVectors`, `IndexLe`, `CovolumeLe`, `volume` (same file, lines 146, 159, 275, 353).
- `V_iota = {v : Theta_xi v in lattice(xi, iota) for every xi allowed at l}`.
- `IndexLe y delta`: there is `e >= 0` with `sum_{l in U} e(l) log l <= delta` for all finite `U`, and for every `iota | l` a matrix `u` over `O_iota` with `u y` in `V_iota` and `|iota det u| >= l^{-e(l)}`.
- `CovolumeLe y c`: `|det(conj(sigma Theta_1 y_i) G sigma Theta_1 y_k)| <= e^c` for every `sigma`.
- `Z(xi) = normDet(Theta_xi)^2`; for `Space(xi)` of finite dimension `Z(xi) = det(Theta_xi^* Theta_xi)`.

IMPORT `TwistedLattice.covolume_add_index_nonneg` (lines 477-488). `V` of dimension `n + n'`, all `Theta_xi` injective, `y_1..y_n, z_1..z_n'` a basis, `theta_iota` allowed at the prime of `iota`, `y` of covolume at most `c` and index at most `delta`, `gamma(xi) != 0` with `gamma(xi) Theta_xi z_i in lattice(xi, iota)` for `xi` allowed, `normSqAt(z_i, sigma) <= e^{b_short}`, `HeightLe b_denom (|gamma(theta_iota)|^{-2})`, `HeightLe b_volume (Z(1)/Z(theta_iota))`. Then `0 <= c + 2 delta + n'(b_short + b_denom) + b_volume`.

IMPORT `star_inequality` (`MainInequality.lean`, line 84): `m rem <= f a (log b)^5`. Its proof (75 lines) uses `enough_forms` (B), `span_short_integralRamified_eq_top` (A(a)), `indexLe_normalizedPoincare` (A(b)), `covolumeLe_of_normSqAt_le` (Hadamard), `integral_forms_long` (C), `mainAmount_nonneg`.

The head note of `Heights.lean` refers to Gaudron's paper on slopes of adelic vector bundles, and the head note of `MainInequality.lean` to Bombieri's exposition of Stepanov's method. The Lean text contains no Arakelov degree, no slope and no statement of a slope inequality; the sections below supply them.

## 2. Dictionary

### 2.1 What `HeightLe` bounds (THEOREM)

Let `z != 0` be algebraic with conjugates `z_1..z_r`. If the constant family `z` has height at most `c`, then

    -c <= (1/r) sum_j log|z_j|     (and so -c <= max_j log|z_j|, which is IMPORT HeightLe.neg_le_of_norm_map_le).

Proof. Take `H, alpha, h`. As in the Lean proof of `nonneg_of_one`, `H` is algebraic. Let `L = Q(H, z)`, `r' = [L:Q]`. Every embedding of `L` into `C` or `Qbar_l` extends to a `sigma` or an `iota`, so `log|Nm_{L/Q} H| <= r' alpha` and `log|Nm_{L/Q}(H z)|_l <= r' h(l) log l`. The product formula for the rational number `Nm(Hz) = Nm(H) Nm(z)` gives `log|Nm z| = -sum_l log|Nm(Hz)|_l - log|Nm H| >= -r'(sum_l h(l) log l + alpha) >= -r' c`. QED.

For a family that depends on `iota` only through the prime `P` of a number field `K` below `iota`, with values `y_P in K` and `H in K`, the same computation gives, with `n_P` the local degree and `|.|_P` extending `|.|_l`,

    (1/[K:Q]) sum_P n_P log|y_P|_P <= c        (sum over any finite set of primes containing the support of H).

So `HeightLe c y` is an upper bound for the normalised sum of local logarithms over the finite places; write `h_fin(y)` for this sum. Over `K = Q` and `H in Q` the least `c` is exactly `h_fin(y) = -sum_l v_l(y_l) log l` (take `H = prod l^{-v_l(y_l)}`).

### 2.2 The hermitian data on `V` (THEOREM, from the definitions and IMPORT `det_gram_comp`, `map_inner_lift_one`)

Let `L` be a twisted lattice on `V`, `dim V = D`, all `Theta_xi` injective, and `theta` a family of twists with `theta_iota` allowed at the prime of `iota`.
- Hermitian forms: `H_xi(v, w) = <Theta_xi v, Theta_xi w>` on `V`, one for each twist.
- Archimedean structure: at `sigma`, the form `(v, w) -> sigma H_1(v, w)`, computed in coordinates by the rational matrix `G`.
- Finite structure: `F_iota = V_iota` (all allowed twists) and `F^theta_iota = Theta_{theta_iota}^{-1} lattice(theta_iota, iota)` (one twist). `F_iota` is contained in `F^theta_iota`.
- Integrality: `H_{theta_iota}` has `iota`-integral values on `F^theta_{iotabar} x F^theta_iota` (field `norm_inner_le_one`).
- Comparison of the forms: for every basis `w` of `V`, `det H_xi(w_i, w_k) = Z(xi) det<w_i, w_k>`; so `det H_1(w)/det H_xi(w) = Z(1)/Z(xi)` does not depend on `w`. The forms are compared on the line `det V` only.

### 2.3 Descent hypothesis and the bundle (THEOREM under (D))

(D) There are a number field `K` in `C`, Galois over `Q` and stable under complex conjugation, and a `K`-form `V_K` of `V`, such that: `Theta_1(V_K)` has coordinates in `K`; `theta_iota` depends only on the prime `P` of `K` below `iota`; `F^theta_iota = F^theta_P ⊗ O_iota` and `F_iota = F_P ⊗ O_iota` for `O_{K,P}`-lattices in `V_K`, equal to a fixed `O_K`-lattice for almost all `P`; the numbers `Z(1)/Z(theta_P)` lie in `K`.

(D) is not a statement of grh-lean and was not checked for the target lattice. The Lean avoids it by design: all bounds are suprema over `sigma` and `iota`, and algebraicity is derived where needed (`isAlgebraic_of_norm_complexToCp_le`). For the target lattice (algebraic forms on a definite unitary group, integrality defined by values) a descent is expected; OPEN as a formal statement.

Under (D), `Fbar^theta = (F^theta, (sigma H_1)_sigma)` and `Fbar = (F, (sigma H_1)_sigma)` are hermitian vector bundles over `Spec O_K` of rank `D`, and the inclusion `Fbar -> Fbar^theta` has norm at most 1 at every place. Write `deg_n = deg/[K:Q]` for the normalised Arakelov degree: for a `K`-basis `w` of `V_K`,

    deg_n(Fbar^theta) = -(1/[K:Q]) ( (1/2) sum_sigma log det(sigma H_1(w)) - sum_P log [F^theta_P : W_P] ),   W = O_K-span of w,

with `[ : ]` the generalised index (a positive rational number, multiplicative).

Proposition 2.3 (dictionary). Assume (D), and let `y_1..y_n in V_K` be linearly independent, `Y` their `O_K`-span.
1. If `CovolumeLe y c`, then `deg_n(Ybar) = -(1/(2[K:Q])) sum_sigma log det(sigma H_1(y)) >= -c/2` (metrics induced by `H_1`; `Y` is free on `y`).
2. If `IndexLe y delta`, then `(1/[K:Q]) log #(Y/(Y cap F)) <= delta`.
3. Hence `deg_n(Ybar cap F) >= -(c + 2 delta)/2`: the pair `(c, delta)` certifies a sub-lattice of `F` of rank `n` and normalised degree at least `-(c + 2 delta)/2`.
4. If `HeightLe b (Z(1)/Z(theta_iota))`, then `h_fin(Z(1)/Z(theta)) <= b` (2.1).

Proof. (1) Definition of the degree of a free hermitian module and `sup >= mean`. (2) At `P | l` let `u` be the matrix of the index at some `iota` above `P`. Over the valuation ring `O_iota`, flat over `O_{K,P}`, the module `(Y/(Y cap F)) ⊗ O_iota` is a quotient of `O_iota^n / u^T O_iota^n`-type, of normalised length at most `v_iota(det u) <= e(l)` (elementary divisors; this is IMPORT `ColengthDvd.relLength_le` in the discrete case). So `log #(Y/(Y cap F))_P <= n_P e(l) log l`, and `sum_{P | l} n_P = [K:Q]`. (3) `deg(Y cap F) = deg(Y) - log #(Y/(Y cap F))`. (4) is 2.1. QED.

Summary of the dictionary.

| grh-lean | hermitian bundle over `Spec O_K` (under (D)) |
|---|---|
| twisted lattice `L`, family `theta` | bundles `Fbar ⊂ Fbar^theta` on `V_K`; metric `H_1` at infinity; at `P` the lattice read through the twist `theta_P` |
| `CovolumeLe y c` | `-2 deg_n` of the free module on `y`, archimedean part, is at most `c` |
| `IndexLe y delta` | normalised `log` of the index of `Y cap F` in `Y` is at most `delta` |
| `c + 2 delta` | upper bound for `-2 deg_n(Ybar cap F)` |
| `HeightLe b (y_iota)` | `h_fin(y) <= b` |
| `Z(1)/Z(theta_iota)` | ratio of the two metrics `det H_1`, `det H_{theta_P}` on the line `det V` |
| `covolume_add_index_nonneg` | `0 <= deg_n(Fbar^theta) + h(det phi)`, with `2 deg_n(Fbar^theta) <= h_fin(Z(1)/Z(theta))` (Section 3) |
| "a twist for each prime" | the finite part of the metric on `det F^theta` is a family of local metrics, one twist for each prime; the archimedean part uses the twist 1 |

## 3. The slope inequality and the three statements

### 3.1 Bost's inequality (reference)

For hermitian vector bundles `E`, `F` over `Spec O_K` and a nonzero `K`-linear `phi : E_K -> F_K`, the height is `h(phi) = sum_P log||phi||_P + sum_sigma log||phi||_sigma` (operator norms). Statements read in the seminar notes cited in Section 10 (Definition 1.10, Proposition 1.12, Theorem 1.13, Theorem 2.1 there):
- line bundles: `deg E - deg F = h(phi)`;
- `phi` injective: `mu(E) <= mu_max(F) + h(phi)`; the proof passes through `deg E - deg F' <= rk(E) h(phi)` for `F'` the saturation of the image, obtained from `Lambda^r phi`;
- filtered form: `F_K` filtered with graded pieces the generic fibres of hermitian bundles `G^i`, `E^i = phi^{-1}(F^i) cap E`: `deg E <= sum_i rk(E^i/E^{i+1}) (mu_max(G^i) + h(phi_i))`.
- dual form: `phi` surjective gives `mu_min(F) >= mu_min(E) - h(phi)`.

The original sources are Bost 1996 and Bost 2001, Section 4.1 (from memory; statements not opened in the originals).

The case used below is the first one applied to determinants. For `phi : E_K -> F_K` bijective, `rk = D`:

    (S)    deg E = deg F + h(det phi),     h(det phi) = sum_v log||Lambda^D phi||_v <= D h(phi).

THEOREM (definition of the Arakelov degree of `det F` through the nonzero section `det phi`, and the product formula).

### 3.2 The degree of `F^theta` (THEOREM under (D))

    (C1)   2 deg_n(Fbar^theta) = h_fin(Z(1)/Z(theta)) - (1/[K:Q]) sum_P log #( O_P / disc(F^theta_P, H_{theta_P}) )  <=  h_fin(Z(1)/Z(theta)).

Here `disc(F^theta_P, H_{theta_P}) = det H_{theta_P}(fbar_i, f_k)` for bases `f` of `F^theta_P` and `fbar` of `F^theta_{Pbar}`; it is integral by 2.2.

Proof. Let `w` be a `K`-basis of `V_K` and `D_xi(w) = det H_xi(w_i, w_k) in K`. Product formula: `sum_sigma log|sigma D_1(w)| = -sum_P n_P log|D_1(w)|_P`. At `P`: `D_1(w) = (Z(1)/Z(theta_P)) D_{theta_P}(w)` (2.2), and `D_{theta_P}(w) = disc(F^theta_P, H_{theta_P}) det(g_Pbar)^c det(g_P)`, where `g_P` expresses `w` in the basis `f` (and `c` is conjugation). Summing over `P`, the factors `det g` give `-2 sum_P log[F^theta_P : W_P]`, since `P -> Pbar` permutes the primes. Insert in the formula for `deg_n` of 2.3. QED.

In words: the degree of the bundle of integral vectors is half the height of the ratio of determinants, less the discriminants of the twisted pairings. Equality holds if and only if `F^theta_P` is self-dual for `H_{theta_P}` at every `P`.

### 3.3 The defect of `covolume_add_index_nonneg` (THEOREM for `K = Q`; IDENTITY exact)

Let `K = Q` (so every supremum is a value), `n' = 0`, `w` a rational basis of `V`, `Y_p` its `Z_p`-span, `c = log det H_1(w)`, `delta = sum_p e_p log p` with `e_p = len(Y_p/(F^theta_p cap Y_p))` the least loss, `b_volume = h_fin(Z(1)/Z(theta))`. Then

    c + 2 delta + b_volume = sum_p ( 2 len_p(F^theta_p / (F^theta_p cap Y_p)) + v_p disc(F^theta_p, H_{theta_p}) ) log p  >= 0.

Proof. (S) for `phi : Z^D -> F^theta`, `e_i -> w_i`, gives `c/2 + sum_p (e_p - len_p) log p = -deg(Fbar^theta)`; add (C1). QED.

IDENTITY: `slope_toy.py`, checks (T1), (T2): 8 toy twisted lattices over `Q` (`D` = 3 to 6, `Space` of dimension 3 to 8, twists at 2, 3, 5, 7), both sides computed as exact rational numbers by independent routines (a `p`-adic Smith form for the lattices; determinants for the left side); equal in all 8 cases; discriminant term nonzero in 3 of them. Check (T3): the Lean inequality with completion, 5 cases with `n' = 1, 2, 3`, all sums positive (36.5 to 67.5).

So the Lean inequality with `n' = 0` is (S) + (C1), and its slack is exactly: twice the index of the integral part of the family in the full lattice, plus the discriminants.

### 3.4 Verdict on "`star_inequality` is Bost's slope inequality" (THEOREM / REFUTED in parts)

Map: `phi = (y, z) : O_K^D -> F^theta_K = V_K`, `e_i -> w_i`, with `y_1..y_n` the images of short integral source forms under normalised Poincaré maps (Theorems A, B) and `z_1..z_n'` auxiliary forms. Metrics: trivial on `O_K^D`; on `F^theta` as in 2.3. Filtration: trivial.

| term of the Lean inequality | term of (S), `0 = deg_n(Fbar^theta) + h_n(det phi)` | fits |
|---|---|---|
| `c = n (h_main - m rem + loss)` | archimedean part of `2 h(det phi)` on the `y`-block, by Hadamard | yes |
| `2 delta = 2 D delta_0` | finite part of `2 h(det phi)` on the `y`-block | yes |
| `n'(b_short + b_denom)` | both parts of `2 h(det phi)` on the `z`-block (Fischer's inequality separates the blocks) | yes |
| `b_volume = D (b + loss - h_main)` | `2 deg_n(Fbar^theta)`, bounded by (C1) | yes |
| `m rem` | archimedean size of the composite lift minus its guaranteed divisibility, inside `c` (Section 6) | yes |
| operator-norm height `h(phi)` | not usable: the bound for `||z_i||` is `exp(x_1^2 b^2)`, larger than the bound `exp(nu_0/2)` for `||y_i||` (`h_main <= 25 m k f b log b` by IMPORT `directionAmount_mem_Icc`, and `x_1 >= x^{10^6}`); `D h(phi)` would lose `D x_1^2 b^2`. The determinant with Hadamard's inequality is needed | no |
| `mu_max` of graded pieces, a filtration by order of vanishing or by the `m` lifts | absent (3.5) | no |

So: `star_inequality` is the equal-rank case (S) of the slope inequality, that is, the product formula on the line `det F^theta`, with (C1) for the degree. The parts of Bost's inequality that go beyond the product formula (maximal slopes, a filtration) are not used.

The completion by `z` has a slope reading as well: the auxiliary forms span `V`, with `gamma z` integral and `||z|| <= e^{b_short/2}`; by the dual form of 3.1 applied to `O^{n'} -> F^theta/N^sat` this is `deg_n(F^theta/N^sat) >= -n'(b_short + b_denom)/2`, a lower bound for the minimal slope of `F^theta`. With `N = Y cap F`:

    -(c + 2 delta)/2 <= deg_n(Nbar) <= deg_n(Fbar^theta) - deg_n(Fbar^theta/N^sat) <= (b_volume + n'(b_short + b_denom))/2.

### 3.5 Obstruction to a filtered version (precise)

A filtered slope inequality needs `mu_max` of sub-quotients of `F^theta`, hence the degree of sub-lattices of rank `< D` in the metric `H_1`. The only relation between the archimedean form `H_1` and the forms `H_{theta_P}`, for which integrality is known, is the scalar `Z(1)/Z(theta_P)` on `det V` (2.2): `H_1` and `H_xi` are the forms of two different maps `Theta_1`, `Theta_xi`, and on a proper subspace `U` the ratio `det(H_1|U)/det(H_xi|U)` is not determined by `Z(1)/Z(xi)`. So grh-lean controls `deg F^theta` and, through spanning families, `mu_min`; it has no bound for `mu_max(F^theta)`.

Consequence (THEOREM, arithmetic of the Lean constants): Theorem B must deliver nearly full rank. Each missing dimension costs `b_short + b_denom <= 2 x_1^2 b^2 + b` against a budget of `b` per dimension, which forces `n'/D <= 4/b^2` (IMPORT `mul_completion_cost_le`). The share `1 - 4/b^2` of Theorem B is this requirement.

The `m` lifts enter multiplicatively and not as a filtration: IMPORT `exists_chainDeterminant_one_div_eq` writes `Z(1)/Z(xi)` as a product over `j = 1..m` of the ratios `Z_j(1)/Z_j(xi)` and a scalar, and IMPORT `heightLe_liftDeterminant_ratio` bounds each factor by `D (k log b beta_0 - k h_dir)`. This is `h(det(phi_m ∘ ... ∘ phi_1)) = sum_j h(det phi_j)`.

## 4. The main inequality in one page (THEOREM, conditional on the four bundle statements)

Notation: `D = dim` of the target forms, `loss = f a (log b)^4`, `nu_0 = h_main - m rem + loss`, `delta_0 = 10 log(1 + 2b^2) f a (log b)^3`. Assume (D) for the target lattice and a family `theta` as in Theorem C.

Bundle forms of the inputs.
- (A°) There is a spanning set `S` of ramified source forms such that for every `gamma` and `phi in S`: `log||Ptilde_gamma phi||_sigma <= nu_0/2` at every `sigma`, and every finite family taken from the sets `Ptilde_gamma(S)`, `gamma in G`, has index at most `#G d_ram 2 f a (log b)^3` in `F`. [IMPORT `span_short_integralRamified_eq_top`, `indexLe_normalizedPoincare`.]
- (B°) There is `G` with `#G d_ram <= 5 D log(1 + 2b^2)` and `rk sum_{gamma in G} range(Ptilde_gamma) >= (1 - 4/b^2) D`. [IMPORT `enough_forms`.]
- (C1°) `2 deg_n(Fbar^theta) <= D (b + loss - h_main)`. [(C1) and IMPORT `heightLe_chainDeterminant_one_div`.]
- (C2°) `V` is spanned by vectors `z` with `log||z||_sigma <= x_1^2 b^2` and with denominators `gamma_theta` in `F^theta` of total height at most `b/2`. [IMPORT `exists_span_isAuxiliaryForm_eq_top`, `HasSmallRatios.heightLe_inv_rpow_mul_prod_turnRatio`.]

Proof of `m rem <= f a (log b)^5`. By (A°), (B°) choose independent `y_1..y_n` in the union of the `Ptilde_gamma(S)`, `n >= (1 - 4/b^2) D`; by (C2°) complete by `z_1..z_n'` to a basis `w`. Apply (S) to `phi : O^D -> F^theta`, `e_i -> w_i`:

    -deg_n(Fbar^theta) = h_n(det phi) <= [ n nu_0/2 + n' x_1^2 b^2 ]  +  [ D delta_0 + n' b/2 ],

the first bracket by Hadamard's inequality at each `sigma`, the second by the indices (`F ⊂ F^theta`). With (C1°), after multiplication by 2:

    D (h_main - loss - b) <= n (h_main - m rem + loss) + 2 D delta_0 + n'(2 x_1^2 b^2 + b).

Since `n <= D` and `h_main >= 0` (IMPORT `mainAmount_nonneg`), `n h_main <= D h_main`: the main amount cancels. With `n'(2 x_1^2 b^2 + b) <= D b`, `b <= loss`, `D <= 2n`:

    n m rem <= D (4 loss + 2 delta_0),   m rem <= 2 (4 loss + 2 delta_0) <= f a (log b)^5.   QED.

The constants `4 loss + 2 delta_0` agree with `err` in the Lean proof. The argument is the Lean's, with `covolume_add_index_nonneg` replaced by (S) + (C1); what is gained is that the two measurements are named: `h(det phi)` (sections) and `deg F^theta` (discriminant).

Without (D) the same page is valid in the Lean's frame, with `deg_n` replaced by its certificates (2.3(3)) and (S) + (C1) by `covolume_add_index_nonneg`; that is the proof in `MainInequality.lean` and `LongForms.lean`.

## 5. Why the main amount cancels; the statement as a height of a subspace

THEOREM (definition; under (D), for a constant family `theta = xi`). `F^xi = Theta_xi^{-1}(lattice(xi))` with the metric `H_xi` is isometric to the saturated sub-lattice `Theta_xi(V_K) cap lattice(xi)` of the hermitian lattice of integral forms on `Y_m`. Its degree is minus the height of the subspace `Theta_xi(V)` in the sense of Schmidt and Bost: `h(Theta_xi V) = -deg_n(Fbar^xi)`.

For the family `theta` of grh-lean the height is hybrid: the archimedean part is read through `Theta_1`, the `l`-adic part through `Theta_{theta_l}`; the two are joined on `det V` by `Z(1)/Z(theta_l)`. Call it `h_theta(Theta V) = -deg_n(Fbar^theta)`.

In these terms:
- Theorem C: `2 h_theta(Theta V) >= D (h_main - loss - b)`. The height of the image of the chain of lifts is bounded below by the height of a ratio of determinants, which grh-lean computes from quotients of `L`-values and from the jets of theta functions (`h_dir = sum_tau (s_inf(kappa_tau) - s_fin(kappa_tau, tau))` for each of the `m k` columns).
- Theorems A, B: `Theta V` contains `n >= (1 - 4/b^2) D` independent integral vectors with `2 log||.|| <= h_main - m rem + loss`.
- Hadamard (the elementary direction of Minkowski's second theorem): `h(W) <= sum_i log||w_i||` for independent integral vectors of `W`, up to the completion.

So `m rem <= err` says: the lifts of Poincaré series cannot be shorter than the height of the subspace they span.

Why the same number `h_main` appears on both sides. IMPORT `mainAmount_sub_add_two_mul_sum_gain`: `h_main - m rem = Arch - Fin`, with `Arch = m #Phi_a s_main + m k sum_tau s_inf(kappa_tau)` and `Fin = 2 sum_p gain(p) log p`. The size bound of Theorem A is `Arch` (IMPORT `weylNormSq_compositeLift_le`), its divisibility is `Fin/2` (IMPORT `exists_err_gaugeLe_compositeLift`), and `Arch - Fin = m k sum_tau (s_inf(kappa_tau) - s_fin(kappa_tau, tau)) - m sum_{Phi_a} (s_fin(a, tau) - s_main)`. The first sum is `h_main`: size minus divisibility of the jets of order `kappa_tau`, the same jets whose attained valuation gives `-k h_dir` in each factor `Z_j(1)/Z_j(theta)` of Theorem C. The second sum is `m rem`: the rows of length `a` at the `a`-places, which occur in the sections (A) and whose expected value `s_main` is what the determinant side (C) contains. This agrees with the record in an earlier working note of the author (not published) ("the same jets' height read on the kernel side and on the L-value side").

OPEN. A proof that `2 h_theta(Theta V) = D h_main + O(D loss)` by one computation (a formula for the height of the image of a theta lift, of the type "height of a subspace = logarithm of a ratio of special values"). In grh-lean the lower bound is Theorem C and the upper bound follows from A, B up to `m rem`; the two computations are separate (parts P2 to P4 and P7 to P10). Such a formula would not remove Theorem A: the term `m rem` exists only on the side of the sections.

## 6. The prime sum as an arithmetic degree (THEOREM from IMPORT; IDENTITY exact)

Definitions (IMPORT, `ShortColumns.lean` lines 72-83, `PrimeNotation.lean`): `s_p(y, sigma) = eps_p sum_{e in I_p, e > 0} (y/p^e - kappa((-p^e) sigma))_+`, `eps_p = 1/2` for `p = d` and `1` otherwise, `I_p` = all `e` for `p = d`, odd `e` for inert `p`, empty for split `p`; `gain(p) = m (sum_{tau in Phi_a} s_p(a, tau) + k sum_sigma s_p(kappa_sigma, sigma))`.

Define the arithmetic divisor on `Spec Z` with rational coefficients

    Dv = sum_{p < x_1, chi_K(p) != 1} gain(p) [p],      deg Dv = sum_p gain(p) log p.

1. THEOREM (IMPORT `primeSum_eq_sum_localPrimeSum`). `s_fin(y, sigma) = sum_nu Lambda(nu)(1 - chi_K(nu))(y/nu - kappa((-nu) sigma))_+ = 2 sum_p s_p(y, sigma) log p`. For a constant partner weight this is the owner's ramp sum: `sum_n Lambda(n)(1 - chi(n))(y/n - kappa)_+ = 2 deg(sum_p s_p [p])`. The coefficient `s_p` of `[p]` is the single-prime sub-ladder of `geometric-v2` (`sections/05c-subladder.tex`), exactly.
2. THEOREM (IMPORT `two_mul_sum_gain_mul_log`). `2 deg Dv = m sum_{tau in Phi_a} s_fin(a, tau) + m k sum_sigma s_fin(kappa_sigma, sigma)`.
3. The factor 2: the prime sums measure squared norms. `Lambda(n)(1 - chi_K(n))` equals `2 eps_p log p` on the rungs `e in I_p`, and `Gram = <P phi, P phi>` is divisible by `p^{2 gain(p)}` when `P phi` is divisible by `p^{gain(p)}`.
4. THEOREM (IMPORT `exists_colengthDvd_gaugeLe_divisibilityError`, `log_invGainFactor_le`; reader's edition Lemma on `c_B`). On a submodule of bounded colength the composite lift is divisible by `l^{gain(l) - err(l)}`; `c_B = prod_l l^{-floor(gain(l) - err(l))}`. In bundle terms the unnormalised Poincaré map is a morphism `Sbar -> Fbar(-Dv)` up to the errors, with archimedean norm `e^{Arch/2}`; the normalised map `Ptilde = c_B P : Sbar -> Fbar` has

        h(Ptilde) <= Arch/2 - deg Dv + errors = (h_main - m rem)/2 + errors.

   So `m rem` is, up to sign and the constant `Arch - h_main`, twice the degree of a divisor: `m rem = Arch - h_main - 2 deg Dv` (IMPORT `mainAmount_sub_add_two_mul_sum_gain`).

IDENTITY (`degree_of_divisor.py`). Each side of items 1, 2 is a `Q`-linear combination of the numbers `log p`; the coefficients were compared as exact fractions.
- (D1) item 1 on three toy systems of places (`d` = 7, 23, 31; `f` = 8, 32, 16), 5 pairs `(y, sigma)` each: equal.
- (D2) item 2 on the same systems: equal. Example `d = 7`: `Dv = (3460/9)[3] + 318[5] + (495/7)[7] + (810/13)[13] + (630/19)[19] + (270/31)[31]`, `2 deg Dv = 2718.233375`.
- (D3) one rail, constant `kappa`: `(d, y, kappa)` = (7, 3000, 30), (23, 20000, 7), (31, 517, 517), (7, 100000, 1): equal (15, 213, 0, 4814 primes; values 9152.41666649, 119287.239492, 0, 995145.073284).
- (D4) item 4, `h_main - m rem = Arch - 2 deg Dv`: differences 0, 7.5e-37, 7.5e-37 at `Arch` = 36579.69215, 46920.52165, 51323.52145.

Limits. `Dv` is the divisor of guaranteed vanishing, used for the normalisation; it is a lower bound for the true divisor of the lift, on a submodule of bounded colength. That the bound is attained is proved in grh-lean for the column part only (IMPORT `exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`, used in Theorem C). The local decomposition of the full height along primes was refuted earlier (`SUB_LADDER_SCOPE.md`, item 5); the statement here concerns `Fin` only.

## 7. Stepanov's method: the table (ANALOGY; exact rows marked)

Stepanov-Bombieri, from memory of Bombieri's exposition: `C` over `F_q`, `q = p^{2a}`, a rational point `P`, `L_m = L(mP)`; a nonzero `f = sum_i x_i^{p^mu} s_i^q` with `x_i in L_l`, `(s_i)` a basis of `L_m`, such that `sum_i x_i^{p^mu} s_i = 0`, exists when `dim L_l dim L_m > dim L_{l p^mu + m}`. It is a `p^mu`-th power, vanishes at every rational point other than `P`, and has a pole of order at most `l p^mu + m q` at `P`; so `p^mu (N - 1) <= l p^mu + m q`.

| Stepanov-Bombieri | grh-lean | status |
|---|---|---|
| base: the curve `C`; "points": rational points `Q != P` | base: `Spec Z`; "points": the primes `p < x_1` not split in `Q(sqrt(-d))` | ANALOGY |
| the function `f` | the composite lift `P phi` of a short integral source form `phi` (`m` theta lifts) | ANALOGY |
| nonvanishing of `f`: injectivity of `L_l^{(p^mu)} ⊗ L_m -> L_l^{(p^mu)} L_m`, then a dimension count | injectivity of `Theta_xi` (IMPORT `lowerChainAtLevel_injective`) and spanning (Theorem B). No form is selected by a dimension count: a basis is used and its determinant is taken | BREAKS: slope method, no Siegel lemma |
| order of vanishing at each point: at least `p^mu`, because `s^q(Q) = s(Q)` (Frobenius) and `f` is a `p^mu`-th power | valuation at `p` at least `gain(p) - err(p)`; the source is the congruence `theta(pi_p z) = theta(z)^{q_p}(1 + pi_p H)` at primes of supersingular reduction (IMPORT `CMLattice.exists_rescale_theta_eq_pow_mul_one_add_smul`) | ANALOGY (Frobenius on both sides); the amount is IMPORT |
| total vanishing `p^mu (N - 1)`: the unknown `N` times a chosen order | `deg Dv = sum_p gain(p) log p = (m/2)(sum_{Phi_a} s_fin(a, tau) + k sum_sigma s_fin(kappa_sigma, sigma))`: a weighted count of non-split prime powers | IDENTITY (exact, Section 6) |
| degree bound: pole order `l p^mu + m q` | archimedean size: `2 log||P phi||_sigma <= Arch + errors` | IMPORT `weylNormSq_compositeLift_le` |
| zeros at most poles: the degree of a principal divisor is 0 | (S): `h(det phi) = -deg(F^theta)`. The comparison is with the degree of a bundle, which is not 0 and has to be computed: Theorem C | BREAKS: a second theorem is needed for the right side |
| result: `N <= q + 1 + (2g + 1) sqrt q`, one-sided | `m rem <= f a (log b)^5`, one-sided: the prime sums do not exceed their expected value by more than the error | exact as inequalities of the same type |
| lower bound for `N`: a second application, to a Galois covering | not needed: the one-sided criterion (IMPORT `isPolar_primeRemainder` and the criterion of the reader's edition, Section 1.2) uses the sign of `Lambda(n)(1 - chi(n))` | BREAKS |
| optimisation: `p^mu` about `sqrt q` | `m` in `[sqrt x, 2 sqrt x]` lifts; the bound `R(x) <= C x^{-1/2 + 6 eps}` | ANALOGY |

Where it is an identity: the row "total vanishing" (Section 6, items 1, 2) and the algebraic identity `m rem = Arch - h_main - 2 deg Dv`. Everything else is a correspondence of roles.

## 8. Reach, measured (`count_reach.py`, log alongside)

`src/New`: 192,304 lines by this script (it counts the last line break of each file; `wc` gives 191,998), 9,220 declarations. `src/Lib`: 285,583 lines.

1. Restated in bundle language by Sections 2 to 5: the files `Reduction/Lattices/{Colength, Heights, TwistedLattice}`, `Reduction/IntegralTargetForms`, `Reduction/ShortAndEnough`, `Reduction/MainInequality`, `Determinant/Twist/LongForms`: 2,006 lines, 110 declarations = 1.04% of `src/New`, 0.42% of `src`.
2. Proved here in bundle language (Sections 2.1, 3.2, 3.3, 4): `HeightLe.nonneg_of_one`, `HeightLe.neg_le_of_norm_map_le`, `norm_det_mul_det_gram_le_one`, `exists_matrix_elim_mem_lattice`, `norm_pow_mul_det_gram_le`, `heightLe_pow_mul_det_gram`, `covolumeLe_of_normSqAt_le`, `CovolumeLe.sumElim`, `covolume_add_index_nonneg`, `mul_completion_cost_le`, `integral_forms_long`, `star_inequality`: 12 declarations, 353 lines = 0.18% of `src/New`. The proofs here are under (D), or for `K = Q` in 3.3; the Lean proofs need neither.
3. The vocabulary of lattices and heights (`HeightLe`, `IndexLe`, `CovolumeLe`, `ColengthDvd`, `IsOntoUpToColength`, `GaugeLe`, `normSqAt`, `relLength`, `Carries`) occurs in the statements of 117 declarations, 3,612 lines = 1.88% of `src/New` (Reduction 48, UpperBound 26, Congruences 18, OneLift 16, Determinant 9). These are the interfaces through which the three theorems speak to the combination; their bundle readings are: `span_isShort_ramifiedSourceForms_eq_top` (the source lattice is generated by small sections, a lower bound for `mu_min`), `exists_err_gaugeLe_compositeLift` with `weylNormSq_compositeLift_le` (the height of the composite lift as a morphism into `F(-Dv)`), `heightLe_liftDeterminant_ratio` (the height contributed by one lift).

Separation. "Restated geometrically": items 1 and 3, about 1% to 2% of `src/New`. "Proved more shortly": on paper, the subsection on twisted lattices, the derivation of Theorem C from its inputs and the main inequality (about five pages of the reader's edition) become Section 4 (one page) plus standard references; in Lean, nothing is shortened, since the degree and (S) would have to be added to Mathlib and the present proofs total 353 lines. The proofs of Theorem A (P2 to P4), of Theorem B (P5, P6) and of the inputs of Theorem C (P7 to P10), about 190,000 lines, are not reached by this line. Together with the 944 lines of the earlier record this line brings the restated part to about 1.5% of `src/New`.

## 9. What remains

- OPEN: (D) for the target lattice (a number field and global lattices behind `integralVectors`). Needed only to speak of degrees instead of certificates.
- OPEN: the height formula of Section 5 by one computation.
- Obstruction (3.5): a filtered slope inequality would need a comparison of `H_1` and `H_theta` on sub-quotients; grh-lean has it on `det V` only. A statement of that kind (for instance a bound for `mu_max(F^theta)`) would allow Theorem B to be weakened from nearly full rank to a positive proportion.
- Not repeated here: the intertwiner normalising factor, the twistor reach, the surface-tension reading (refuted in earlier notes).

## 10. References

- J.-B. Bost, Périodes et isogénies des variétés abéliennes sur les corps de nombres (d'après D. Masser et G. Wüstholz), Séminaire Bourbaki 795, Astérisque 237 (1996). From memory; not opened.
- J.-B. Bost, Algebraic leaves of algebraic foliations over number fields, Publ. Math. IHÉS 93 (2001), Section 4.1. From memory; a later paper (arXiv:1710.00563) cites its slope inequality as "Proposition 4.5" of its reference [4], which the search did not confirm to be this paper.
- A. Chambert-Loir, Théorèmes d'algébricité en géométrie diophantienne, Séminaire Bourbaki 886, arXiv:math/0103192. Existence verified by search; text not opened.
- Seminar notes "Slopes" (Berkeley Arakelov geometry seminar, 2025), https://math.berkeley.edu/~hhao/notes/Slopes.pdf. Opened; Definition 1.10 (height of a map), Proposition 1.12 (line bundles), Theorem 1.13 (slope inequality and its proof through `Lambda^r phi`), the dual form, Theorem 2.1 (filtered form) were read there. The heights there are not divided by `[K:Q]`.
- É. Gaudron, Pentes des fibrés vectoriels adéliques sur un corps global, Rend. Semin. Mat. Univ. Padova 119 (2008). Cited (as 2006) in the head note of `Heights.lean`; from memory.
- E. Bombieri, Counting points on curves over finite fields (d'après S. A. Stepanov), Séminaire Bourbaki 430 (1973). Cited in the head note of `MainInequality.lean`; the argument in Section 7 is from memory.
- W. M. Schmidt, On heights of algebraic subspaces and diophantine approximations, Ann. of Math. 85 (1967); E. Bombieri, J. Vaaler, On Siegel's lemma, Invent. Math. 73 (1983). From memory (height of a subspace; Hadamard and Minkowski for it).
