# Changes to geometric-v2 (Twin_Ladder_Geometric_Reduction_v2)

## 2026-12-01: release version 2 (verification record, edition note, related expositions, companion note)

The first public release (30 November 2026) is unchanged at the tag `papers-2026-11-30`. Nothing under
`lean/TwinLadder/` was edited.

Added:

- Appendix C (`sections/C-version2.tex`, with `v2-verification.tex`, `v2-edition.tex`, `v2-related.tex`,
  `v2-related-ours.tex`): changes since the first release; the verification record (what was certified,
  for which artefact, by whom, when, from the joint statement of the Lean FRO and the Mathlib Initiative,
  A. V. Sutherland's and M. O. Rubinstein's pages and the README and issues of `grh-lean`, beside our own
  runs); the edition note (readable against compact edition, six examples read in both); the list of
  related expositions in two groups with dates of first appearance, and the statement that
  M. O. Rubinstein's outline proves the same deduction by hand (its Sections 9, 10, 3).
- Companion note `Deduction_From_ABC_Standard_Notation.pdf` (11 pages, `deduction/main.tex`): the
  deduction in standard notation; 14 numbered statements with proofs, each with its `TwinLadder`
  declaration (12 as printed, 2 in a narrower form: Lemma 4.1(i) and Lemma 7.1).
- `lean/CHECKERS.md`, section 0: the verification record.

Changed:

- Title footnote, date line, abstract (attribution of `grh-lean` with "with Claude"; pointer to the
  third-party Comparator and lean4lean runs; sentence on Rubinstein's outline), Section 1 (status of
  the sources), Section 7.7 (L2), Section 11.3 (N1): pointers to the verification record. References:
  Rubinstein's outline and Sutherland's page added; the entry of the reader's edition updated.
- No statement, proof, formula or number of Sections 2 to 11 was changed.

The PDF was rebuilt: 43 pages (39 before), no undefined reference, no overfull box.

## 2026-11-30: the sub-ladder note folded in; independent checkers recorded

Sources: `notes/sub_ladder.tex`, `notes/SUB_LADDER_SCOPE.md`, `notes/scripts/` (study of
2026-11-29) and `lean/CHECKERS.md` (runs of 2026-11-30, 03:05 to 06:46 UTC). Nothing under
`lean/` was edited. Not committed.

Added:

- Section 8, "Single-prime sub-ladders and the height of a jet" (`sections/05c-subladder.tex`),
  placed after "Formal verification" and before "What the geometry does and does not do",
  which is now Section 9 (comparison 10, notes 11). Contents: the objects (Lean definitions);
  Lemma 8.1 (regrouping by primes; the seven declarations counted on 27 November and two
  more); Lemma 8.2 (three rates); the passage from the deduction to the ramp with Lemma 8.3
  (deduction identity, `mul_tsum_deductionAt`); Proposition 8.4 (the centring term of the
  ladder equals the archimedean jet size log(y!/Omega^y), up to terms without primes);
  Corollary 8.5 (long rows); a list of what the ladder does not carry, with the regrouping
  into local terms that fails (h_3 = -604.2). Every item carries one of the labels theorem /
  identity / import / analogy, defined at the head of the section.
- Notation of the note brought to the paper's: v_p = v(pi_p) for eps_p (as in pairing (e)),
  r_p for rho_p (rho is a pole in Section 6), St(y) for mu(y) (mu is the ladder measure),
  M_D for M (M is a Gram matrix and a transform), n, n' for u, u' (u is the error unit),
  beta for the multi-index mu, [-p^e].tau for the partner, "residue / non-residue modulo d"
  beside split / inert.
- Relative to the note, two things are new in the section: Lemma 8.1 is proved in the paper
  (it was cited from an unreleased manuscript), and Lemma 8.3 states the deduction identity in
  the generality of the Lean declaration (three counts per place and the term e = 0 for
  p = d), with its proof; the note gave the mechanism for one row only.
- Section 9.2: Table 5, "the measured reach, with the status of each part", and two
  paragraphs. Machine-checked in TwinLadder: 26 declarations, 816 lines (0.28%, 0.42%),
  unchanged. With Lemma 8.1 (a)-(e): 33 declarations, 944 lines (0.49%). With Lemma 8.3,
  Corollary 8.5 and Lemma 8.1 (f): 38 declarations, 1,058 lines (0.41%, 0.55%). The 242
  added lines are text only. No Import is removed and no theorem of the theta-derivative
  part is replaced.
- Section 7.3: five rows in the table of statements, each "text only, numerically checked";
  a paragraph in "Coverage" and limit (L7) saying that Section 8 is not formalised.
- Section 7.5, "Independent checkers", with Table 3: accepted on both grh-lean and TwinLadder:
  leanchecker (per module), leanchecker-paranoid, leanchecker --fresh, nanoda_bin 0.4.19,
  con-leche --verified, con-ron --verified, leanchecker --from-export; no verdict: lean4lean
  (cannot read the compiled files; on the export stopped at 60 GiB); not run: Comparator,
  con-leche --compare; a stand-in statement comparison (not Comparator) accepted.

Updated to the new figures and to the checker runs: abstract, thanks and date line, Section 1
(status), Section 2 (item 4 of the statement list; a paragraph "Outside the chain"), (G1)
and pairing (e) in Section 9, "Three depths of the cut" and "The answer to the question of
the title" in Section 9.2, Table 6 and the closing paragraph of Section 10, (L2), (N1) and
two items of Section 11.2, Appendix B (pointer to the sub-ladder script). The sentences
"independent proof checkers were not run" are replaced by what was run.
`MAPPING.md`: a dated note correcting "the identities are all on the prime-sum side".
`notes/sub_ladder.tex`, `notes/SUB_LADDER_SCOPE.md`: a dated header line each; otherwise as
written.

Checks: `notes/scripts/sub_ladder_checks.py` run again under an 8 GB memory cap: 14 checks,
0 failed, output identical in length to the stored log.

The PDF was rebuilt in place: 39 pages (32 before), no undefined reference, no overfull box,
no LaTeX warning; the build directory was removed.

Not reconciled:

- The declaration total: `notes/scripts/count_lines.py` finds 9,220 declarations in `src/New`,
  the reader's edition 9,190; the shares use 9,190. The same script gives 127 lines for the
  seven declarations of Lemma 8.1 (a)-(e), the count of 27 November 128; the table keeps 128
  so that 944 and 1,058 agree with the earlier record (with 127 the totals are 943 and 1,057,
  and the shares are the same to two decimals).
- The count of "replaced" for the twelve declarations of Section 8 means "the statement has a
  handwritten proof in the paper". The proofs of the Imports use these declarations inside
  grh-lean, so none can be deleted from the development.
- The Lean statements quoted in Section 8 were read as source text; nothing was compiled for
  that section, and its statements have no Lean counterpart in TwinLadder.
- Section numbers: the Lean docstrings and `lean/README.md` cite draft numbers (see the entry
  of 26 November); the shift of Sections 8 to 10 by one is not reflected there.

## 2026-11-26: the paper brought into agreement with its Lean formalisation

Source of the corrections: `lean/FINDINGS.md` (F1 to F7), read against the Lean files in
`lean/TwinLadder/`, `lean/README.md`, `lean/CHECK_OUTPUT.txt`, `lean/COUNT_OUTPUT.txt`. Nothing
under `lean/` was edited. Section and statement numbers below are those of the rebuilt PDF; the
Lean files and FINDINGS.md use the numbers of a draft in which the Status section was not
numbered (their "Theorem 5.2" is Theorem 6.2 here, their "Corollary 5.5" is Corollary 6.6, their
"formula (5.1)" is the formula for M(s) in Lemma 6.1, their "Lemma 2.6" is Lemma 3.5).

Corrections applied:

- F1, Theorem 6.2 (two-rail criterion). Statement given in the form of `two_rail_function`
  (no sign conditions on C, K, tau_0; (T2) and (T3) as limits of (z - rho) M(z)). Proof
  rewritten to the argument that Lean checks: (T1) extended to the half-line tau > 0 with a
  larger constant (`exists_majorant`); positive measure; the two inequalities for the
  derivatives at sigma and sigma + i omega; two facts on Taylor series and poles; the infimum
  theta of the abscissas to the right of which there is no pole. The two cases, the error term
  E_N, the countability argument and the Cauchy estimates with a subtracted principal part are
  gone. Figure `figures/fig-centres.tex` redrawn for the new proof.
- F2, Corollary 6.6 (zeta). Now in two parts; part (ii) is Mathlib's `RiemannHypothesis`,
  including the zeros with Re s <= 0, with the step through the functional equation as in
  `zeta_zeros_on_line`. Classical fact C4 extended by part (ii) (functional equation of zeta,
  poles of the gamma factor, zeta(0) = -1/2). Corollary 6.5 proof written as in `zeros_on_line`.
  The closing paragraph on the Mathlib forms ("were not compared") replaced by Section 6.6, the
  comparison made by the type checker.
- F3, Remark 6.3 (a). "Is the special case" with growth exponent a = beta + 2 and K = |C_E|;
  the built-in residue hypothesis of `IsPolar` stated. Parts (b), (c) rewritten for the new proof.
- F4. The eight intermediate statements with the types of grh-lean declarations, and the two
  that differ (`floor_step` constant, `isPolar_centredResponse` hypothesis d != 2), are listed
  in Section 7.3 (the eight) and noted at the statements (the two).
- F5. Deviations of the Lean proofs noted at Proposition 5.1, Lemma 3.5, Theorem 5.6, Lemma 6.1.
  Lemma 3.5: machine-checked form of (ii) is |det M| <= prod |M_ii|; (i) is machine-checked for
  the two rails only; marked in the lemma. Lemma 6.1: formula for M(s) machine-checked for
  Re s > 2; the range 1 < Re s <= 2 marked as text only. Proof of Theorem 6.4 now uses the growth
  exponent a = beta + 2 and treats real x > 1 by C1 (i), as the Lean proof does, so that it uses
  the formula for Re s > 2 only.
- F6. The finite-dimension instance of the target forms is counted among the Imports as J8 (j)
  ("ten lemmas"); (O2) and step 1 of Proposition 5.2 refer to it. New Section 4.4 lists the
  other grh-lean declarations referenced by the Lean proofs. The formal versions of the
  Classical facts are named in Section 4.5.
- F7. Note after the list of Imports and in Section 7.4: Import J6 depends, inside grh-lean, on
  grh-lean's own proof of the transform formula and of the floor step; J4 on its own Hadamard
  inequality.

Added:

- Section 7, "Formal verification": what was compiled (Lean v4.35.0, Mathlib pinned by grh-lean,
  grh-lean commit 72fead10 built from source), the five final statements and their types, a
  table from every numbered statement to its Lean declaration or "text only", the build and
  axiom lines verbatim, the dependency check with the 31 grh-lean theorems referenced, sizes
  (2,226 lines and 103 declarations against 1,567 lines and 68 declarations), limits.
- Abstract, thanks, Section 1, Section 2, Section 7 (geometry, now 8), Section 9 (comparison),
  Section 10 (status and what was not checked) updated: the reduction is machine-checked; the
  paper does not state in its own voice that the Riemann Hypothesis is proved.
- `MAPPING.md`: two sentences on pairing (a3) updated to the new proof.

The PDF was rebuilt in place: 32 pages (26 before), no undefined reference, no overfull box.

Coverage of the table: 17 numbered statements with proofs; 15 machine-checked as stated; 2
machine-checked in a narrower form with the rest in the text only (Lemma 3.5, Lemma 6.1); none
text only as a whole. The one remark is text only.

Not reconciled:

- Numbering. The Lean docstrings, README.md and FINDINGS.md cite the paper by draft numbers
  that no numbering of the paper reproduces exactly (for example "Thm 5.3" for the criterion
  and "Remark 5.3 (a)"). The paper keeps its numbering; Section 7.3 gives the concordance.
- Job count. `lean/CHECK_OUTPUT.txt` has "Build completed successfully (9859 jobs)"; the
  independent clean build reported 9858 jobs. Both are quoted; the log of the independent
  build is not in `lean/`, and the difference was not traced.
- Line count. 2,226 is the count of `count.py` (eleven files, without `Setup.lean`); `wc -l`
  gives 2,215 for the same files.
- The appendix ledger (38 entries, generated) was not regenerated; the Lean text of J8 (j) is
  quoted in Section 4.3 from the source file and is not a ledger entry.
