# Self-referee report: "The twin ladder as a spinor pair with intertwiner"

Date 2026-12-01. This is the author-side hostile reading of `main.tex` (an AI run, not a human referee and not
an independent one). It lists the errors found in the first complete draft and what was done about each, then
the objections that remain. Nothing here upgrades the status of the paper: Sections 4 to 6 are text only, the
machine-checked part is the unchanged package `geometric-v2/lean/TwinLadder`, and the paper does not state in
its own voice that the Riemann Hypothesis is proved.

## A. Errors found and fixed

Mathematics and statements.

1. **Remark on passivity (5.4) was false as first written.** The draft said that the relative coefficient "has
   both zeros and poles in Re s > 1/2 unless one of the two divisors is empty there". Wrong reason and wrong
   claim. Correct statement, now in the text: c_Q has the single pole s = 1 in Re s > 1/2, whereas the relative
   coefficient has infinitely many poles in 1/2 < Re s < 1 (zeros of L(., chi_d) not cancelled by zeros of zeta;
   infinitely many because N_chi(T) - N_zeta(T) ~ (T/pi) log d).
2. **Label of the main theorem overstated the machine-checked part.** The draft said "(i) => (iii) is an
   instance of the machine-checked declarations". (i) alone does not give (iii): the sign condition (S_beta) is
   needed (hypothesis `hr` of `IsPolar.two_rail`). The label now reads "(i) + (S_beta) => (iii): an application
   of ...", and the text says that this composition for a fixed d is not itself a declaration of the package
   (the package composes the two declarations in `criterion`, with (S) supplied by Import J7).
3. **The constant c_{d,1}.** The draft said the constant "is the relative time delay at zero energy". The
   identity is c_{d,1} = -1 - (1/2) log(4d) - tau_rel(0)/2. Text corrected (checked to 7e-37 for d = 7).
4. **Weights in Proposition 5.9.** The weight of a prime-ideal power p^k of F was written log N(p^k)(1 - chi^k);
   it is log N(p) (1 - chi(p)^k). Corrected, and the count (phi(q)/f ideals, each of weight f log p) is now in
   the proof, together with the reason FK != F.
5. **Missing cases in the proof of Theorem 6.1.** (a) (iii) is stated for Re w > beta and (v) for
   beta < Re s < 1; the proof now says that n = n_d = 0 for Re w >= 1. (b) In the case without (S), the proof
   used "the largest real pole in (beta', 1)" without saying that there is no real pole in [1, oo); added.
6. **Shell proposition 4.4(i)** had ill-defined notation (a starred character). Rewritten with the two cases
   eta = 1 and eta = eta_p, the integral split at |x| = 1, and the sign eta(-1) = 1 of the kernel stated.
7. **Reading in step (2) of Theorem 7.1 overclaimed.** It said the smoothed sum for the pair (F, FK) is "taken
   on the unitary axis". For F = Q(mu_q), q > 1, the time-delay identity was not computed here (archimedean
   and conductor terms). Now: "with the exponent w = 1, a point of the line that is the unitary axis for the
   direct arm", and item N3 of "What was not verified" records the gap.
8. **Speculation about an Import.** Section 8(4) described the proof of Import J7 as "a density argument
   inside grh-lean". Its proof was not read. Replaced by a description of the statement only.
9. **Unverified numerical claim** "the smallest prime = 9239 mod 18480 is 9239" replaced by what is needed and
   is elementary: a prime d = q0/2 - 1 mod q0 with 18480 | q0 is at least 9239, so d = 7 and 23 are never
   parameters of the reduction. (The script prints the first primes of the class 9239 mod 18480:
   9239, 46199, 64679, 138599.)
10. **Scope of Theorem 6.1 was not stated.** A reader could take the equivalence for a new theorem of analytic
    number theory. It is the classical equivalence between a remainder bound and the absence of singularities
    of the Mellin transform, with Landau's one-sided refinement. A "Scope" paragraph now says so; only the
    identification of the function (items (iv), (v)) is specific to the paper.
11. **Two meanings of "rails".** The draft used the word for the constant-term data (earlier exploration) and
    for the two vectors of the Landau step (geometric-v2) without separating them. A paragraph in 4.5 now
    separates them and labels their relation an analogy of vocabulary.
12. **Step (2) of Theorem 7.1** omitted Chebyshev's bound (Classical fact C3 of the deduction note). Added.

References and cross-references.

13. `\cref{imp:7}` printed "Import J1" (the only import environment in this paper). Counter set so that it
    prints J7.
14. Four citations of statements of the earlier working note (not published) were off by one (its Theorem 3.5, Propositions 3.6,
    3.7, Theorem 3.8). Corrected against the PDF.
15. "(Theorem 3.4 below)" in Section 4: it is above.
16. Attribution of the period formulas: the header credited both to Hecke's 1917 paper, which treats real
    quadratic fields. Now: the method of torus periods is Hecke's; both formulas are in Zagier (1981); both
    marked [M] (from memory, not re-read).
17. The status paragraph of the public release speaks of "the manuscript" that "proves the passage"; in this
    paper that sentence would be false if read as being about this paper. A preface now says that the
    paragraph is quoted and refers to the reduction.

Numerical checks.

18. **Bug in the check script** (`Estar`): the loop stopped at the first term below tolerance, and for the
    Heegner points with Re z = -1/4 the factor cos(2 pi n x) vanishes for odd n, so the series was cut at n = 5.
    Effect: the CM-period check failed for d = 23 at 1e-16. The stopping test now uses the term without the
    cosine; the check passes at 4e-40.
19. **Check T7** (constant against time delay at t = 0): first run agreed only to 7e-14 (extrapolation nodes
    too far from 0). Nodes t = 2^k/2048; agreement 7e-37. The first version also hung on mpmath's derivative of
    a Dirichlet L-function at s = 1 exactly (and, for d = 23, on its value at s = 1 exactly); L(1) and L'(1)
    are now computed from digamma values and Stieltjes constants of the Hurwitz zeta function, L(1) is
    compared with the class number formula pi h/sqrt(d) (check R00, 2e-41) and L'(1) with mpmath's derivative
    at 1 + 1e-15 (check R01, 5e-15). Final run: 117 checks, 0 failed.
20. Layout: four overfull lines (one of 316 pt in the Lean/intertwiner table) removed.

## B. Objections that remain (not fixable here; stated in the paper)

1. **The theorem is a restatement.** Theorem 6.1 adds no information on zeros and supplies no bound. Its
   forward direction is two existing declarations; its converse is a standard contour shift (text only). The
   paper says so (Scope paragraph; Section 8(1)).
2. **"Scattering" for the relative coefficient is an analogy.** No operator is exhibited whose scattering
   coefficient is c_Q/c_chi or c_Q^2/c_K (Problem O1). The exact content is the three identities of
   Proposition 5.1 and the phase derivative (9).
3. **Classical inputs cited from memory.** Existence, factorisation and continuation of the adelic
   intertwiner; the identification of the coefficients with scattering matrices of Gamma_0(d) with nebentypus
   and of Bianchi orbifolds; Gindikin-Karpelevich; Langlands-Shahidi; Efrat-Sarnak; Davenport-Heilbronn; the
   zero-counting formulas and the bounds for L'/L (Davenport, sections 15, 16); Landau's lemma (Montgomery-
   Vaughan, Lemma 15.1). No source was re-read (no network). What was computed here: all local factors, the
   product formulas for the constants, the period formulas, every numerical identity.
4. **Coefficient (ii) of Theorem 4.5** is derived from local computations with one choice of vectors; it was
   not checked against a classical Eisenstein series for Gamma_0(d) with nebentypus (no constant term of such
   a series was computed). Other normalisations change it by a factor d^(alpha s).
5. **General q.** For F = Q(mu_q) only the Dirichlet-series identity was checked (q = 3, 4, 5); the completed
   function Lambda_F^2/Lambda_FK and the time delay of the pair (F, FK) were not computed. For the actual
   parameters of the reduction the pair lives over a field of degree >= 3840.
6. **The numerical cases are not cases of the reduction.** d = 7 and 23 are not admissible primes, q = 1 is not
   an admissible modulus; the checks test identities only.
7. **Lemma 6.2** (L(x, chi_d) > 0 on [1/2, 1] for d = 7, 23) is floating point with an analytic derivative
   bound, not interval arithmetic.
8. **The search for zeros off the line (d = 23)** is not exhaustive; five zeros were found and one was
   confirmed in the second script to 5e-40.
9. **Title.** The title names "the proof of the Riemann Hypothesis for Dirichlet L-functions (after Alpoge and
   grh-lean)". The first footnote and Section 1 say that this names the Lean development, and that the paper
   is a reduction to named statements of it.
10. **No independent referee.** The same run wrote the paper and this report.

## C. Addendum of 2026-12-02: Section 8, "The twistor case: GL(4), projective twistor space and its dual"

Section 8 (about six pages) was added before "What the geometry does not do", which is now Section 9 (so the
references "Section 8(1)", "Section 8(4)" in parts A and B above mean Section 9 of the current PDF). Also
changed: abstract, Section 1 (labels: the mark [V]; what is added), Section 2 (a paragraph "The twistor case"),
one sentence in 4.1, Section 9 item (7), Problem O4, Appendix A (script `checks/check_twistor.py`, 52 checks,
0 failed; second table), item N8 of "What was not verified", nine references. 25 pages. Same status as before:
an AI run, text only, nothing in Lean, no human reader; the paper does not state in its own voice that the
Riemann Hypothesis is proved.

Content. (1) I_{1,3}(s) = functions of degree -4s on T minus 0 (T of dimension 4), unitary axis Re s = 1/2.
The intertwiner to the dual space, kernel |<u,v>|^(4s-4), has spherical coefficient Lambda(4s-3)/Lambda(4s);
p-adic factor 1 + (1 - p^-3) sum_m p^(3m) p^(-4ms); thickness 3/2. (2) Grassmannian Gr(2,4):
Lambda(4s-3)Lambda(4s-2)/(Lambda(4s-1)Lambda(4s)). Borel: six factors Lambda(z)/Lambda(z+1). All thicknesses
1/2, 1, 3/2; none with 2a not an integer. (3) Restriction of I_{1,3}(s) to a 2-plane L is the rank-one arm
I_L(2s); A(s) = (GL(3) intertwiner on T/ke at (4s-1)/3) o (rank-one bridge on the lines through [e]);
Lambda(4s-3)/Lambda(4s) = c_Q(2s) c_Q(2s-1/2) c_Q(2s-1). (4) Annihilator duality for n = 4 (linear algebra);
everything else about the proof is labelled analogy.

### C.1 Errors found on the hostile reading of the first draft of the section, and fixed

1. **"The restriction of the twistor pair is the spinor pair at parameter 2s" was false as a statement about
   the pair.** I_{1,3}(s) restricts to I_L(2s), but the dual arm I_{3,1}(1-s) restricts (on a 2-plane of T*) to
   I(2-2s) = I(1-s') with s' = 2s-1, not to I(1-2s). Now: the *arm* restricts to the rank-one arm; the
   rank-one bridge M_L(2s) on a twistor line is the *first* of three rank-one steps of A(s); the restriction of
   A(s)F to a line of the dual space is the output of the *third* step (parameter 2s-1). Stated in Theorem
   8.7(i), (iii) and in answer (a); the abstract, Section 2 and 8.5 now say "arm".
2. **Functional relation of the coefficient.** The draft wrote c(s) c(1-s)^* = 1 with an undefined star.
   Correct and simpler: c_{1,3}(s) c_{1,3}(1-s) = 1, since Lambda(1-4s)/Lambda(4-4s) = Lambda(4s)/Lambda(4s-3).
3. **Block formula of Gindikin-Karpelevich: wrong sign convention in the first check.** With
   lambda = (4s-1, 0, -1, -2) the product over the three roots is not Lambda(4s-3)/Lambda(4s) (check W9a
   failed, difference 0.5). The correct embedding has the entries of a block increasing: (4s-1, 0, 1, 2).
   The formula in Theorem 8.5(iv) was rewritten accordingly and is now tested for the blocks (1,3), (3,1),
   (2,2) in both its telescoped and its full form. It is still quoted from memory for general blocks; the
   text says that only (1,3) and (2,2) were verified by an independent computation.
4. **Constant term (Theorem 8.4(v)).** The draft said "for all sigma != 2"; the individual terms on the right
   have further poles (sigma = 3/2) that cancel. Now "as meromorphic functions of sigma". The second term was
   described as "the spherical vector at e^4" without the factor |det g|^-1 and without g; corrected to
   |det g|^-1 |g^-1 e^4|^(4s-4) = (det Y')^(-1/2) B^(3/2-2s) up to the stated constants.
5. **E^vee** was a sum over primitive columns without "modulo +-1"; fixed.
6. **Annihilator proposition, n = 4.** The section takes T = rows, T* = columns; the proposition takes B_k in
   the space of columns. The statement now says "calling the space of columns twistor space for this
   statement".
7. **Check W2** at s = 0.9 failed at 1e-23 (slowly decaying integrand, quadrature error, not a
   counterexample: the integrand decays like r^-1.6). Replaced by s = 1.5 + 2i; 2e-35.
8. **Check W12** printed an implausible difference at 26 digits; rerun at 34 digits with both sides printed:
   0.70138675590606174214066954601 on both sides, difference 1.7e-35.
9. **Overclaim removed**: "the range a >= 1/2 is the one in which all properties of the ladder of xi are
   unconditional" is a statement of the earlier manuscript and of its source; now attributed.
10. Two LaTeX errors (citations with optional arguments inside theorem headings); braces added.

### C.2 Objections that remain

1. **"Twistor" and "Minkowski space" are used for the split form.** GL(4,R) acts on RP^3 and Gr(2,R^4), which
   is the conformal compactification of R^{2,2}. Penrose's twistor space with the Lorentzian real form
   belongs to SU(2,2); over Q that is a unitary group, not GL(4). The section says so (8.1, Section 9(7),
   Problem O4) but a reader who expects physical Minkowski space gets a different real form. The U(2,2)
   coefficient was not computed.
2. **"Real/adelic form of the twistor transform" is an analogy.** The exact content is: an equivariant
   operator between the line bundles of the associate parabolics P_{1,3}, P_{3,1}, degrees adding to -4.
   Penrose's transform acts on first cohomology of holomorphic bundles; no theorem of Eastwood-Penrose-Wells
   or Eastwood-Ginsberg is used, and neither paper was read (bibliographic data confirmed by search only).
3. **The global statements rest on classical theorems cited from memory**: factorisation and continuation of
   the adelic operator, Langlands' relation E(F) = E^vee(A(s)F), Gindikin-Karpelevich. What is proved in the
   text: the two local integrals for P_{1,3}, the Euler product, the translation of Epstein's functional
   equation, the constant-term formula (unfolding), the fibre factorisation (Fubini) and its coefficients.
   What is confirmed only numerically or by enumeration: the two local integrals for P_{2,2} (real: 26-digit
   quadrature at two points; p-adic: exact counts for p = 2, 3, 5 up to order 5, 3, 2). The Eisenstein series
   of the Grassmannian (Koecher) was not computed.
4. **The numerical test of the constant term (W6) uses a finite mean** over h in ((1/5)Z/Z)^3, not the
   integral; the discretisation error is estimated (1e-35), not bounded rigorously. The Epstein zeta values
   are computed by the split theta integral, which uses Poisson summation; independence of the splitting
   point, the direct lattice sums at sigma = 16, 18 and Jacobi's formula for Z^4 are the independent controls.
5. **Theorem 8.6 (no thickness in (0,1/2)) is a corollary of Proposition 4.5(b) of the earlier manuscript**,
   not a new proof; it covers the spherical vector, the trivial character and real lines of parameters only.
   Ramified or non-spherical vectors bring factors with non-real zeros and are not covered. The earlier
   proposition uses that zeta has exactly one zero with 0 < Im <= 14.1347.
6. **The single-fibre theorem is elementary** (Fubini in an affine chart; induction in stages for the Weyl
   element s_3 s_2 s_1). It says nothing about zeros. The "fibre" is a twistor line through a chosen point;
   projective twistor space is not fibred by twistor lines, and the remark on T = K^2 (fibration
   P^3(Q) -> P^1(K)) proves no identity between Lambda(4s-3)/Lambda(4s) and Lambda_K(2s-1)/Lambda_K(2s).
7. **Other K-types** of the degenerate series were not computed (Howe-Lee cited, not read).
8. **Relation to the proof.** The only exact statement is the linear algebra k^-1 k = 1 (already in the
   earlier manuscript). The matched data live on the incidence locus <u,v> = 0, where the kernel of A(s) is
   singular; no operator of Section 8 occurs in Lean; n is of order x^5 there, not 4. Reach of Section 8 into
   grh-lean: 0 declarations.
9. **Length.** The section runs a few lines over six pages.
10. **No independent referee.** The same run wrote the section, the checks and this addendum.
