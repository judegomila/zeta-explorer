# Crux, line 2: Theorem A (short integral forms with divisible lifts) in geometric form

> **Correction (3 December 2026).** This is a working note that precedes the refereed manuscript. Read it with
> these corrections of the internal check: (1) the paragraph "In Arakelov terms" (Section 5) writes Theorems A1 and C
> with the Arakelov degree of a subspace; an upper bound for the certified degree does not by itself bound the
> Arakelov degree (supremum against mean over places), and the Arakelov form of the upper bound for a proper
> sub-lattice is not proved (S6); (2) the divisor of the section form is neither explicit nor effective, and the
> section form is a change of normalisation that adds no content (M2); (3) the sign of the prime-sum identity is
> `m rem = 2 deg Dv - (Arch - h_main)` (S1).
> The internal check (`REFEREE.md`) did not read or correct this note; where it differs from the manuscript
> (`tex/main.tex`, `Geometric_Form_Of_The_Argument.pdf`), the manuscript holds. `short-proof/tex/...` is the folder
> `papers/short-proof/tex/` of this repository; `memcap.sh` is a memory-cap wrapper that is not part of this folder.
> The text below the line is as written on 2 December 2026, apart from the path and reference edits recorded in
> `papers/RELEASE_NOTES_V3.md`.

---

Date 2026-12-02. Working note. Nothing was committed; nothing outside the folder of this study was written.

This file does not say that the Riemann Hypothesis is proved. "IMPORT: name" means that grh-lean @72fead10 contains a declaration of that name whose statement was compared with the text quoted here; its authors report machine checks only, and no referee report has been published.

Sources read. Reader's edition `short-proof/tex/front.tex` (introduction), `p02.tex` (in full), `p03.tex` (opening, the subsection on conjugates and sizes of jets, objects, Poincaré map, opening of the seesaw tools), `p04.tex` (seesaw identity, non-split primes, local theorem, sizes; the subsection on elementary divisors by its statements only). Lean, read as text, nothing built or run: `New/Reduction/ShortAndEnough.lean`, `New/Reduction/MainInequality.lean`, `New/Reduction/Lattices/TwistedLattice.lean`, `New/UpperBound/Objects/LiftChains.lean` (opening), `New/UpperBound/Size/ArchimedeanSize.lean` (two identities), `Lib/CM/ChowlaSelberg.lean` (docstring and statement), `Lib/CM/FormalGroup/FormalParameter.lean` (docstring and statement), `Lib/Weil/Seesaw.lean` (docstring), and the signatures of the declarations listed in section 9. Earlier notes: `geometric-v2/notes/SUB_LADDER_SCOPE.md`, `geometric-v2/MAPPING.md`. The refuted lines (intertwiner normalising factor, twistor reach, surface tension) are not used.

Labels (binding). THEOREM: proved here or exact reference. IDENTITY: checked numerically, digits stated. IMPORT: Lean name, statement compared with the Lean file. ANALOGY: with the place where it breaks. OPEN. REFUTED.

Scripts (python of `.venv-arb`, under `memcap.sh 8`, one process each): `scripts/a02_formal_group_checks.py` (exact rational arithmetic; log `a02_formal_group_checks.log.txt`), `scripts/a02_period_product_formula.py` (mpmath 30 digits, sieve to 2e7; log `a02_period_product_formula.log.txt`). All checks passed.

## 0. Result

| objective | label | verdict |
|---|---|---|
| (a) jets as a map of lattices; divisibility as "vanishing along the fibre at p" | REFUTED as worded; THEOREM (reformulation of IMPORTs) in corrected form | No section vanishes on the fibre. What is divisible is the Taylor-coefficient map in the logarithmic coordinate of the formal group. Exact form: section 2. The exponent comes from a p-adic Gaussian whose quadratic form is the hermitian form with complex conjugation replaced by Frobenius powers (IMPORT, 2.3) |
| (a') the scale `varpi` is the Lubin-Tate period | IMPORT | `CMLattice.exists_scaled_formalParam`: `varpi^(q-1) = -pi_p/b_1`. This closes the point left unchecked in `SUB_LADDER_SCOPE.md` section 2 (M2) |
| (a'') one-curve statements against the literature | IDENTITY (exact) + reference (verified) | `gamma_p = p/(p^2-1)` at inert p is the valuation of the p-adic period and the exact radius exponent of the theta function (Bannai-Kobayashi); checks K and G on the curve 49a1 |
| (b) size bound as sup norm; main amount as degree and period | THEOREM (reformulation) + IDENTITY (1e-16, 1.4e-5) | Jets are Bargmann-Fock pairings at scale `Omega^(-1/2)`; `Omega = area sqrt(d) / (pi rd_E)` for the lattice with unit discriminant. The constant in `Omega` equals the regularised sum of the p-adic defects `2 gamma_p log p`: a product formula for the period of the CM curve (section 3) |
| (c) seesaw as a commutative square; composite lift as a ladder | IMPORT (square); IDENTITY by definition (composite = ordered product of m kernel operators); ANALOGY (geodesic in a building) | Section 4. The owner's ladder has rungs at `e log p`, not at the lifts; the two meet in one exact statement: each of the m lifts contributes `gain_p/m` at each prime up to stated errors |
| (d) one statement for A(a) and A(b) | THEOREM (A(a) and A(b) imply it; the main inequality uses only it); equivalence REFUTED | Statement A1 of section 5: a covolume and index bound for one basis of the span of the Poincaré images. In Arakelov terms: an upper bound for the height of the normalised composite map together with short generators of the source |
| (e) shorter proof | precise obstruction | Only the one-curve statements have a counterpart in the literature (at most 1,534 lines, 0.8 percent of `src/New`, inert p >= 5 only). No shorter proof found for the multi-place count, the chain, the exceptional primes or the seesaw. Section 6 |

Lines of Lean affected: Theorem A occupies 47,709 lines (units G005 to G018; `New/Derivatives` 12,391 and `New/UpperBound` 35,318), 24.8 percent of `src/New` (191,998), plus about 290 lines of `New/Reduction/ShortAndEnough.lean` and 1,014 of `New/Reduction/Lattices`. Restated in standard geometric terms at the level of statements: all of them (dictionary of section 1). Reorganised by one statement: the assembly, about 1,300 lines. Proved more shortly: 0 lines in Lean; in a paper at most 1,534 lines by citation, subject to the coverage gaps of 6.1.

Most promising statement: H of section 7 (the direction amount as the height of the jet map of the theta bundle at the CM point, with the local terms of sections 2 and 3).

## 1. Dictionary (restatement; standard objects)

All items are reformulations. The Lean text works with entire functions and adelic Schwartz vectors and does not form the abelian varieties named below.

- `K = Q(sqrt(-d))`, `E = K(zeta_{q_1})`, `Phi_E` the CM type, `f = #Phi_E`. `E_0 = C / Omega_0 O_K` (IMPORT `Parameters.cmCurve`, `Parameters.cmPeriod`, `latticeModule_cmCurve`).
- For a definite space `V = Hom(I_n, I_n')` over `E`, the functions `theta_F` (`entireTheta F`, `F` in the finite part of the Weil model) are entire on `C^(Phi_E x n' x n)`. IMPORT `Space.exists_entireTheta_eq_of_isThetaFunction`: every theta function for a subgroup `conj(delta) a_0^n` is `theta_F` for some `F` in the finite part. Restated: the finite part is the space of sections of powers of the theta bundle on `A_V = E_0 tensor_{O_K} Lambda_V`, an abelian variety of dimension `f n n'` isogenous to a power of `E_0`, with `O_E` acting (Weil 1964, Mumford; from memory).
- IMPORT `Parameters.exists_isResolutionProduct_of_isTightFrame`: along a tight frame `w` of length `M` (`sum_j m_j tau(w_j) conj(tau'(w_j)) = M delta`), the product of pullbacks of one-variable theta functions of `E_0` along the forms `L_j(z) = sum_tau conj(tau(w_j)) z_tau` is `theta_F`. Restated: a tight frame is an isometric embedding of the hermitian lattice `(a_0, M h_std)` into `(O^J, diag(m_j))`; it presents the theta bundle of degree `M` on `A_V` as the pullback of a product bundle on `E_0^J`. "Tight frame" is the standard term of frame theory and applies exactly.
- Jets. `jet Q F = Q(d) F(0)`; on a monomial it is `mu! [z^mu] F`. `schurJet kappa` projects to the Weyl module of shape `kappa_tau` at each place. Restated: the component in `tensor_tau S_{kappa_tau}(Lie_tau)` of the Taylor expansion at the origin in the coordinate `z` in which the group law of `A_V` is addition. The coordinate is scaled by `sc_E` (IMPORT `Parameters.jetScale`).
- A theta kernel between definite spaces `X_j`, `X_{j+1}` is, for each pair of classes `(g, h)`, the Schur jet at the origin of a section of the theta bundle on `A_{g,h} = E_0 tensor Hom(L_g, L_h)`. A form on a definite unitary group is a function on its finite class set with values in a Weyl module (`AlgForm`; algebraic modular forms in the sense of Gross). There are no cusps and no q-expansions.
- Integrality. `IsShort`, `GaugeLe`, `integralSourceForms`: at each `iota` (a prime `l` and an isomorphism `C = Qbar_l`) a module over the valuation ring; at each ring automorphism `sigma` of `C` a hermitian norm (`weylNormSq`, `normSqAt`). Restated: an adelic vector bundle over `Qbar` in the sense of Gaudron, with all conjugates and all places above every prime. `HeightLe`, `IndexLe`, `CovolumeLe` (IMPORT, `New/Reduction/Lattices`) are bounds for heights of numbers, for local indices and for Gram determinants in this structure.

## 2. Objective (a): the jets at a non-split prime

### 2.1 One curve: the scale and the gain

IMPORT `CMLattice.exists_scaled_formalParam` (`Lib/CM/FormalGroup/FormalParameter.lean`, line 224; statement read). For a prime `p` there are `varpi` in `C_p` and an integral series `Y` with `|varpi| = p^(-rho_p)`, `T(varpi z) = varpi Y`, `Y - Y^q = z` and `Y = sum_j z^(q^j)` modulo `pi_p`. The docstring gives the construction: `T(pi_p z) = pi_p T + b_1 T^q + ...` with `b_1` a unit, and `varpi^(q-1) = -pi_p / b_1`; it cites Lubin and Tate. So `rho_p = eps_p/(q_p - 1)` is the valuation of a nonzero `pi_p`-torsion point of the formal group in the parameter `T`, and `varpi` is the Lubin-Tate period: the scale at which the logarithmic coordinate `z` and the integral parameter `T` become comparable. This was recorded as "not checked" in `SUB_LADDER_SCOPE.md`; it is now checked.

THEOREM (elementary; `gamma_p = 1/(p-1) - rho_p`, IMPORT `gammaPrime`). For `G` integral in `T`: `v_p(n! [z^n] G) >= gamma_p n - s_p(n)/(p-1)`, `s_p` the digit sum. Proof: `G(varpi z)` is integral, so `v([z^n] G) >= -rho_p n`; Legendre gives `v(n!) = (n - s_p(n))/(p-1)`.

IMPORT `CMLattice.katz_divisibility_limit` (`New/Derivatives/Sharpness/OneCurve.lean`, line 330): for every `n` some integral `G` has `|n! [z^n] G| >= p^(-gamma_p n)`. Together: `c_n = sup_G |n! [z^n] G|` has `gamma_p n - s_p(n)/(p-1) <= v(c_n) <= gamma_p n`.

IDENTITY (exact, check K). Curve 49a1 (`y^2 + xy = x^3 - x^2 - 2x - 1`, CM by the integers of `Q(sqrt(-7))`), parameter `y - y(T)` translated by the rational 2-torsion point `T = (2, -1)`, as in the Lean definition `translatedY`. For `n <= 90` and `p = 3, 5, 13` (inert; `gamma_p = 3/8, 5/24, 13/168`) and `p = 11, 23` (split; `gamma_p = 0`): both inequalities hold in all 450 cases; the largest value of `gamma_p n - v(c_n)` is 1.000, 1.000, 0.964, 0, 0.

Reference (verified in the source text). Bannai and Kobayashi, "Algebraic theta functions and p-adic interpolation of Eisenstein-Kronecker numbers" (arXiv math/0610163), section 4: for a CM curve over `Q` and a supersingular prime "the slope `p/(p^2-1)` is the valuation of the p-adic period of E", and they announce for `p >= 5` that the radius of convergence of the theta function is exactly `p^(-p/(p^2-1))`. This is `gamma_p` at an inert prime. They cite Katz, "Divisibilities, congruences and Cartier duality", J. Fac. Sci. Univ. Tokyo 28, 667-678, for one-variable divisibility; the Lean lemma carries Katz's name. The content of Katz's paper was not read here (from memory: divisibility of `D^n f` for the invariant derivation `D` of a formal group of height `h`, with rate `1/(p-1) - 1/(p^h - 1)`).

So `gamma_p` is a standard invariant: THEOREM (the three displayed facts) plus reference. In words a number theorist would accept: at a prime where `E_0` has supersingular reduction, the lattice of invariant differential operators and the lattice dual to integral functions on the formal group differ by `p^(gamma_p n)` in degree `n`; at an ordinary prime they agree (`gamma_p = 0`, IMPORT `Data.gain_eq_zero` for the consequence).

### 2.2 One curve: the theta function is a p-adic Gaussian

IMPORT `CMLattice.exists_exponent_tsum` (`New/Derivatives/FormalGroup/Exponent.lean`): for `chi_K(p) != 1` there are `varpi`, integral `W`, `Xi` and `lambda` with `theta(varpi z) = W exp(c_varpi Xi)`, `c_varpi = varpi^(p+1)/p`, `Xi = sum_{e in I_p°, j} lambda_{e,j} (z^(p^e) z)^(p^j)` modulo `pi_p`, and `lambda_{e,0}` a unit for `p` inert and `e` odd. Here `|c_varpi pi_p| = p^(-1/(p-1))` and `|c_varpi| > 1` for inert `p > 2`: the exponential is not integral.

IDENTITY (exact, check G). On 49a1 with `g = -log theta`, `g'' = wp(z + T) + const`, `c_n = [z^n] g`: for `p = 3` and all `n = 4 mod 8`, `n <= 124`, and `p = 5`, `n = 6 mod 24`, `n <= 126`, and `p = 13`, `n = 14`, the number `e_n = v_p(c_n) + (n - p - 1)/(p^2 - 1) + 1` is `0` exactly at `n = p^j (p^e + 1)` with `e` odd (`p = 3`: 4, 12, 28, 36, 84, 108; `p = 5`: 6, 30, 126; `p = 13`: 14) and is at least `1` at the other 13 values of `n`. This is the normal form with unit `lambda_{e,0}`, read on the coefficients of `log theta`. The unit coefficient `[z^(p-1)] wp(z + T)` has valuation 0 at `p = 3, 5, 13` (IMPORT `norm_coeff_taylorVia_translatedX_eq_one`).

Reformulation. In the coordinate `varpi z` the theta function is an integral series times `exp(c_varpi Xi)`: a Gaussian whose quadratic form is `z^(p^e) z`, `e` in `I_p°`. The complex theta function is a bounded function times `exp((pi/2) H(z, z))`, `H(z, z) = z conj(z)` up to the area. Section 2.3 shows that the two exponents are the same hermitian form.

### 2.3 Several places: the exponent is the hermitian form with conjugation replaced by Frobenius

Let `(u, m)` be a resolution of the identity over `E` (IMPORT `IsResolution`), `L_j(z) = sum_{(tau, a)} iota_p(conj(tau(u_{j,a}))) z_{(tau, a)}` its forms. The hermitian form of the theta product `prod_j theta(L_j)^{m_j}` at the complex place is `sum_j m_j L_j conj(L_j) = sum |z_{(tau,a)}|^2`.

IMPORT `piPrimeInt_dvd_sum_linearSeries_sub_coupling` (step 3 of the proof of `Parameters.exists_hasNormalForm`, `New/Derivatives/FormalGroup/ThetaProducts.lean`): for `e` in `I_p°`,

    sum_j m_j L_j^(p^e) L_j = Gamma_e  modulo pi_p,     Gamma_e = sum_{(tau, a)} z_{(tau,a)}^(p^e) z_{((-p^e) tau, a)}.

It rests on IMPORT `norm_conj_pow_sub_partner_le`: `iota_p(conj(tau(y)))^(p^e) = iota_p(((-p^e) tau)(y))` modulo `pi_p` for `e` in `I_p°`.

THEOREM (reformulation; the proof is the two IMPORTs). For `p` non-split in `K` and `e` in `I_p°` (odd `e` for inert `p`, every `e` for `p = d`), the map `x -> x^(p^e)` induces complex conjugation on `O_K / pi_p`. The coupling `Gamma_e` is the form obtained from the hermitian form `sum_j m_j L_j conj(L_j)` by replacing complex conjugation with `x -> x^(p^e)`. The exponent of the p-adic Gaussian of a theta product is `c_varpi sum_{e, j} lambda_{e,j} Gamma_e^(p^j)` modulo `pi_p c_varpi` (IMPORT `Parameters.exists_hasNormalForm`, with `varpi`, `lambda` independent of the rank, the resolution and the integral factor `H`).

At a split prime complex conjugation on `O_K tensor Z_p` exchanges the two factors and is not induced by a power of Frobenius; there is no coupling and `gamma_p = 0`.

Consequence, in standard terms. Directions `beta` with `sum_a (beta^(tau)_a)^(p^e) beta^((-p^e) tau)_a = 0` modulo `pi_p` are isotropic for the Frobenius-twisted forms. IMPORT `HasNormalForm.norm_coeff_subst_le_one`: along such directions the series is integral in degrees up to `B`, so the jets have the full divisibility `gamma_p B` up to `f N^3 (1 + log_p B)`. IMPORT `exists_newDirection_dvd`: any family of directions is carried to an isotropic one by integral matrices whose determinants cost `eps_p min(u/p^e, u')` per coupled pair of places; the cost at the source is `eps_p/p^e` per vector because only the `p^e`-th power has to vanish modulo `pi_p`. The predicted divisibility is `gamma_p B` minus these costs (IMPORT `mul_tsum_deductionAt`; exact check B of `SUB_LADDER_SCOPE.md`). The Lean file is named `NullFrames`; "isotropic frames for the Frobenius-twisted hermitian forms" is the same notion.

The forms `<F^e x, y>` occur in the description of supersingular loci of unitary Shimura varieties (Vollaard, Vollaard-Wedhorn; from memory). ANALOGY: there they act on a Dieudonné module and cut out Deligne-Lusztig varieties; here they act on the tangent space and bound Taylor coefficients. No statement is transferred.

### 2.4 The divisibility theorem in corrected geometric form

The wording "the section vanishes to order gain(p) along the fibre at p" is REFUTED: an integral section of the theta bundle has integral values at torsion points, with some value nonzero (IMPORT `Parameters.norm_intVacuum_le_one`, `Parameters.exists_intVacuum_ne_zero`), and its expansion in the integral parameter is integral with no forced divisibility.

Corrected statement. Let `ev_kappa` be the map from sections to `tensor_tau S_{kappa_tau}(Lie_tau)` given by the Schur jet at the origin in the coordinate `sc_E z`.

IMPORT `Parameters.norm_schurJet_jetSeries_le_of_charges` (`New/Derivatives/Vacuum/Divisibility.lean`, line 246; statement read): for `chi_K(p) != 1`, `kappa` fitting the ranks of `n`, `n'`, `F` in the standard data of level 1 of `Hom(I_n, I_n')`, `|iota_p c| <= 1`, a set of erased places and a charge exponent,

    | iota_p schurJet_kappa(J_{c sc_E}(F))_{i', i} |  <=  p^( ch(i') - ( pd(kappa°, N) + gamma_p (B - B°) - f N^3 (1 + log_p max(B, 1)) ) ),

`N = #n'`, `B` the number of boxes. Restated: at a non-split `p` the operator norm of `ev_kappa`, from the lattice of standard data to the lattice of the Weyl basis, is at most `p^(-pd + f N^3 (1 + log_p B))`. The Taylor-coefficient map in the logarithmic coordinate is divisible by `p^pd`; this is a statement about two lattices in the space of jets (the one of invariant differential operators, the one dual to the integral parameter), not about zeros of sections.

For the chain (IMPORT `Data.gain`, `Data.le_divisibilityBound`, `Data.exists_err_gaugeLe_compositeLift`, statement of the last read at `LocalDivisibility.lean` line 494): `gain_p = m (sum_{tau in Phi_a} s_p(a, tau) + k sum_tau s_p(kappa_tau, tau))`; each of the `m` lifts has divisibility at least `gain_p/m` minus the collision sum and `f (log b)^2 (a/p)/m`; on a submodule of the integral ramified source forms of colength dividing `p^l`, `l <= err_p dim`, the composite lift has gauge at most `p^(err_p - gain_p)`, with `sum_p err_p log p <= f a (log b)^3`.

Sharpness, exact scope. IMPORT `Data.exists_rpow_neg_localPrimeSumTotal_le_norm_coeff`: for degrees `l` with `kappa_tau <= l_tau <= kappa_tau + x^42` there is `t != 0` with all conjugates at most `exp(f m b/k)` such that at every `p` some Taylor coefficient of an indicator datum, in a product of 12 copies, multiplied by `c_vac^12 prod l_tau! / t`, has norm at least `p^(-F_p)`, `F_p = sum_sigma s_p(kappa_sigma, sigma)`. So the bound is attained, up to the global factor `t`, in the directions of the weights `kappa`; this is the part `k F_p` of the gain. For the part `sum_{Phi_a} s_p(a, tau)` (the jets of order `a`) the reader's edition records no statement of attainment, and none was found.

What is theorem and what is reformulation. Theorems, through Lean only: every IMPORT above. Reformulation: `ev_kappa` and its operator norm, the Frobenius-twisted hermitian form, isotropic frames. Theorem with independent support: the one-curve gain `gamma_p` (2.1).

## 3. Objective (b): the archimedean size

### 3.1 Jets are Bargmann-Fock pairings

IMPORT `Parameters.norm_jet_le_of_isVacuumCombination` (`New/UpperBound/Kernels/JetConjugatesAndBounds.lean`), with the step `map_jet_eq_integral` of its proof: the conjugate by `sigma` of the jet along `Q` equals `integral Q'(t conj(y)) exp(-|y|^2/2) F'(y) d nu(y)` over `C^(Phi_E x n' x n)`, with `|t|^2 = Omega^(-1)` and `F'` bounded by `exp(c_P (q_1 #(n' x n) + 1)^2)`. Restated: a jet is the inner product, in the Bargmann-Fock space of the hermitian form, of the section with the polynomial `Q` at the scale `Omega^(-1/2)`; the bound is Cauchy-Schwarz there. The squared norm of a monomial of degree `j` at scale `c` is `j! (|c|^2/Omega)^j`, which with `|c|^2 = M` is `exp(s_inf(j))`, `s_inf(j) = log j! + j log(M/Omega)` (IMPORT `Data.jetSize`; `schurGrowthExponent` has the same shape, `(1/2) sum (log lambda! + lambda log(|sigma c|^2/Omega))`).

THEOREM (reformulation). `s_inf(j)` is the logarithm of the squared sup norm of the `j`-th jet map for the metric of constant curvature on the theta bundle of degree `M`: `M` is the degree (the length of the tight frame, the level `p_0 p_1`), `j!` is the Fock norm of a monomial, and `Omega` normalises the tangent space.

### 3.2 The period

IMPORT `CMLattice.chowla_selberg` (`Lib/CM/ChowlaSelberg.lean`, line 696; statement read): there is `u`, a unit at every p-adic place, with `area(Lambda^sigma) |sigma u|^2 = pi e^(c_CS) 2 pi / sqrt(d)` for all `sigma` in `Gal(C/K)`, `c_CS = gamma - Re L'/L(1, chi_K)`. IMPORT `Parameters.bigOmega`: `Omega = e^(c_CS) 2 pi / rd_E`. IMPORT `Parameters.norm_jetScale_sq`: `|sc_E|^2 = Omega^(-1)`. The docstring of the file takes `u` as a root of a product of discriminants, so that `u Lambda` has discriminant of absolute value 1 at every place.

THEOREM (algebra from the IMPORT). `Omega = area(u Lambda) sqrt(d) / (pi rd_E)`. With `h_Fal = -(1/2) log area(u Lambda)` (the stable Faltings height of `E_0` for the norm `|omega|^2 = area`; other conventions shift it by a constant), `log Omega = -2 h_Fal + (1/2) log d - log pi - log rd_E`.

IDENTITY (P1, relative difference 1.0e-16 at 30 working digits, limited by the quadrature). For 49a1 (`g_2 = 35/4`, `g_3 = 49/8`, `Delta = -343`, real period 1.93331170561681...): `area^6 |Delta| = 5012228.155619466` and `(2 pi^2 e^(c_CS)/sqrt(7))^6 = 5012228.155619466`, with `c_CS = 0.561579974907812...` computed from `L'/L(1, chi_{-7})`. This checks the normalisation of the Lean statement on one curve of class number one.

Relation to Bost's slope formula (reference verified through Gaudron and Rémond, arXiv 1105.1230, who cite Bost, Duke 1996, Theorem 4.10(v)): for the cubist metric, the normalised slope of `H^0(A, L^n)` is `-(1/2) h(A) + (1/4) log(n^g h^0(A, L)/(2 pi)^g)`. ANALOGY, not used: it gives the slope of the whole space of sections, with the same two ingredients (Faltings height, degree). The Lean text needs the size of single jets of sections given by values at torsion points, and does not use an L2 norm on `H^0`. It breaks at the choice of lattice: Bost's lattice is `H^0` of a model, the Lean lattice is the span of translates of the integral vacuum.

### 3.3 The constant of the period is the regularised sum of the p-adic gains

THEOREM (classical; Mertens and the prime number theorem for `chi_K`). With `Lam_K(nu) = Lambda(nu)(1 - chi_K(nu))`:

    c_CS = lim_X ( log X - 1 - sum_{nu <= X} Lam_K(nu) (1/nu - 1/X) ).

`Lam_K(p^e) = 2 eps_p [e in I_p] log p` and `eps_p sum_{e in I_p} p^(-e) = gamma_p` (IMPORT `hasSum_gammaPrime`; exact check P3). So the sum is the truncation of `sum_p 2 gamma_p log p` over the non-split primes: the constant in the archimedean period is the regularised sum of the p-adic period valuations of 2.1.

IDENTITY (P2). `d = 7`, `X = 2 * 10^7`: `log X - 1 - sum = 0.56159431`, `c_CS = 0.56157997`, difference 1.4e-5.

In Lean this is the cancellation named in `Data.jetSize_sub_mainPrimeSum_le` (the constant `c_1` between `Omega` and the expected value of the prime sums; reader's edition, proof before Theorem `weylNormSq_restrictedChain_le`, step 1: "the constant `c_1` cancels"), with the identities IMPORT `Data.two_mul_sum_gain_mul_log` (`2 sum_p gain_p log p = m sum_{Phi_a} s_fin(a, tau) + m k sum_tau s_fin(kappa_tau, tau)`) and IMPORT `Data.mainAmount_sub_add_two_mul_sum_gain` (statements read at `ArchimedeanSize.lean` lines 146, 178).

Geometric reading. For a CM curve the archimedean period and the p-adic periods satisfy a product formula in which the divergent sum over primes is regularised by `L'/L(1, chi_K)`. Colmez ("Périodes des variétés abéliennes à multiplication complexe", Ann. of Math. 138 (1993); volume and pages from memory, existence and subject verified through secondary sources) states a product formula for periods of CM abelian varieties, equivalent in the elliptic case to the Chowla-Selberg formula. ANALOGY at the level of the precise statement: Colmez's p-adic periods are defined through p-adic Hodge theory; that their valuations at supersingular primes are the numbers `gamma_p` of 2.1 was not checked against his text. The displayed THEOREM and the IDENTITY do not depend on this.

In the owner's terms: `c_CS` is the centring constant of the ladder with weights `Lam_K` (`c_CS = -c_1 - 1`, where `c_q` is the constant of `primeRemainder` that appears as `-c_q` in the ramp response of `MAPPING.md` (a1)). This applies exactly. It extends item 3 of `SUB_LADDER_SCOPE.md` by the identification of the constant with the area of the period lattice (P1).

## 4. Objective (c): the seesaw and the chain

IMPORT `Data.seesaw_identity` (`New/UpperBound/Seesaw/SeesawIdentity.lean`, line 624; statement read): for a linear form `t` and a point `g` there is a unit `c` such that for every twist `theta` there is a chain datum `Psi` with `lowerChain theta (poincareAt g t phi) = c compositeLift theta Psi phi` for every ramified source form `phi`. As a square, commutative up to the unit `c`:

    forms on U(X_0), ramified  ---- m lifts X_0 -> X_m with datum Psi, then restriction to U(Y_m) ---->  forms on U(Y_m)
            |                                                                                              ||
        Poincaré map at (g, t)                                                                             ||
            v                                                                                              ||
    forms on U(Y_0)            ---- m lifts Y_0 -> Y_1 -> ... -> Y_m with characters from theta ------->  forms on U(Y_m)

Ranks: `X_j` has rank `k + j(t+1)` and is definite; `Y_j` has rank `r + jt`; `Y_m` is definite of corank one in `X_m` (`k = r + 1 - m`). The quantifiers matter: one `c` for all twists; `Psi` depends on the twist and not on `phi`; the statement allows both sides to vanish (reader's edition, remark after the theorem). The classical seesaw of Kudla (cited in `Lib/Weil/Seesaw.lean`) is the one-step identity of periods; the Lean theorem iterates it `m` times and in addition controls the datum (an admissible combination of glued vacua with denominator 1 and size `M^(3 f m n_m^2)`), which is what the integrality and size bounds use. Verdict: IMPORT; the square is a restatement and shortens nothing.

Composite lift. IMPORT `chain` (`New/UpperBound/Objects/LiftChains.lean`, line 67): `chain Phi = compUpTo fun j => (k j).lift (Phi j)`. The composite of `j` lifts is by definition the ordered composite of `j` linear maps, each given by a kernel on the finite set `Cl(X_j) x Cl(X_{j+1})` with values in homomorphisms of Weyl modules. IDENTITY by definition: the composite lift is the product of `m` kernel matrices along the tower `X_0, ..., X_m` (the Lean docstring says "tower"). IMPORT `IsJointlyInvariant.sum_chain_mem_nsmul`: at free levels the sum over intermediate classes has no denominators.

"Geodesic or flag in a building": ANALOGY. It breaks at the first step: the rank grows by `t + 1` at each lift, so the `X_j` are not lattices in one space and not vertices of one building; consecutive spaces are joined by the dual pair in `Hom(X_j, X_{j+1})`, not by an inclusion; no distance or apartment is used anywhere in the proof.

"Rungs = lifts" against the owner's ladder. In the owner's ladder the rungs are at `e log p` (prime powers); this identification is exact for the exponents (`SUB_LADDER_SCOPE.md`, items 2 and 3). The lifts are a second direction. The exact statement joining the two: valuations and logarithmic sizes are subadditive along the chain and every lift has the same local exponent up to the stated errors (IMPORT `Data.le_divisibilityBound` for each `j < m`; IMPORT `Data.weylNormSq_restrictedChain_le`, where the `m` row sizes add). Hence the factor `m` in `gain_p` and in `m rem`. A picture with `m` equal steps over each prime-power rung is accurate as a statement about exponents; it is not a statement about the forms. This agrees with the verdict "(c) ANALOGY ONLY" of `MAPPING.md` and adds the exact part.

## 5. Objective (d): one statement

IMPORT `Data.span_short_integralRamified_eq_top` (A(a)) and `Data.indexLe_normalizedPoincare` (A(b)), statements read in `New/Reduction/ShortAndEnough.lean`, lines 254 and 373. Write `P_gamma` for `normalizedPoincare gamma`, `H = mainAmount - m totalRemainder + f a (log b)^4`, `d_ram` for the dimension of the ramified source forms.

Statement A1. For every finite subset `G` of the group `chosenGL` the subspace `W_G = sum_{gamma in G} range(P_gamma)` of the target forms has a basis `y_1, ..., y_n` with `CovolumeLe y (n H)` and `IndexLe y (#G d_ram 2 errorUnit)` in the target lattice.

THEOREM. A(a) and A(b) imply A1. Proof (lines 104 to 129 of `star_inequality`): by A(a) the images under the `P_gamma`, `gamma` in `G`, of the short integral forms span `W_G`; choose a basis among them (`exists_fun_fin_finrank_span_eq`); each member has `normSqAt <= exp H` at every `sigma`, so Hadamard's inequality gives the covolume (IMPORT `TwistedLattice.covolumeLe_of_normSqAt_le`); each member is the image of an integral ramified form, so A(b) gives the index.

THEOREM. The main inequality uses A only through A1: `star_inequality` applies A1 to the set `t` of Theorem B and passes the resulting `y`, covolume and index to `integral_forms_long` (Theorem C) (lines 91 to 134, read).

Equivalence: REFUTED as a logical equivalence. A1 does not give A(a): a bound for a Gram determinant does not bound each vector, and A(a) bounds `P_gamma phi` for all `gamma` in the whole group for one `phi`. A1 does not give A(b), which holds for every finite family of images of integral forms. A1 is the weaker statement that is consumed.

In Arakelov terms (restatement). View the target forms with the lattices of `targetLattice` and the norms `normSqAt` as an adelic vector bundle `T`, and write `deg W` for the Arakelov degree of a subspace with the induced structure, normalised so that a basis of covolume at most `c` (squared norms) and index at most `delta` gives `-2 deg W <= c + 2 delta`. Then:

- A1: `-2 deg W_G <= dim(W_G) H + 4 #G d_ram errorUnit`.
- Theorem C (IMPORT `Data.integral_forms_long`, statement read): every subspace `W` of dimension at least `(1 - 4/b^2) dim T` has `-2 deg W >= dim T (mainAmount - 3 f a (log b)^4)`.
- Theorem B supplies `G` with `W_G` that large and `#G d_ram <= 5 dim T log(1 + 2 b^2)`.

A1 itself follows from two properties of the map `P_gamma` between adelic vector bundles: the source is generated by vectors that are integral at every place and of logarithmic size at most `errorUnit` at every conjugate (IMPORT `Data.span_isShort_ramifiedSourceForms_eq_top`; successive minima of the standard lattices, IMPORT `exists_short_basis_stdSpace`), and the height of `P_gamma` (the sum over places of the logarithms of its operator norms, on submodules of bounded colength) is at most `H/2`. This is the form of an evaluation map in Bost's slope method, with Hadamard's inequality in the place of the slope inequality. Label: restatement. The Lean notions `HeightLe`, `IndexLe`, `CovolumeLe`, `ColengthDvd` are the working definitions; "successive minima" and "slope" are not defined in the Lean text, and the comparison theorems between minima and slopes (which carry errors of size `log rank` per dimension; from memory) are not needed, because the argument uses Hadamard directly. Those errors would be admissible here only after a check against `errorUnit = f a (log b)^3`; not done.

## 6. Objective (e): is there a shorter geometric proof

### 6.1 What the literature covers

| block (lines) | counterpart found | coverage |
|---|---|---|
| `FormalGroup/FrobeniusCongruence` (431), `FormalGroup/Exponent` (749) | Lubin-Tate; Katz 1982; Bannai-Kobayashi (radius `p^(-p/(p^2-1))` of the theta function, supersingular `p >= 5`) | one curve, one variable, inert `p >= 5`. Not covered: `p = d` (ramified, `eps_p = 1/2`), `p = 3`, the form of `Xi` modulo `pi_p` with unit `lambda_{e,0}` as stated (check G supports it; a published statement in this form was not found) |
| `Sharpness/OneCurve` (354) | Katz 1982 (by the name of the Lean lemma) | not read; from memory |
| `Lib/CM/ChowlaSelberg` | Chowla-Selberg; Gross, arXiv 2005.04194 (cited in the Lean file) | full for the statement; it is a library input in both presentations |
| `FormalGroup/Resolution`, `ThetaProducts` (734); `Divisibility/*` (1,695); `Vacuum/*` (3,705) | none found | several places `tau` and the partner rule `(-p^e) tau`; Schur jets in rank `N` of order `x^5` with error `f N^3 (1 + log_p B)`; all `p < x_1` at once |
| `UpperBound/Divisibility` (6,038), `ElementaryDivisors` (8,308) | none found | exceptional primes, Hecke operators attached to a Frobenius cycle |
| `UpperBound/Seesaw` (9,049), `Objects` (7,920) | Kudla's seesaw (one step, no integrality of the datum) | not the control of denominators and sizes |
| `Kernels` (1,832), `Size` (2,171) | Bargmann-Fock bound; main theorem of complex multiplication (Shimura) for the conjugates | standard, of the same length when written out |

Counted: at most 431 + 749 + 354 = 1,534 lines have a published counterpart; this is 0.8 percent of `src/New` and 3.2 percent of the lines of Theorem A. A Lean development cannot cite, so the saving in Lean is 0.

### 6.2 The candidate tools named in the task

- q-expansion principle: not applicable. The groups are definite; the forms are functions on finite class sets; there are no cusps. The analogue at a CM point is the expansion in a formal coordinate (Serre-Tate coordinates at ordinary primes; from memory). At the supersingular primes, where all the gain is, there are no canonical coordinates, and the Lean normal form of 2.2 and 2.3 is the substitute.
- Integrality of the Weil representation over a ring of integers, integral theta correspondence: the results found (search of 2026-12-02; Trias, arXiv 2601.16132, an integral theta lift compatible with congruences when `l` does not divide the pro-orders of the groups; an earlier determination of the minimal coefficient ring `Z[1/p, ...]` of the local Weil representation) concern coefficients away from the residue characteristic or banal primes, and give integrality, not a positive divisibility. Theorem A needs, at each `p < x_1`, a divisibility `p^(gain_p)` growing with the weights, for groups of rank about `x^5` whose orders `p` divides. Precise obstruction: the gain is a statement at the non-banal residue characteristic about archimedean-weight jets, outside the scope of those results.
- Integral models of theta correspondences uniform in the rank: none found. The Lean bound has the error `f N^3 (1 + log_p B)` per lift, polynomial in the rank and independent of the weights; this uniformity is what lets `N` be of order `x^5` against gains of order `f a`. No source with an error of this shape was found.

Verdict for (e): precise obstruction, as stated in the three items; restatement only, apart from the one-curve block.

### 6.3 Reach, measured

| | lines | share of `src/New` |
|---|---|---|
| Theorem A (G005 to G018) | 47,709 | 24.8 percent |
| restated by the dictionary of section 1 (statements, not proofs) | 47,709 | 24.8 percent |
| statements given a standard geometric form with an exact local formula (sections 2.1 to 2.4, 3): `Derivatives/FormalGroup`, `Derivatives/Divisibility`, `Derivatives/Vacuum/Divisibility`, `Sharpness/OneCurve`, `Kernels/JetConjugatesAndBounds`, `Size/ArchimedeanSize` | 5,699 (1,914 + 1,695 + 275 + 354 + 896 + 565) | 3.0 percent |
| reorganised by one statement (A1): assembly in `Reduction/ShortAndEnough` and `Reduction/Lattices` | about 1,300 | 0.7 percent |
| proved more shortly (citation, paper only, with the gaps of 6.1) | at most 1,534 | 0.8 percent |
| proved more shortly in Lean | 0 | 0 |

The earlier figure of 0.4 percent concerned the last step (from A, B, C to the zeros). The present line reaches the statements of Theorem A; it does not shorten their proofs.

## 7. The most promising statement

Statement H (the direction amount as a height). Let `ev_kappa` be the jet map of 2.4 for the theta bundle of degree `M` on `A_V`, at the origin, in the coordinate `sc_E z`, with the lattice of standard data on the source and the Weyl lattice on the target. Its local logarithmic norms, per column of the weight and summed over `tau`, are bounded as follows.

- At a complex conjugate: `(1/2) s_inf(kappa_tau)`, `s_inf(j) = log j! + j log(M/Omega)`, `Omega = area sqrt(d)/(pi rd_E)` (3.1, 3.2).
- At `p` split in `K`: `0`.
- At `p` non-split: `-s_p(kappa_tau, tau) log p`, `s_p(y, tau) = eps_p sum_{e in I_p} (y/p^e - kappa_{(-p^e) tau})_+`, the excess of `gamma_p y` over the cost of isotropic frames for the Frobenius-twisted hermitian forms (2.3, 2.4).

Their sum over all places, doubled, is the direction amount `h_dir = sum_tau (s_inf(kappa_tau) - s_fin(kappa_tau, tau))` (IMPORT `Data.primeSum_eq_sum_localPrimeSum`: `s_fin = sum_p 2 s_p log p`), and `mainAmount = m k h_dir`. The constant of `Omega` and the mean of the non-archimedean terms cancel by the product formula of 3.3.

Status. Upper bound: THEOREM through the IMPORTs of sections 2 and 3, up to the errors stated there. Attained up to a bounded factor in the weight directions: IMPORT (2.4, sharpness). As a single theorem of Arakelov geometry ("the height of the jet map of the theta bundle at a CM point equals `h_dir` up to `O(f N^3 log)`"): OPEN. It is the same quantity that the earlier record describes as "the same jets' height read on the kernel side (A) and the L-value side (C)" (an earlier working note of the author (not published)); the present form names the three local contributions and identifies each with a standard object (Fock norm and Faltings height; nothing; Lubin-Tate period and Frobenius-twisted hermitian form).

Why it is the candidate for compression. Theorem A uses the upper bound for `ev_kappa`, Theorem C uses the attainment. A direct proof of H as an equality would give both local inputs at once. Obstruction, precise: the tools that compute heights of evaluation maps globally (arithmetic Riemann-Roch, Bost's slope formula of 3.2) give the sum over all orders of vanishing of a full filtration and a lower bound for the sum of the heights of the evaluation maps; Theorem A needs an upper bound for one weight `kappa`, place by place, with the distribution over the pairs `(tau, (-p^e) tau)`. No global argument for that was found; the local analysis of 2.3 remains necessary.

## 8. Open points and limits of this note

- OPEN: Statement H as an equality with a proof independent of the place-by-place IMPORTs.
- OPEN: a published statement of the normal form `Xi = l Y^(p+1)` modulo `pi_p` with `l` a unit (check G supports it at `p = 3, 5, 13` on one curve; from memory it corresponds to the non-vanishing of the Eisenstein series of weight `p + 1` at supersingular points).
- OPEN: attainment for the part `sum_{Phi_a} s_p(a, tau)` of the gain (2.4).
- Not checked: Colmez's p-adic periods against `gamma_p` (3.3); Katz's paper (2.1); the comparison of successive minima with slopes at the scale `errorUnit` (section 5).
- Not read in Lean beyond signatures: `UpperBound/ElementaryDivisors`, `UpperBound/Objects`, the proofs in `UpperBound/Seesaw`. Statements about them are taken from the reader's edition.
- The numerical checks concern one curve (49a1, `d = 7`) and the primes listed. They support the one-place statements only; the several-place count was checked earlier on the exponent formula (`SUB_LADDER_SCOPE.md`, checks B and C), not on theta functions of a field `E` of large degree.

## 9. Lean declarations whose statements were compared with the Lean files

`Data.span_short_integralRamified_eq_top`, `Data.indexLe_normalizedPoincare`, `Data.normalizedPoincare`, `Data.integralRamified`, `Data.exists_lowerChain_poincare_eq`, `Data.log_invGainFactor_le` (`New/Reduction/ShortAndEnough.lean`); `star_inequality` (`New/Reduction/MainInequality.lean`); `TwistedLattice`, `TwistedLattice.IndexLe`, `TwistedLattice.CovolumeLe`, `TwistedLattice.covolumeLe_of_normSqAt_le`, `PrimePadicIso.Carries` (`New/Reduction/Lattices/TwistedLattice.lean`); `Data.integral_forms_long` (`New/Determinant/Twist/LongForms.lean`); `Data.seesaw_identity`; `Data.exists_err_gaugeLe_compositeLift`; `Data.weylNormSq_compositeLift_le`, `Data.two_mul_sum_gain_mul_log`, `Data.mainAmount_sub_add_two_mul_sum_gain`; `Data.primeSum_eq_sum_localPrimeSum`; `Data.localPrimeSum`, `Data.gain`; `Parameters.norm_schurJet_jetSeries_le_of_charges`; `CMLattice.katz_divisibility_limit`; `Parameters.norm_jetScale_sq`; `Parameters.bigOmega`; `Data.jetSize`; `Data.mainAmount`; `CMLattice.chowla_selberg`; `CMLattice.exists_scaled_formalParam`; `chain`. All other IMPORTs are quoted from the reader's edition, whose statements were compared with the Lean text when it was written.

## 10. References

Verified on 2026-12-02 (source text or bibliographic record read):
- K. Bannai, S. Kobayashi, Algebraic theta functions and p-adic interpolation of Eisenstein-Kronecker numbers, arXiv math/0610163 (section 4 read).
- N. Katz, Divisibilities, congruences and Cartier duality, J. Fac. Sci. Univ. Tokyo Sect. IA 28, 667-678 (record from the bibliography of the previous item; content not read).
- É. Gaudron, G. Rémond, Théorème des périodes et degrés minimaux d'isogénies, arXiv 1105.1230 (for Bost's slope formula, quoted from J.-B. Bost, Intrinsic heights of stable varieties and abelian varieties, Duke Math. J. 1996, Theorem 4.10).
- J.-B. Bost, Evaluation maps, slopes, and algebraicity criteria, Proc. ICM 2006 (statement of the slope inequality for evaluation maps).
- P. Graftieaux, Formal groups and the isogeny theorem, Duke Math. J. 106 (2001), 81-121 (record only: Bost's formalism applied to formal groups of abelian varieties).
- B. Gross, On the periods of abelian varieties, arXiv 2005.04194 (cited in the Lean file; record only).
- Trias, Modular Weil representation and compatibility of cuspidals with congruences, arXiv 2601.16132 (abstract-level record).

From memory (not verified): J. Lubin, J. Tate, Formal complex multiplication in local fields, Ann. of Math. 81 (1965); P. Colmez, Périodes des variétés abéliennes à multiplication complexe, Ann. of Math. 138 (1993); S. Kudla, Seesaw dual reductive pairs (1984); D. Mumford, On the equations defining abelian varieties; A. Weil, Sur certains groupes d'opérateurs unitaires (1964); I. Vollaard, T. Wedhorn, The supersingular locus of the Shimura variety of GU(1, n-1), II; É. Gaudron, Pentes des fibrés vectoriels adéliques sur un corps global (2008); B. Gross, Algebraic modular forms (1999); the follow-up of Bannai and Kobayashi proving the radius for `p >= 5`.
