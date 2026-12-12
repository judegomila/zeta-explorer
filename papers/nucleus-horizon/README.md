# A heavy nucleus, a horizon, and the twin ladder

> **Status (11 December 2026, version 5; corrects version 4).** Draft. A physical analogy model with exact dictionaries and numerical
> comparisons. It is not a proof of the Riemann Hypothesis, not evidence for it and not a physical derivation
> of it; the equivalences with the Riemann Hypothesis that it uses are classical. Prepared by an AI system
> (Claude) under the author's direction. No person has checked it. Refereed in part by a second AI pass
> (`REFEREE.md`), not by a person.
>
> **Version 5 corrects version 4 in three places** (the verdict that the model is lossless where a horizon
> absorbs; statements that read the bridge thickness as a distance to a horizon; one number, the heat-flow
> collision time of the zeros 9 and 10). They are listed first under "Version 5" below. Version 4 corrected two
> statements of version 3 (the finite-height variance formula; the novelty wording on the maxima constant).

Author: Jude Gomila.

## What is here

| path | what |
|---|---|
| `nucleus-horizon-twin-ladder.pdf` | the paper, 186 pages, version 5 of 11 December 2026 (corrects version 4) |
| `From_Nucleus_To_Horizon.pdf` | standalone copy of Section 14 ("From one nucleus to a horizon"), 30 pages, version 5 (text of the section unchanged; rebuilt so that its references into the paper carry the section numbers of version 5) |
| `main.tex`, `sec_*.tex`, `v2_*.tex`, `refs.tex`, `From_Nucleus_To_Horizon.tex`, `figs/` | LaTeX sources and figures |
| `scripts/` | 292 scripts, one subdirectory per section of the paper; `scripts/README.md` maps each script to its output and to the figure, table or number it produces |
| `data/` | 339 small result files written by the scripts (JSON, CSV, text, a few arrays below 2 MB) and two lists (`OMITTED_FILES.txt`, `PUBLIC_INPUTS.sha256`) |
| `REVISION_NOTES.md` | what was changed in each revision and what was not done; for the revisions of 2, 6, 7 and 11 December 2026 it lists every changed passage, before and after |
| `REFEREE.md` | report of the internal referee pass of 1 December 2026 on Sections 15 to 17 (a second AI pass, not a person): no fatal error, nine serious and fifteen minor points, all applied |
| `ANSWERS.md` | short answers to the questions that led to Sections 15 to 18, with a correction of 2 December 2026 |

Size: 29 MB (data 16 MB, figures 5.8 MB, PDFs 4.4 MB, scripts 1.8 MB). No file is larger than 5 MB: the paper is
3.7 MB (4.9 MB in version 4), because its PNG figures are embedded with palettes of at most 256 colours; see
"Build" below.

## What the paper is

A model in which the two-rail (twin-ladder) system built from the Riemann xi function is compared, statement
by statement, with a heavy nucleus (U-238 resonances), with a horizon, and with related systems. Every
connection carries a label: THEOREM (with reference or proof), IDENTITY (checked numerically, digits stated),
EQUIVALENT TO RH (a classical equivalence), NUMERICAL OBSERVATION, ANALOGY (with the place where it stops) or
SPECULATION. All zeta computations are at heights where the zeros are verified to be on the line, except two
blocks of A. M. Odlyzko's zeros near the 10^21-st and 10^22-nd zero, used for spacing statistics and for counts
of maxima only; nothing
here tests the Riemann Hypothesis. The paper does not state in its own voice that the Riemann Hypothesis is
proved.

Section 1.5 of the paper reports the status of the Lean proof as of 24 November 2026 from the sources it cites;
Section 1.6, added in version 2, gives the record as of 1 December 2026 (not re-read against its sources for
versions 3 to 5):

**Verification record (version 2, 1 December 2026).** Two Lean artefacts are to be kept apart. *(i) Alpöge's release* (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; the statement meant is Mathlib's `RiemannHypothesis`, and the criteria named are reproduced compilation, comparison of the statement by Comparator and by `con-leche --compare`, and acceptance of the exported proof by Lean's kernel, `con-leche`, `con-ron` and third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued before `grh-lean` existed and says nothing about it. The checks of all five final theorems of that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland (MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and `nanoda`, by M. O. Rubinstein (Waterloo; 21 November 2026). *(ii) `grh-lean`* (L. Sernau and colleagues at Anthropic, with Claude; after Alpöge; one commit, `72fead10`, 25 November 2026; a readable and a compact edition), the development that the present documents follow in its readable edition. Its README says: "The proof has passed machine checks only ... No mathematician has read it through, and no paper comes with it"; no maintainer has replied to any of the eight issues opened on the repository up to 30 November 2026. Independent checks of `grh-lean`: Sutherland's second page reports, for both editions and the same five theorems, compilation, the axioms `propext`, `Classical.choice`, `Quot.sound` only, kernel replay of every module, and `lake comparator --paranoid` (Lean v4.35.0) ending with "Your solution is okay!"; for the readable edition that run finished on 26 November 2026 on one machine and includes `lean4lean`, which accepted the readable export on the same day with 332 GB of memory (on a second machine with 128 GB it was stopped without a verdict). Rubinstein's second page (26 November 2026) reports `lake comparator --paranoid` on the compact edition, run without the sandbox. *Our own runs*, beside these: an offline build of commit `72fead10` (readable edition) on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official replay tool `leanchecker` (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both `grh-lean` (readable edition) and the package `TwinLadder`; our `lean4lean` run gave no verdict (stopped at 60 GiB of memory), and we did not run Comparator, so for `TwinLadder` neither of these two checks has been done. No human referee report on the mathematics has been published, for either artefact. Each sentence above reports what named programs accepted or what named persons state; the present document does not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 November 2026): <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; <https://math.mit.edu/~drew/grh/> and <https://math.mit.edu/~drew/shortgrh/>; <https://mrubinst.github.io/grh-lean-verification/> and <https://mrubinst.github.io/grh-lean-compact-check/>; <https://github.com/lsernau/grh-lean> (README and issues); our record: `papers/geometric-v2/lean/CHECKERS.md`.

## Version 5 (11 December 2026): changes since version 4

Version 4 (164 pages, 7 December 2026) is replaced in this folder and stays in the history of the repository.
No release, tag or release asset was created or changed for version 5.

### CORRECTIONS to version 4

1. **The horizon verdict: "the model is lossless where a horizon absorbs".**
   *What version 4 said* (as did version 3). Abstract: "The exterior of a horizon absorbs (greybody factors
   computed) and the model does not." Section 17.2, to the question whether the fluid at the horizon is lossless
   like the idealised nucleus: "No for the horizon seen from outside: it absorbs. The model on the real axis
   returns all flux (|S_a| = 1) [...] It does not match the absorbing exterior". The same verdict stood in
   item 18 of the summary of findings, in row P77 of the table of tests and in row 68 of the dictionary
   ("NO COUNTERPART for the exterior").
   *What is right.* |S_a| = 1 on the real axis is the unitarity of a determinant over all channels. Every
   one-channel reading of the two-rail system with coupling b and absorption c absorbs:
   A_{b,c}(t) = 1 − |ξ(1/2+c−b+it)|² / |ξ(1/2+c+b+it)|² = 1 − exp(−∫_{c−b}^{c+b} τ_u(t) du),
   an identity (equation (86); checked to 10^−40), with complete absorption at every zero when c = b. The
   differences from a horizon are: the law of the mean (a power of t against one exponential step per mode);
   the lines at the zeros; the fate of the absorbed flux (the other channels of a determinant; the model has no
   interior); and A(0) > 0, a non-zero absorption at zero frequency. "A black hole is the strong-overlap limit
   of the model" is an analogy that holds only for the absence of resolved lines.
   *Why.* The earlier answer compared the determinant S_a with a one-mode transmission. It was written before
   the bridge thickness was read as uniform absorption (Section 18.5, version 3) and was not revised then.
   *What did not change.* The unitarity of S_a as a formal analogue of an assumed unitary evaporation; no
   information on the zeros passes in either direction; 0 < A ≤ 1 is a theorem for max(b, c) ≥ 1/2 and, for all
   b, c > 0, equivalent to the Riemann Hypothesis and not asserted. No theorem, identity or number of the
   earlier sections changed.
   *Where the text changed.* Abstract, item (10); summary of findings, item 18; Section 17.2 (answer and items
   (i), (ii)); Section 17.8, summary item 3; row P77 of the table of tests; row 68 of the dictionary; Section
   6.7 (one item added). Nine further passages were brought into line without a change of verdict. The
   corrected verdict is stated in Section 20.6.

2. **The bridge thickness read as a distance to a horizon.**
   *What version 4 said.* Section 17.6: "Its only inward parameter is the thickness a." Table 28 (interior):
   "the double pole of V is at a = 0, the 'horizon', not deeper", a row "a = 0 as the bifurcation surface"
   (label ANALOGY), and "a is not a distance" without a test. Sections 21.5 and 22.6 of version 4 (class B,
   every statement labelled SPECULATION and refuted as a map) read σ = 1/2 + a as a proper distance,
   σ = ℓ/ℓ_H.
   *What is right.* The thickness is not a distance to a horizon. At proper distance d from a horizon the local
   temperature is 1/(2πd) (Rindler form). Three temperature-like quantities of the model demand three
   different distances: the standard deviation of the time delay gives d = a/(π√2) at small a; the temperature
   1/(1/2 + a) of the prime gas gives d = (1/2 + a)/2π, which is finite at a = 0; the boost temperature 1/2π
   of the gamma factor gives d = 1 for every a. In addition the positions of the resonances do not depend on a,
   and thinning the bridge lowers the mean absorption, where a horizon is approached toward complete
   absorption (Section 21.7).
   *Why.* Version 4 denied the reading in one row and used the words "inward" and "horizon" for the thickness
   in others; no consistency test had been made. The test fails.
   *What did not change.* The labels of these passages (ANALOGY; SPECULATION, already refuted as maps); each
   now cites the failed test. It follows also that the model has no natural temperature: the value β = 1 of the
   prime gas weights log n and the dilation temperature 1/2π weights the frequency (Section 20.2).
   *Where the text changed.* Section 17.6 (answer); Table 28 (three rows); row 72 of the dictionary; Section
   23.5 and Section 24.6 (the former 21.5 and 22.6); Section 6.7 (one item added).

3. **One number: the heat-flow collision time of the zeros 9 and 10.**
   *What was public.* Version 4 of the paper did not quote this number. The site in this repository recorded
   −1.8837 as the exact time at which the zeros 9 and 10 (heights 48.005151 and 49.773832) collide under the
   backward de Bruijn–Newman heat flow.
   *What is right.* −1.877909073 (−1.877909072972535 from Newton iteration on the double zero of the exact H_t
   at 50 digits with two quadrature rules; a bisection agrees to 10^−17, two extrapolations to 10^−7). The
   computation was run again for this release and reproduces the value.
   *Why.* The stored value is for the same definition and the same pair and is not reproduced; it is low by
   0.0058. Probable cause, not verified by running the site's program: near the double zero the function is
   3.2 × 10^−18 while the terms of the quadrature sum to 0.06, so that its sign is not resolved in double
   precision. No local approximation gives −1.8837 either (two bodies −1.5641; eight bodies −1.785).
   *Where.* Section 21.3; row P106 of the table of tests. The key-results page of the site gives −1.877909 and
   records the difference; the other site files that carry −1.8837 are not changed by this release.

Each changed passage is listed, before and after, in `REVISION_NOTES.md` (entry of 11 December 2026).

### Additions

- New Section 20, "The horizon as an absorber: Kirchhoff's law, greybody factors, and echoes within the model"
  (`sec_q_absorber.tex`). The absorption identity above, its mean (a constant M(b,c) times (t/2π)^(−2b); an
  estimate on the diagonal) and its ripple; emission by Kirchhoff's law as a definition, with no natural
  temperature; greybody factors of a Schwarzschild hole recomputed for spins 0, 1, 2 (Hawking powers within
  0.2 per cent of the published values); the reflection as a product of one cavity per prime, so that a pulse
  returns as echoes at the delays log n with amplitude n^−(1/2+c−b) Π_{p|n}(1 − p^−2b) (an identity within the
  model for c − b > 1/2; measured 0.1228 against 0.1232 at n = 2); as a statement about gravitational waves
  this is SPECULATION (no unit of time, no derivation, published searches null); the membrane; the corrected
  verdict; the Klein surface of the Observatory and its puncture (one identity on the seam, two analogies, two
  statements without counterpart).
- New Section 21, "Motion: the heat flow of the zeros, thickness as heat time, and what does not resemble infall
  or spin" (`sec_r_motion.tex`). Nothing moves in the model. Under the de Bruijn–Newman flow the zeros obey a
  first-order law without inertia; forward they drift inward at speed π/4 (measured −0.7809 against −0.7854 at
  t = 1) and equalise their gaps; backward, pairs collide and leave the line (Table 38: the next pairs to
  leave). The thickness is a heat time, t = 2a²: for t > 0, H_t(2T) = (4√(πt))^−1 ∫_0^∞ A_a(T) e^(−a²/t) da
  exactly, and the levels of the model follow the heat flow to fourth order in a (Proposition 21.1). The time
  delay is not a dwell time at a horizon; the Rindler test of correction 2; for complex characters the time
  delay has an exact odd part (an analogy with the azimuthal number of the modes of a rotating hole; no
  superradiance, no second horizon, no ergoregion); tracers.
- Table of tests: 99 to 113 rows; dictionary: 84 to 94 rows; the former Sections 20, 21, 22 are now 22, 23, 24.
  Seven figures (21 to 27), two tables (38, 39), ten numbered equations (86 to 95) and 21 bibliography entries
  added.
- 28 scripts added under `scripts/sec_q_absorber/` and `scripts/sec_r_motion/` (`scripts/README.md`); their
  outputs are not stored. Run again on 11 December 2026 from this copy of the scripts, with every compared
  number reproduced to the digits printed in the paper: the residuals of the absorption identity (at most
  3.4 × 10^−41 and 4.9 × 10^−41, against 10^−40 and 5 × 10^−41 quoted); the echo amplitudes (0.12275 measured,
  0.12315 predicted at n = 2); the forward drift (−0.39052, −0.78090, −1.56111, −3.89637 at t = 0.5, 1, 2, 5);
  the first zeros of the character mod 5 (+6.183578, −4.132904); the first eight rows of Table 38 and the count
  of 29 pairs; the collision time of correction 3 with its nine local approximations. Not run again: the scripts
  for the measured means and ripples, the emissivities, the greybody factors, the lower block of Table 38 and
  the figures. The table is in `REVISION_NOTES.md` (addendum of 11 December 2026).
- Section 1.6 has a paragraph "Changes since version 4"; date line and PDF title field say version 5.
- `From_Nucleus_To_Horizon.pdf` was rebuilt: the text of Section 14 did not change, but the copy of version 4
  would cite the limiting temperature, the fluid and the strings as Sections 20, 21, 22, which are 22, 23, 24
  in version 5. 30 pages (28 before; the difference is the longer list of references).
- The PDFs are built with copies of the PNG figures that have palettes of at most 256 colours ("Build" below).

No theorem, identity or equivalence of the earlier sections was changed, and none of the additions gives
information on the location of zeros or is evidence for or against the Riemann Hypothesis. Nothing is a
statement about real black holes beyond the established physics quoted. Sections 20 and 21 and the three
corrections were prepared by an AI system from two studies of 8 December 2026; no second AI pass and no person
has checked them. Several statements of the literature in them are marked "from memory" in the paper.

## Version 4 (7 December 2026): changes since version 3

Version 3 (145 pages, 3 December 2026) is replaced in this folder and stays in the history of the repository.
No release, tag or release asset was created or changed for version 4. Three statements of version 4 are
corrected in version 5 (above). Section, equation and table numbers in this part are those of version 4; in
version 5 the former Section 20 is Section 22 and equation (87) is (97).

### CORRECTIONS to version 3

1. **The finite-height variance formula for the time delay, bridge thickness a < 1/2.**
   *What was wrong.* Versions 1 to 3 gave the variance of the time delay at height t as
   4V(a) − (t/2π)^(−2a)/(2a²) (in the text also as a prime sum cut at n ≤ t/2π plus (L/a)(t/2π)^(−2a), and,
   rounded for a ≪ 1/L, as L/a − L², with L = log(t/2π)). The coefficient 1/(2a²) is inaccurate.
   *By how much.* On the zeros numbered 1,000,001 to 2,000,000 the old form is low by 0.61, 0.52 and 0.065 per
   cent of the measured variance at a = 0.05, 0.1 and 1/4 (68, 47 and 9.5 standard errors), and by up to
   0.97 per cent on two lower windows of the same table.
   *What replaces it.* 4V(a) − C(a) (t/2π)^(−2a) with C(a) = −2 ζ(1−2a) ζ(1+2a) A(2a), where A is an Euler
   product (equation (87), Section 20.3); 1/(2a²) is the leading term of C(a) at small a. On the same zeros it
   agrees with the measurement to 6 parts in 10^5 with no free parameter.
   *Its status.* Conjectural. It is a formula of the literature (Conrey and Snaith, from the ratios conjecture
   of Conrey, Farmer and Zirnbauer; found heuristically by Bogomolny and Keating), stated there for a < 1/4 and
   used here up to a < 1/2 as an extrapolation. It is not a theorem and not a result of this paper. The
   agreement was found after the registered prediction (the old form) had failed, so it is post hoc.
   *What did not change.* The limit 4V(a) at infinite height and its proof (Proposition 20.3); the expansion of
   V(a); the leading-order form L/a − L² for a ≪ 1/L. Two table columns computed from the old form were
   recomputed (Tables 12 and 39; changes up to 1.2 per cent of the variance).

2. **The novelty wording on the maxima constant √5/π = 0.712.**
   *What was said.* Version 3 listed "the constant (68)" of the maxima law (the number of maxima of the time
   delay per resonance width tends to √5/π) among "what is new in this section" in Section 14.9, and said in
   Section 14.10 that the companion value 0.551 for a fluctuating cross section "was not compared with the
   literature".
   *What the literature shows.* The autocorrelation function of the time delay from which the constant follows
   is published: Shushin and Wardlaw (1992), in a scattering model whose poles are the zeros of zeta, and then
   Lehmann, Savin, Sokolov and Sommers (1995) and Vallejos, Ozorio de Almeida and Lewenkopf (1998). The number
   √5/π as a density of maxima is published for the conductance of quantum dots, whose correlation function has
   the same form: Barbosa, Hussein and Ramos (2013). The cross-section constant 0.551 is the classical value
   reported as that of Brink and Stephen (1963), and the value for one transfer function is that of Schroeder
   and Kuttruff (1962) in room acoustics.
   *What follows.* The value 0.712 for the time delay is an immediate corollary of published results (Rice's
   formula applied to a published correlation function). It is not new theory. No source was found that states
   it for a time delay; that is a negative search result, not a proof of absence.
   *Where the text changed.* The abstract; item 20 of the summary of findings and its item on the path in mass;
   Sections 13.5, 14.7, 14.9, 14.10 and 19.8, rows P56 and P97 of the table of tests, rows 18, 80 and 81 of the
   dictionary. What the paper still states as its own: the identification of the time delay of the model with
   the equal-weight observable of the class, the corrections for overlap, number of ports and grid, and the
   counts on zeros and L-functions.
   *How the attributions were checked* (7 December 2026, web search): Barbosa, Hussein and Ramos: the text of
   arXiv:1306.5157 read. Shushin and Wardlaw: the publisher's abstract, and the form of the function as quoted
   in B. Eckhardt, arXiv:chao-dyn/9303013; the article itself not read. Schroeder and Kuttruff: the deposited
   abstract. Brink and Stephen: bibliographic record only; the content is reported as stated by Dietz, Richter
   and Samajdar (2015), whose text was read; the 1963 letter was not read.

Each changed passage is listed, before and after, in `REVISION_NOTES.md` (entries of 6 and 7 December 2026).

### Additions

- New Section 19, "Is anything here measurable? A search for predictions in experimental data"
  (`sec_p_real_data.tex`, 12 pages). Answer: the model has no model-specific connection to experimental data,
  because every number that comes from the primes is in the model's own variable, with no map to physical units.
  - A prime-power comb in the primordial power spectrum, which is a template without a physical derivation,
    tested with a Boltzmann transfer (CAMB with lensing), the Planck plik_lite covariance, the ΛCDM and nuisance
    parameters projected out, ACT DR6 and SPT-3G added, 5000 simulations per scan, a comb-specificity statistic
    and a replication registered in advance: null. Planck global p = 0.43; joint p = 0.52; no preference for
    companions at prime ratios, p = 0.38; a Planck polarisation fluctuation of 5.35 standard errors does not
    replicate in Planck temperature or in ACT with SPT; 95 per cent limits on the amplitude from 0.0012 to 0.020
    depending on a and on the scale. An earlier crude look gave the same verdict. No outcome of this test is a
    test of the model.
  - The maxima constants of the universality class, with corrections: 0.712 per width for the equal-weight time
    delay, 0.561 for one cross section, 0.869 for the group delay of one transfer function, and a formula for
    the number of ports. Counts registered in advance on public room and reverberation-chamber data (orthogonal
    class): the group-delay count within −1.5 to +2.5 per cent of the registered value in ten bands; the ratio
    of the two counts in the chamber 1.432 ± 0.013 against 1.434; 9 of 15 usable bands consistent; two classroom
    bands 10 per cent high against the single-width value; one test on summed energy 25 to 35 per cent below all
    registered alternatives, unexplained. These are tests of a universality class and not of the zeta model.
    For the constant 0.712 itself no public data exist; an experiment is described.
  - The control on a table of zeros that led to correction 1.
- Table of tests: 91 to 99 rows; dictionary: 79 to 84 rows; the former Sections 19, 20, 21 are now 20, 21, 22.
  Four figures (17 to 20), three tables (35 to 37) and 24 bibliography entries added.
- 51 scripts and 2 result files added under `scripts/sec_p_real_data/` and `data/sec_p_real_data/`
  (`scripts/README.md`). The third-party data sets of Section 19 are cited with what is needed to fetch them
  and are not stored.
- Section 1.6 has a paragraph "Changes since version 3"; date line and PDF title field say version 4.
- `From_Nucleus_To_Horizon.pdf` was rebuilt, because its source `sec_k_path.tex` changed with both corrections:
  28 pages (26 before; the difference is the longer list of references).

No theorem, identity or equivalence was changed, and none of the additions gives information on the location of
zeros. Section 19 and both corrections were prepared by an AI system; the first of the three studies behind
Section 19 had a second AI pass that recomputed its central numbers, the two later ones had none; no person has
checked any of it.

## Version 3 (3 December 2026): changes since version 2

Version 2 remains available, unchanged, at the tag `papers-2026-12-01-v2` (with the correction of 2 December 2026
in the history of this repository). Two statements of version 3 are corrected in version 4 (above).

- New Section 15, forces and strings (`sec_l_forces.tex`): the forces that bind U-238 give a self-adjoint
  Hamiltonian, hence one lossless channel; for the zeta function losslessness is the statement to be proved and
  the forces have no counterpart. Two classical identities connect string amplitudes with bridge factors and
  with the rungs of one prime; five candidate connections from strings to the ladder were tested and none
  survived.
- New Section 16, surface tension (`sec_m_surface.tex`): the author's work of April 2026 re-examined (the count
  of 2 pi per zero is the argument principle; five recorded numbers or claims are false as stated or not
  reproduced); the two-rail system has no surface energy in five places examined.
- New Section 17, Hawking radiation and black-hole statistics (`sec_n_hawking.tex`): the Planck factor and the
  gamma factor as restatements; greybody factors; pairing has no counterpart; effective number of rungs;
  quasi-normal modes; spacing statistics of ten actinide targets and of the Sachdev-Ye-Kitaev (SYK) model for
  20 to 32 fermions against the zeros.
- New Section 18, open-channel SYK study (`sec_o_syk_open.tex`): one decay channel, and then M channels, opened
  in the SYK model (16 to 32 fermions) and compared with the two-rail system.
- The corrected reading of the bridge thickness (Section 18.5), applied in 67 passages of the earlier text: the
  function class (one-channel R-functions) is unchanged; the thickness is uniform absorption, the same on every
  level (equivalently the limit of infinitely many weak channels), and not the coupling of each level to one
  channel. Its nuclear counterpart is the radiative width, by analogy, not the neutron width.
  `REVISION_NOTES.md` lists each passage before and after.
- The corrections of the internal referee pass of 1 December 2026 (`REFEREE.md`) are applied to Sections 15 to 17.
  Section 18 was not refereed.
- Table of tests: 61 to 91 rows; dictionary: 54 to 79 rows; the former Sections 15, 16, 17 are now 19, 20, 21.
- Section 1.6 has a paragraph "Changes since version 2"; date line and PDF title field say version 3.
- `From_Nucleus_To_Horizon.pdf` was rebuilt, because its source `sec_k_path.tex` changed in one table row
  (the reading above): 26 pages (24 before; the difference is the longer list of references).
- 37 scripts, 48 result files and 8 figures added for the four sections (`scripts/README.md`).

No theorem, identity or equivalence of the earlier sections was changed, and none of the additions gives
information on the location of zeros.

## Version 2 (1 December 2026): changes since version 1

Version 1 (released 30 November 2026) remains available, unchanged, at the tag `papers-2026-11-30`.

- New Section 1.6 (`v2_record.tex`): the changes, the verification record above, a sentence on the two editions
  of `grh-lean` (the paper quotes neither), and a list of related expositions of the Lean proofs in two groups
  (available before the first release of 30 November 2026, with the date each first appeared; came to our
  attention after), without evaluation or claim of priority. The paper is not an exposition of those proofs.
- Title page: version line. PDF metadata of both PDFs: title and Author "Jude Gomila" (empty in version 1).
- No other sentence, formula, number, table or figure was changed; 108 pages (106 in version 1).
  `From_Nucleus_To_Horizon.pdf` (Section 14): 24 pages, text unchanged.

Correction (2 December 2026), in `v2_related.tex` and `nucleus-horizon-twin-ladder.pdf`: the list of related
expositions in Section 1.6 named Baiying Liu in group (b), without a title and under the address of the companion
text. The entry is now in group (a): Baiying Liu, *On a complete written proof of the Riemann Hypothesis*,
603 pages, arXiv:2611.38136v1 (27 November 2026); it follows the readable edition of `grh-lean` and treats the
zeta function; its companion on Dirichlet L-functions (698 pages) was first posted at
`hexagonmath.org/2611.01218` and has been version 2 of the same arXiv identifier since 1 December 2026. The PDF
was rebuilt and now has 109 pages (108 before); no other text was changed. `From_Nucleus_To_Horizon.pdf` does not contain the list and was not rebuilt.

## How it was produced and checked

Text, computations and figures were produced by an AI system under the author's direction, revised after two
internal (AI) referee reports, and extended in later revisions (`REVISION_NOTES.md`). Sections 15 to 17 were
refereed on 1 December 2026 by a second AI pass, not by a person (`REFEREE.md`: scripts rerun, numbers rederived
by hand, corrections applied); Section 18 and the corrected reading of the bridge thickness were not refereed.
Section 19 (version 4): the central numbers of the first study were recomputed by a second AI pass; the numbers of
the two later studies (the comb on three experiments; the maxima constants and the counts on public data) are
quoted from their reports and had no second pass; the variance rows behind correction 1 of version 4 were
recomputed for the paper with a separate program (`scripts/sec_p_real_data/variance_zeros.py`).
Sections 20 and 21 (version 5): the numbers are those of two studies of 8 December 2026; eleven of their scripts
were run again on 11 December 2026 and reproduce the numbers compared (list under "Version 5" above); the
remaining numbers were not recomputed, and the sections had no second pass.
On 30 November 2026,
44 scripts were rerun from the repository copy and wrote output byte-identical to the stored files; the list
is in `scripts/README.md` ("Tests of 30 November 2026"); the tests of the scripts of Sections 15 to 18 are
listed there under the sections.

## Limits

- No person has read the paper or run the scripts.
- Numerics are floating point at 30 to 60 digits or ball arithmetic as stated per section; they are not
  interval-certified unless the section says so.
- The long generators were not rerun at full size.

## What is not in this copy, and how to obtain it

- Intermediate arrays (155 files, about 75 MB): listed in `data/OMITTED_FILES.txt`; each group is regenerated by the
  script named for it in `scripts/README.md` (run times are given there).
- Run logs (187 files, and 18 of Sections 15 to 18).
- Of Sections 15 to 18: the eleven extracts of ENDF/B-VIII.0 for ten actinide targets and U-238
  (`data/sec_n_hawking/endf_mf2/*.csv`; third-party data, fetched and parsed by
  `scripts/sec_n_hawking/fetch_endf.py` and `parse_endf_mf2.py`), one regenerable array
  (`data/sec_o_syk_open/zeta_side.npz`), the raw SYK spectra (99 MB) and the store files of the open-channel
  runs (587 MB), which need a graphics processor to regenerate, and the intermediate files from which
  Tables 31 and 32 and the figures of Section 18 were made (the tables themselves are in
  `data/sec_o_syk_open/tables.md`).
- The working note of the open-channel study: only what was taken into Section 18 is released.
- Copies of third-party data whose redistribution terms were not established: the U-238 resonance table
  extracted from ENDF/B-VIII.0, three of A. M. Odlyzko's blocks of zeta zeros, and per-element mass and
  resonance files of the TALYS structure library (AME2020, RIPL-3). `scripts/README.md` ("Public input data")
  gives the source and the fetch or regeneration command for each; `data/PUBLIC_INPUTS.sha256` gives the
  SHA-256 of the files used in the original runs. `data/s05_nucleus/u238_basic.json`, a table of single
  ground-state values compiled by hand with a source for each entry, is included.
- The inputs above 5 MB named in `scripts/README.md` ("Input that is not stored").
- Of Sections 20 and 21: the outputs of the scripts, the working notes of the two studies (notes, answers,
  the record of the check of the collision time) and six figures that the paper does not use; the files of
  zeros that five scripts read (`scripts/README.md`, "Input that is not stored").
- Of Section 19: every third-party data set (the Planck, ACT and SPT band powers and covariances; the room,
  cavity and reverberation-chamber measurements; A. M. Odlyzko's table of the first 2,001,052 zeros and his
  blocks at greater height), the outputs of the scripts of the three studies, and the working notes of the
  studies (reports, registrations, a proposal for a measurement). `scripts/README.md` lists each data set with
  its source or DOI.

Analysis and figure scripts that read an omitted file need it regenerated or fetched first.

## Build

`latexmk -pdf main.tex` and `latexmk -pdf From_Nucleus_To_Horizon.tex` (pdfLaTeX). The standalone file takes
its cross-reference labels from the full paper; build `main.tex` first (the three steps are in the first lines
of `From_Nucleus_To_Horizon.tex`).

Figure size. Built with the files of `figs/` as they are, the paper of version 5 is 5.8 MB, above the limit of
5 MB that this repository sets for one file. The released PDFs were therefore built with copies of the 42 PNG
figures written by `scripts/common/small_figs_for_pdf.py` (`python scripts/common/small_figs_for_pdf.py figs
<directory>`, then build with that directory in place of `figs/`): each copy has a palette of at most 256
colours and is recompressed without further loss. The pixel dimensions are unchanged; the largest change of a
colour channel in any pixel of any figure is 19 on the scale 0 to 255. Reducing the pixel dimensions (to a width of 1130 pixels) was
tried first and was not used: it made many of these line plots larger as files. The paper is 3.7 MB and the
standalone section 0.9 MB. Text and formulas are not affected and remain selectable; the seven PDF figures are
embedded as they are; `figs/` holds the figures at full colour depth.

## Licence

As for the rest of this repository (`LICENSES.md` at the root): text, figures and result tables under
CC BY 4.0; scripts (`*.py`, `*.sh`) under MIT. Third-party data is not included.
