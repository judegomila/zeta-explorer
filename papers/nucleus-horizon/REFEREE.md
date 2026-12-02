# Referee report on Sections 15 to 17 (forces, surface tension, Hawking radiation)

> Released with version 3 of the paper (3 December 2026); file name without its date. This is the report of an
> internal referee pass by a second AI run (Claude), not a report by a person. It covers Sections 15 to 17 as
> they stood on 1 December 2026; Section 18 (added on 2 December 2026) was not refereed. Paths beginning with
> `referee/`, `final/` and `st/` name files of the working folder of that pass, which is not part of this
> release; `crosscheck.py` is released as `scripts/sec_l_forces/crosscheck.py` and `rerun.mjs` as
> `scripts/sec_m_surface/rerun.mjs`. The text below is otherwise as written.

Date: 1 December 2026. Scope: `sec_l_forces.tex`, `sec_m_surface.tex`, `sec_n_hawking.tex`, the rows added to
`sec_d.tex`, the abstract, `ANSWERS.md`, and the notes and scripts in this directory. The referee did not write
any of them. Nothing in this report is evidence for or against the Riemann Hypothesis.

## 1. What was done

- Rerun under the 8 GB cap, at most 4 processes (outputs in `referee/run/`): `s01_adelic`, `s02_veneziano`,
  `s03_spacings`, `s04_hagedorn`, `s05_growth`, `s06_regge`, `q1_identities`, `q3_pairing`, `q4_neff`, `q5_qnm`,
  `q26_lossless_interior`, `st_compute`, `st_compute2`, `nuclei_stats`, `final/crosscheck.py`. All outputs are
  identical to the stored ones (crosscheck: identical except the 7th digit of the first-1200-zeros variance).
- The author's two original modules (`vacuum-bubbles.js`, `surface-tension-hamiltonian.js`) were run unchanged
  (`st/rerun.mjs`) and read against the account given of them.
- Independent checks written for this report (`referee/ref_checks.py`, `referee/pu240.py`, `referee/syk_lr.py`,
  `referee/syk_small.py`; output `referee/ref_checks.json`, `referee/syk_small.out`): the Maass-Selberg identity
  with analytic derivatives (differences 1e-18 to 1e-30 at r = 3, 7.0685, 10, 25); the entropy-matching numbers;
  the zigzag threshold with pairs counted once and twice; chi-square, trend and pooled spacing ratio of the
  actinide files for full ranges and lower halves; sampling errors of the width variance; number variance per
  block of zeros; SYK long-range numbers from the stored statistics; SYK class for N = 16, 18, 20, 22 on a
  processor with the same driver (0.5295 +- 0.0012, 0.6004 +- 0.0008, 0.6738 +- 0.0007, 0.6000 +- 0.0009).
- Rederived by hand: every liquid-drop number of U-238; the Regge slope and tensions; the Hagedorn ratios and the
  coefficient 27/8; both propositions on the amplitudes and the pole spacings; the expansion in zeta(k); the
  Bethe/Hardy-Ramanujan statement; the surface tension, Laplace pressure, mode constants C_2 and the
  frequency 1.27 MeV; the Balian-Bloch coefficients; equation (surface-W); the main term of M(T); the
  one-solar-mass numbers; the gamma-function identities; the limits of N_eff; the rotated-tower numbers; the
  variance 4V(a).
- Web searches (general queries, 1 December 2026): Bulava et al. 2024 (445(3)(6) MeV confirmed; string breaking
  1.22 and 1.29 fm); Cleymans-Worku (174 MeV confirmed; the range 141 to 340 MeV not found in the abstract);
  Moretto et al. 2012 (abstract read: argues for a curvature term); the Weyl law of the modular surface (form
  N + M = (vol/4 pi) T^2 - (kappa/pi) T log(2T/e) + O(T/log T) confirmed); a_4(1970) 1967 +- 16 MeV, width 324
  MeV; rho_5(2350) 2330 +- 35 MeV, width 260 +- 70 MeV; a_6(2450) 2450 +- 130 MeV, "needs confirmation";
  Platt-Trudgian (3e12); the exponent 5/4 of the Ravenhall-Pethick-Lattimer law.

## 2. Errors

### Fatal

None. No theorem, identity or headline verdict is overturned.

### Serious

S1. "Every zeta computation uses zeros inside the verified range" (Section 17, first paragraph; abstract). False:
the Odlyzko blocks near the 1e21-st and 1e22-nd zero are at heights 1.4e20 and 1.4e21; the zeros are verified to
be on the line to height 3e12 only. Correction: the sentence now states the exception in both places and in the
data paragraph of `sec_d.tex`.

S2. Pooled transuranium spacing ratio 0.530 +- 0.012, "unitary excluded at 5.6 standard deviations". The sample
is the lower halves of the files, a choice not stated in the headline. With the full resolved ranges the pooled
value is 0.555 +- 0.012 (621 ratios, block bootstrap): 2.0 standard deviations above the orthogonal value and
3.7 below the unitary one. The difference is the upper half of the Pu-240 file (0.596; lower half 0.531; full
0.564 +- 0.016, which is 2.1 above orthogonal and 2.2 below unitary and was labelled "orthogonal"). Correction:
both numbers are given in the table, the text, the abstract, P82, dictionary row 73 and ANSWERS; the Pu-240 row
is relabelled; the selection rule is stated. The verdict (orthogonal, not unitary) stands at reduced
significance.

S3. Table of the interior and dictionary row 72: "variance 1/(8a^2) as a -> 0". Wrong by a factor 4: the
variance is 4V(a) -> 1/(2a^2) (text of the same section, and Proposition lim-var); 1/(8a^2) is V itself. The
coefficient 0.707 quoted beside it was right. Corrected in both places.

S4. (F3b) and dictionary row 58 use "thickness = 1/2 + alpha" as an identity for the rho trajectory. The
identity belongs to the amplitude of (forces-three), which needs a_1 + a_2 + a_3 = 1, that is intercept 1
(sum of alpha = -1); for rho exchange the sum is about +1.4. Correction: IDENTITY for intercept 1 only; the
rho numbers are labelled ANALOGY (text, summary, P67, row 58).

S5. "Fits to masses give a smaller value [of the curvature coefficient] or none [Moretto et al.]". The cited
paper argues the opposite (a curvature term should be kept). Correction: the sentence now says the question is
not settled and what each source does; the fitted value was not read.

S6. "The tension from the spectrum and the tension from the lattice potential agree within 3 %". True against
the conventional 0.18 GeV^2; against the lattice value cited in the same paragraph, (445 MeV)^2 = 0.198 GeV^2,
the spectrum value is 10 to 12 % lower (three to four standard errors in sqrt(sigma)). Corrected (text, row 58).

S7. Account of the earlier surface-tension work against the code.
 (a) The functional H: the record has a quadratic one-body term and does not say how pairs are counted; the
 module has |sigma - 1/2| (coded as |0.5 - 0.5|) and counts each pair once; the section printed a sum over
 rho != rho' (pairs twice) and computed with pairs once. The threshold pi/2 (t = 343) is for pairs once; for
 pairs twice it is pi/sqrt(2) (t = 106). For the module's linear term the on-line configuration is a local
 minimum at every spacing, so FALSE applies to H as recorded only. Corrected in both tables and in P70.
 (b) The ratio "0.99 +- 0.3": the author's module, run unchanged, returns 0.753 +- 0.185; the recorded number
 is not the output of the code it cites. Added.
 (c) "Free-energy minimum at 1/2": the module's own output (R cut off at 100) is largest at 1/2 (10472, 83776,
 115192, 125664). Added.
 (d) The modules' comments have the de Bruijn-Newman flow reversed (zeros are all real for t >= Lambda).
 Added.
 (e) The summary and the abstract said "three" numbers or claims do not survive; the table has five. Corrected
 (section, abstract, summary item of Section 1, ANSWERS).

S8. Section 17, "the model is on the 'nothing is lost' side by construction: its passivity is a property of
xi". Passivity for 0 < a < 1/2 is equivalent to RH and is not "by construction"; only |S_a| = 1 on the real
axis is unconditional. The sentence read as an assertion of the RH-equivalent statement. Rewritten; the same
qualifier was added to step 6 of the chain in Section 15 (the R-function form is a theorem for a >= 1/2 and the
RH-equivalent statement below).

S9. Widths. The text gave the relative variance for four files and said "the small files lack weak levels".
Omitted: 1.70 (U-234), 1.13 (U-236), 1.34, 1.02, 0.82 (Cm-244, 246, 248) and 7.23 (Cf-252, 36 levels, 4
sampling errors above 2). No sampling errors were given. Added, with the statement that the Porter-Thomas
finding rests on the four large files and the literature.

### Minor

m1. a = 1.0e-20 for N_eff = 1.049e77: the formula gives 1.8e-20; T = 1.1e80 is 1.2e80. Corrected (text, row 70,
P79).
m2. "leaves with 4.27 MeV": 4.27 MeV is the decay energy; the alpha particle carries 4.20 MeV. Corrected.
m3. m_pi/T_H "0.80 to 0.89" mixes T_H = 174 MeV with the crossover temperature; over the fitted range the
ratio is 0.41 to 0.99. Corrected.
m4. "rho_5(2330)": the state is rho_5(2350), mass 2330 +- 35 MeV; the script uses width 400 MeV where the
listing has 260 +- 70 MeV; a_6(2450) needs confirmation. Row 58 quoted "0.1 to 0.9, rising linearly in M^2":
now "0.1 to 0.6 (rho to a_4), rising with M^2". The script was not changed.
m5. (F1) "the union over primes is close to a Poisson sequence ... four different classes": the measured rungs
have variance 0.62 to 0.71 and <r> 0.45 to 0.465 (Poisson 1 and 0.386); they lie between the orthogonal class
and Poisson. The trajectory row has 5 spacings and no statistical weight. The first 1200 zeros are about two
standard errors above the unitary <r>. Wording corrected (text, P65, row 61).
m6. "chi-square = 6.9 for ten values" is for the lower halves; for the full ranges it is 15.3 (7.3 from U-234,
4.4 from Pu-240; probability 0.12). Weighted slope +0.0026 +- 0.0019 per mass unit. Added.
m7. "Missing levels ... accounts for U-234": 0.453 +- 0.029 is 1.5 standard deviations below the value for
30 % missing. Reworded.
m8. Number variance of the zeros "stays at 0.45 to 0.47": it oscillates between 0.37 and 0.54 about that mean;
the values at L = 100 and 1000 are for the block near the 1e12-th zero; the SYK value "0.93 at L = 1000" is at
L = 934 after a removal that lowers the Gaussian control too (0.92 against 1.17 at L = 3277); Berry's sum is a
semiclassical formula. Corrected (text, P84, row 74).
m9. "Exact and new in this paper" for the amplitude identities, the Euler product and the zeta(k) expansion:
these are classical; "three bridge factors" are reciprocals. Corrected (summary, abstract, summary item).
m10. SYK table "up to 120 x 16384": the three sample sizes are 1500 x 1024, 600 x 4096, 120 x 16384. Corrected.
m11. Route map "19 June 2026": the entry cites an item of 6 July; the date is that of the file. imp-914 keeps
the blow-up and ground-state readings. Added.
m12. "The zeta spectrum is all boundary and no volume" was unlabelled under a proposition labelled THEOREM and
IDENTITY. The identity is the cusp term; "boundary" is now labelled ANALOGY with where it breaks (section,
abstract, row 65, title of the proposition).
m13. The alternation statistic uses a standard error that neglects the correlation of neighbouring spacings
(factor about 1.2 for the zeros). Noted; no verdict changes.
m14. Cleymans-Worku: the range and constants are not in the abstract (stated). T_c = 17.9 MeV is a model value
from memory (stated). The p-adic series needs Re a_j > 0 (stated). The answer to question 1 of Section 17 now
says "near-horizon dilation model", and that of question 5 "in the limit of large l".
m15. The longtables of Sections 16 and 17 repeated their label on continuation pages (multiply defined label
once the first table grew). Fixed with a first-page head.

### Checked and found correct (selection)

Liquid-drop sum 1804.17 MeV; fissility 0.710; pairing 0.778 and 0.725 MeV; e^24; n = 87; alpha' = 0.884 GeV^-2;
fit 0.427, 0.915 and 0.466, 0.888; T_H ratios 0.691 and 0.199; 27/8 and C = -10.06, -10.45, -12.54, +3.49; V =
10.4 fm^3; both amplitude propositions; pole spacings; surface tension 0.98 and 1.08 MeV/fm^2; C_2 = 61.1 MeV;
flux values; stencil values; Hessian eigenvalues; W_h/h; time-delay means and variances; Maass-Selberg identity;
M(1000) = 1516.118 with 1517 zeros; the fits of a surface term (each within one naive standard error);
solar-mass numbers; Planck identities; quasi-normal modes and the orientation ratios; N_eff table; twin
fractions; alternation statistics; nuclear <r> per file; SYK <r> per N and the long-range numbers; unitary
values 0.813 and 1.046.

## 3. Referee changes

Files changed: `sec_l_forces.tex` (17 replacements), `sec_m_surface.tex` (15, and the table head),
`sec_n_hawking.tex` (19, and the table head), `sec_d.tex` (9: data paragraph, rows 58, 61, 65, 70, 72, 73, 74),
`main.tex` (abstract: 5; date line: 1), and for consistency `sec_c.tex` (rows P65, P67, P70, P79, P82, P84) and
`sec_a.tex` (three summary items); `ANSWERS.md` rewritten. Labels downgraded: thickness-intercept for the rho
trajectory IDENTITY -> ANALOGY; "all boundary" unlabelled -> ANALOGY; ground state FALSE -> FALSE for the
recorded functional only; Pu-240 "orthogonal" -> lower half orthogonal, full range between the classes. No
finding was deleted. Copies of the files before the changes: `referee/backup-before-referee/`. The patch
scripts are `referee/patch_l.py`, `patch_m.py`, `patch_n.py`, `patch_d.py`.

Build: `latexmk -pdf -outdir=<temporary directory> main.tex`, PDF copied to `nucleus-horizon-twin-ladder.pdf`:
135 pages, no undefined reference or citation, no multiply defined label, widest overfull box 8.8 pt (as
before). The temporary directory was removed; no by-product is left in the paper directory.
`From_Nucleus_To_Horizon.pdf` (Section 14 alone) was not rebuilt. `REVISION_NOTES.md`, `refs.tex` and the
scripts were not changed. No git commit.

## 4. Not checked

- SYK spectra for N >= 24 (GPU runs; raw spectra not stored; seeds for N = 20 to 28 not recorded): statistics
  re-read from the stored JSON only. `zeros_longrange.py`, `make_figs.py` and the two figures were not rerun.
- Greybody factors against a published table (internal check only: R + T = 1; the low-frequency excess over
  16 M^2 omega^2 is of the size of the Coulomb-type factor 1 + 2 pi M omega).
- Quasi-normal overtones n >= 1 against a published table (values match those the referee remembers to the
  digits shown for n <= 5).
- ENDF files against the source archive; s-wave assignments and missing or admixed levels in each file.
- Cleymans-Worku range and constants; Ravenhall-Pethick-Lattimer bracket and T_c; Bohr-Mottelson surface-mode
  formula and Balian-Bloch coefficients against the books (rederived, not read); the FRDM curvature coefficient;
  Sakai-Sugimoto, Witten 1979 and the other [U] entries; the mass and width of a_2, the width of rho_3.
- D_0 = 21.19 eV and the other numbers taken over from earlier sections were not re-examined.
- Tests (M1), (M2) and the compact string gas remain not run.
