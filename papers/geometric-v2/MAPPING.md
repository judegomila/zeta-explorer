# MAPPING: the owner's constructions against grh-lean (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge)

Date 2026-11-26. Sources read: `short-proof/tex/front.tex`, `p01.tex` (in full), `OUTLINE.md`, the openings of `p02.tex` to `p10.tex`, `inputs.tex` (the two inputs used); the Lean files of `grh-lean` @72fead10 that hold the statements quoted below (read only; nothing built or run); the earlier draft of this reduction and the author's catalogue of his constructions (both unreleased), `nucleus-horizon/sec_b.tex`, and `src/math/twin-ladder.js` of this repository.

This file does not say that the Riemann Hypothesis is proved. "Under the Imports" means: if the eight statements J1 to J8 of `grh-lean` listed in the manuscript hold.

Classes (binding): IDENTICAL (the same statement after a stated change of variables; proved below or in the manuscript); SPECIAL CASE; ANALOGY ONLY (with the place where it breaks); NO CONTACT. A numerical check is cited where a computation can decide (`checks/check_v2.py`, 19 checks, all pass).

## 0. Result

| pairing | verdict |
|---|---|
| (a1) remainder `R_q` of grh-lean vs centred ramp response of the ladder | IDENTICAL (change of variables g(τ) = e^τ R(e^τ), ladder with weights Λ(n)(1 − χ_d(n)) on n ≡ 1 mod q). The earlier draft's G is the ladder with weights Λ(n): a sibling, not a special case |
| (a2) one-sided bound `R_{q0}(y) ≤ y^{−1/2+ε}` vs window bound on G of the earlier draft | same shape, different ladder, half-line instead of windows; neither implies the other as stated |
| (a3) `IsPolar.landau` + criterion vs two-rail Gram theorem | the two-rail method PROVES the statement (manuscript Theorem 6.2, with a new step for real points); the earlier draft's theorem is a SPECIAL CASE of the method (no real pole, windows). The Lean proof contains no Gram matrix |
| (a4) criterion vs passive two-rail model (rails A_a, B_a; time delay; K_a ≥ 0) | ANALOGY ONLY. One exact formula (difference of time delays = cosine transform of the ladder, Re s > 1), not used |
| (b) lattice picture of the main inequality vs two-rail Gram form, theta-kernel Gram factorisation | ANALOGY ONLY. Shared: positivity of a Gram matrix (Cauchy-Schwarz for the rails, Hadamard for the covolume) |
| (c) chain of m theta lifts vs ladder rungs; "main terms cancel" vs bridge energy | ANALOGY ONLY |
| (d) weights (y/ν − κ)_+ and the scales x ≪ x1 ≪ b vs bridge kernel K_a | K_a: NO CONTACT. Ramp of the ladder: IDENTICAL (ramp identity) |
| (e) p02, derivatives of theta functions | formula for the divisibility exponents: IDENTICAL to single-prime sub-ladders; the theorems (divisibility, sharpness): NO CONTACT |

Count over the ten sub-pairings: IDENTICAL 3 (a1; d for the ramp; e for the formula). Same shape, no implication: 1 (a2). The owner's method proves the statement, the earlier draft being a special case of the method: 1 (a3). ANALOGY ONLY 3 (a4, b, c). NO CONTACT 2 (d for K_a; e for the theorems). The identities are all on the prime-sum side (partial summation); none reaches Theorems A, B, C.

## 1. Pairing (a): the criterion

### Statements side by side

grh-lean (`New/Reduction/Zeros/PrimeError.lean`, `Criterion.lean`; reader's edition Definition of the remainder and Theorem "One-sided criterion"):

- λ_q(n) = Λ(n)(1 − χ_K(n)) for n ≡ 1 mod q, else 0 (`lambdaKResidueClass`); χ_K the Legendre symbol mod the prime d.
- R_q(x) = Σ_{n ≤ x} λ_q(n)(1/n − 1/x) − log x/φ(q) − c_q, c_q = Re G_q(1) (`primeRemainder`, `logDerivMean`).
- `isPolar_primeRemainder`: the transform ∫_0^∞ R_q(e^v) e^{(1−s)v} dv continues meromorphically; residue at ρ ≠ 1, Re ρ > 0: (Σ_ψ ord_ρ L(·,ψ) − ord_ρ L(·,ψχ_K)) / φ(q) / (ρ(1 − ρ)).
- `LFunction_ne_zero_of_primeRemainder_le`: q0 with 8 | q0, d0 ≡ 7 mod 8 prime to q0, β > 1/2; if for every prime d ≡ d0 mod q0, R_{q0}(x) ≤ x^{β−1} eventually, then L(ρ,ψ) ≠ 0 for ψ mod q0, Re ρ > β, ρ ≠ 1. Proof: choice of d by `exists_entireL_quadTwist_ne_zero`, then `IsPolar.landau`.

Owner, earlier draft (unreleased; its sections on the ladder and on the two rails):

- ladder μ_P = Σ_p Σ_j (log p) δ_{j log p}; ramp E(τ) = (e^τ − 1)_+; G(X) = Σ_{n ≤ X} Λ(n)(X/n − 1) − X log X + (1 + γ)X; g(τ) = G(e^τ) = E*μ_P − τe^τ + (1+γ)e^τ.
- transform M(s) = −ζ'/(s(s−1)ζ) − 1/(s−1)² + (1+γ)/(s−1).
- two-rail Gram theorem: if G(X) ≤ C X^θ on windows [Y, Y^{3/2}] for arbitrarily large Y, then ζ(s) ≠ 0 for Re s > θ.

### (a1) IDENTICAL: R_q is a centred ramp response

Change of variables: τ = log x, g_{d,q}(τ) = e^τ R_q(e^τ). Then

    g_{d,q}(τ) = Σ_n λ_q(n) E(τ − log n) − τ e^τ/φ(q) − c_q e^τ,

because Σ_{n ≤ x} λ(n)(1/n − 1/x) = x^{−1} Σ_{n ≤ x} λ(n)(x/n − 1). This is the earlier draft's formula for g with the ladder μ_{d,q} = Σ λ_q(n) δ_{log n} in place of μ_P, the density e^τ/φ(q) in place of e^τ, and the constant −c_q in place of 1 + γ. Proof: one line (manuscript eq. (2), Corollary 3.4). Checks: "ladder form x R(x) = E*mu − x log x/phi − c x" (5.8e-43); "earlier-draft G(X) = X * (remainder form)" (3.8e-42).

Strictness: the earlier draft's G is NOT a special case of R_q. grh-lean never uses the weights Λ(n) alone: for q = 1 its weights are Λ(n)(1 − χ_d(n)), which is the ladder of ζ(s)/L(s, χ_d), not of ζ. The correct statement is that both are instances of one definition (a ladder with non-negative weights and its ramp response). The transforms agree in form: rung at log n contributes w(n) n^{−s}/(s(s−1)) in both.

### (a2) the one-sided bounds

The earlier draft, Theorem A(i): G(X) ≤ X^θ for X in [Y, Y^{3/2}], some Y ≥ Y0, each θ > 1/2. grh-lean, `eventually_primeRemainder_le_rpow`: R_{q0}(y) ≤ y^{−1/2+ε} for all large y, i.e. g_{d,q0}(τ) ≤ e^{(1/2+ε)τ} for all large τ. Same shape in the ladder variable; half-line instead of windows; different ladder; for every prime d of a class. Neither is a special case of the other.

### (a3) the Landau step

`IsPolar.landau` (library, `Lib/Analytic/Landau.lean`): E, r polar, β > 0, Re r(x) ≥ 0 for real x > β, E(v) ≤ e^{(β−1)v} eventually; then r(ρ) = 0 for Re ρ > β. Its proof: Landau's lemma on the abscissa of convergence (moment generating function of a measure of one sign is not analytic at its abscissa).

The two-rail theorem of the earlier draft has the same conclusion for ζ, with windows, and assumes implicitly that no pole to the right of θ is real (true for ζ). It does not cover `IsPolar.landau`: real zeros of L(s, ψ) in (1/2, 1) cannot be excluded beforehand.

What was done: the two-rail argument was extended by one step for real points (the residue at a real point has a sign, and positivity on one rail shows that the point is not a pole). The result (manuscript Theorem 6.2) contains `IsPolar.landau` as a special case (growth exponent a = β + 2) and is proved by the two-centre method. Revision of 26 November 2026, after the Lean formalisation: the proof in the manuscript is now organised as the Lean proof is (the one-sided bound extended to the whole half-line by a larger constant; the infimum of the abscissas to the right of which there is no pole, instead of a nearest pole); the first form had two cases (a non-real or a real nearest pole). On a half-line the gamma localisation of the earlier draft is not needed. Verdict: the owner's method proves the statement; the earlier draft's theorem is a special case of the method. It is the same classical method (Landau 1905), not a new input.

What it replaces: `Lib/Analytic/Landau.lean` (7 declarations, 261 lines), `isPolar_primeRemainder` and its three lemmas, `Criterion.lean`.

Check: residue of the transform at the first zero of L(s, χ_3) against the formula (1.4e-9); transform identity at two points (within the tail of the truncated series); the constant c_q (R(1e5) = 6e-5 and 1e-4).

### (a4) ANALOGY ONLY: the passive two-rail model

Owner (`nucleus-horizon/sec_b.tex`): E_a(z) = ξ(1/2 + a − iz) = A_a − iB_a; time delay τ_a(t) = 2 Re ξ'/ξ(1/2 + a + it); K_a de Branges kernel; (K), (T), (HB), (N) for all a > 0 each equivalent to RH.

Exact relation found: for σ > 1,

    Re( L'/L(σ+it, χ_d) − ζ'/ζ(σ+it) ) = Σ_n Λ(n)(1 − χ_d(n)) n^{−σ} cos(t log n) = ∫ e^{−στ} cos(tτ) dμ_{d,1}(τ).

So the difference of the prime parts of two time delays (ζ and L(·,χ_d)) is the cosine transform of grh-lean's ladder at q = 1, with non-negative coefficients. This is termwise from the Dirichlet series; it holds only for σ > 1 and is not used anywhere. Not checked numerically.

Where it breaks: (1) passivity (K_a ≥ 0, τ_a > 0 for all a) is equivalent to the conclusion for ζ and has no hypothesis; the criterion is an implication from a prime-sum bound. (2) The criterion works with residues of a family (all ψ mod q0 and their twists) and a prime d chosen after the height of ρ; the passive model is one function ξ. (3) No step of the grh-lean criterion is a statement about A_a, B_a, K_a or an energy. Under the Imports, (K), (T), (HB) hold for all a > 0 as consequences of the conclusion for ζ.

## 2. Pairing (b): the main inequality

grh-lean (`MainInequality.lean`, `TwistedLattice.lean`): a twisted lattice on the target forms; covolume = absolute value of the Gram determinant of the family Θ_1 y at every conjugate; index = ℓ-adic defect; Theorem A(a) (squared norms ≤ exp(h_main − m·rem + loss)), A(b) (index), B (enough forms), C (dim_T(h_main − 3 loss) ≤ c + 2δ); main inequality m·rem ≤ f a log⁵ b.

Owner: rails 1, e^{−iωτ} in L²(I, ν), 2×2 Gram matrix; theta kernel K(t,u) = 2 Σ_γ [γ² a_γ(t)a_γ(u) + b_γ(t)b_γ(u)].

Verdict: ANALOGY ONLY. Common ground, exact: both use that a Gram matrix is positive semidefinite. The rails use |M_12|² ≤ M_11 M_22 (n = 2); the main inequality uses det M ≤ Π M_ii (Hadamard, n ≥ dim_T/2). The manuscript states them as two parts of one lemma (Lemma 3.5) and says that this lemma is all they share.

Where it breaks: (1) spaces: L² of a measure on the logarithmic line vs automorphic forms on a unitary group, at every field automorphism of C; (2) the main inequality needs the ℓ-adic side (index) and a product formula (inside Theorem C); the rails have no non-archimedean side; (3) the theta kernel is indexed by zeros of ζ and built from the Jacobi theta density; the lifts are maps between spaces of forms. No map between the objects was found; the earlier draft already said so for the release.

What the manuscript does here: it proves the main inequality from Theorems A, B, C by hand (Proposition 5.2), with Hadamard's inequality proved from Lemma 3.5(ii). This is lattice geometry in the ordinary sense; it is not the two-rail Gram form. Check: Hadamard on a random Gram matrix; the size inequality 128 L⁴ ≤ L⁵ at L = 128 (ratio 0.689).

## 3. Pairing (c): lifts, rungs, cancellation

- Rungs = lifts? No. Rungs are atoms log n of the ladder (prime powers n ≡ 1 mod q, χ_d(n) ≠ 1). The m lifts are maps Y_0 → Y_1 → … → Y_m between spaces of forms of ranks r + jt, with weights κ + (2j+1) r⁸. Exact relation: the exponent of Theorem A(a) contains m·rem, the total remainder once per lift. m ≈ √x; the number of rungs below x is about x/log x.
- "Main terms cancel" vs bridge energy E_+ − E_−: the cancellation of dim_T · h_main is between the upper bound (A, B, Hadamard) and the lower bound (C) for one determinant. E_± are two non-negative forms built from ξ with a strip-Poisson weight; their difference is W_h/h. No identity relates h_main (an arithmetic height: jet sizes minus prime sums over all places) to E_±.

Verdict: ANALOGY ONLY, both.

## 4. Pairing (d): weights and scales

grh-lean: `primeSum` s_fin(y, τ) = Σ_{ν ≤ a} Λ_K(ν)(y/ν − κ((−ν)τ))_+; weight κ = a/x on the b-places, a/x1 elsewhere; `totalRemainder_eq`: rem = a(#Φ_b(R_{q0}(x) − R_{q0}(x1)) + #Φ_a R_1(x1)).

- Bridge kernel K_a: NO CONTACT. K_a(w,z) is built from ξ; it has no sum over primes, no weight κ, no cut-off.
- Ramp of the ladder: IDENTICAL. Ramp identity (manuscript Lemma 3.2): Σ_n w(n)(y/n − κ)_+ = κ·(E*ν)(log(y/κ)). Proof: (y/n − κ)_+ = κ(e^{log(y/κ) − log n} − 1)_+. Hence with constant weight κ the prime sum is κ times the ramp response at log y − log κ; the two weights a/x, a/x1 at y = a are the two points log x, log x1; and `totalRemainder_eq` is the difference of two responses plus bookkeeping of places. The manuscript proves `totalRemainder_eq` this way (Proposition 5.3) from three lemmas on the data (weights, a count of places, f = #Φ_a φ(q0)). Checks: ramp identity (7e-43); remainder identity on a model system of places (9e-45).
- The third scale b sets the errors (log b) and the weight at the b-places; it is not a point of the ladder.

## 5. Pairing (e): p02

p02 proves divisibility of jets of theta functions of CM elliptic curves at non-split primes, and that the bound is attained. The exponents are the local prime sums (`Data.localPrimeSum`, defined in p04): s_p(y, σ) = v(π_p) Σ_{e ∈ I_p} (y/p^e − κ(−p^e σ))_+, v(π_p) = 1/2 for p = d and 1 otherwise, I_p = {e > 0 : p = d, or χ_d(p) = −1 and e odd}.

- Formula: IDENTICAL. Λ(p^e)(1 − χ_d(p^e)) = 2 v(π_p) [e ∈ I_p] log p (inert p: 2 log p for e odd, 0 for e even; p = d: log p; split p: 0). Hence s_fin(y, σ) = 2 Σ_p s_p(y, σ) log p for 0 ≤ y ≤ a: the divisibility exponents are the ramp responses of the single-prime sub-ladders. Check: the coefficient identity for 7 primes, e ≤ 5 (exact). The definition of s_p was read in the reader's edition only.
- Theorems: NO CONTACT. That a jet is divisible to this order (normal form, formal group of height two) and that the order is attained are not statements about ladders, and the framework proves neither.
- Remark, not a pairing: log j! = Σ_n Λ(n)⌊j/n⌋ (the ladder with weights Λ and a staircase in place of the ramp) is the factorial term of the jet size s_∞(j) = log j! + j log(M/Ω). grh-lean uses this classical identity in `sum_vonMangoldt_div_le`.

## 6. What this means for the cut

The identities (a1), (d), (e-formula) are all partial summation on the prime-sum side. They let the twin-ladder language carry the top of the proof: the remainder identity, the transform, the passage to zeros. Together with Hadamard for the main inequality this replaces 26 declarations and 816 lines of `src/New` (0.28% and 0.42%) and the library file of Landau's lemma. No pairing reaches the proofs of Theorems A, B, C: (b), (c), (e-theorems) are analogy or no contact. So the honest answer to "does the twin ladder replace a real segment of `grh-lean`" is: a measured segment of 0.42%, the top; the three theorems are imported whole.

Note of 2026-11-30. The sentence above is corrected by Section 8 of the paper (Proposition 8.4): the archimedean side also meets the ladder. The term that centres the ramp response of the ladder with weights Lambda(n)(1 - chi_d(n)) equals the size log(y!/Omega^y) of a jet, up to terms without primes, through the Lean statement `re_logDerivMean_one` (c_1 = -1 - c_CS). This is text only, numerically checked, and not formalised.
