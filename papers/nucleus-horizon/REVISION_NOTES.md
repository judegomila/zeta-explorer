# Revision notes: "A heavy nucleus, a horizon, and the twin ladder"

Date: 24 November 2026. Revised by an AI system (Claude) in response to two AI referee reports:
`REFEREE-physics.md` (30 findings: 5 must-fix, 15 should-fix, 10 notes) and
`REFEREE-mathematics-and-claims.md` (25 findings: 4 must-fix, 11 should-fix, 10 notes). No person has checked
either the paper or this revision.

Files: `tex/main.tex`, `tex/sec_a.tex` .. `sec_d.tex`, `tex/refs.tex`, `tex/main.pdf` (45 pages; compiles with
no undefined reference). Sources before revision: `tex_before_revision/`. Patch scripts and new computations:
`scripts/revision/` (`patch_*.py`, `rev_nuclear.py` -> `rev_nuclear.json`, `rev_wigner.py` -> `rev_wigner.txt`).
Copy: this folder (tex sources and `nucleus-horizon-twin-ladder.pdf`).

No number in the mathematical sections (Hamiltonian profiles, controls, identities, constants) changed. The
changes are to statements, labels, error bars, significances and references. Figures were not regenerated.

## 1. Must-fix items

| Ref. | Finding | What was done |
|---|---|---|
| M1 | Status of the Alpöge proof was wrong ("no primary source located") | Section 1.5 replaced by dated facts, re-fetched for this revision on 24 Nov 2026 from Rubinstein's page and Scientific American: announced 20 Nov 2026; Lean archive of 175,187 files, about 17 million lines; scope RH and GRH for Dirichlet L-functions; Rubinstein's checks of 21 Nov (compile, three standard axioms, kernel replay, nanoda on 1,484,729 declarations); Lean FRO / Mathlib Initiative statement of 21 Nov; Sutherland's independent compile; Buzzard's question on the statement; no complete human reading reported; guide v2 reduces RH to a "main inequality" under thirteen hypotheses not proved in the guide. "Not examined here" kept. Sections 4.5, 4.8, 10 and the abstract updated; GRH note added for the two end points of the mod-5 pencil. Three bibliography entries added. The announcement note (alpo.ge/remark.pdf) was not retrieved and is flagged [U]. The Scientific American title is given as displayed on 24 Nov ("...is true, independent mathematicians confirm"); the URL slug has the older wording. |
| M2 | "S_primes has no poles off the real axis" labelled EQUIVALENT TO RH is false | Label and sentence deleted. Section 6.1 now states the identity S_even = 1/chi(1/2+iE) = zeta(1/2-iE)/zeta(1/2+iE), that the zeros cancel in it, that its poles are at E = i(2n+1/2) regardless of RH, and that what the geometry lacks is zeta or xi as a Jost function and the shifted ratio S_a with a != 0. Abstract, Summary item 6, candidates table, Section 6.7 item 1 and dictionary row 3 reworded. |
| M3 | Proposition 3.1 was not de Branges' theorem; (H) inherited the error | Proposition restated: H(t) >= 0 on some [0, t_1), kernel J -> 0 at t_1, general 2x2 form; explicit statement of what the theorem does not give (det H = 1, t_1 = infinity, absence of det H = 0 intervals). New paragraph "The diagonal form": diagonal by a symmetry-plus-uniqueness argument (flagged as resting on de Branges' ordering theorem, not re-read); gamma-form is a theorem for a > 1 (Suzuki) and an assumption for a <= 1. "Theorem 47" removed. (H) redefined without the gamma-form. Theorem A: (H) => (HB) only when det H is not a.e. zero. Theorem D: (H) removed from the list of plain equivalents and stated as "RH implies (H) for all a; conversely (H) for all a with det H_a not a.e. zero implies RH". This is weaker than the referee required. Table 1 caption, Figure 1 caption, Section 3.3, Section 4.5, abstract, dictionary row 1 and a new open question carry the caveat that for a <= 1 the profile is the lumped estimator of a string whose absolute continuity is not proved. |
| M4 | Suzuki's criterion quoted without the limit condition | Condition (4), lim J(t;z,z) = 0 for every z in C_+, added in Section 3.1, the candidates table and Open question 1, with the remark that (3) alone is not known to suffice. |
| P1 | T^2 = +1 wrong for U-239 | Section 5.3 and dictionary row 1: time reversal plus rotation invariance at fixed J^pi; T^2 = -1 for the odd-A system; the conserved J gives the orthogonal class. |
| P2 | U-238 + n treated as a lossless one-port | New paragraph "The idealisation" in Section 5.2: capture fraction 94 % at 6.674 eV (Gamma_gamma = 22.7 meV, Gamma_n = 1.49 meV in the file); mean Gamma_n reaches the radiative width near 110 eV; Reich-Moore reduced R-function not in the class of m_a; the lossless object is the full R-matrix; passive-but-lossy analogue named (S_a on a line Im z = c > 0). Added as break (e). "|U| = 1" stated as a theorem for exactly one open channel. Abstract, Summary item 5, Section 1.3, four-vocabularies table and dictionary rows 2, 3, 7 changed. |
| P3 | Table of spacing ratios: mixed error definitions | One convention, stated in the caption: same-N Monte Carlo standard deviation of the null ensemble for the nuclear rows; block bootstrap for the zero rows (shown to agree with the scaled Monte Carlo value). 0-2.5 keV: 0.509 +- 0.029. Zero row 4: excess over GUE 0.0078 +- 0.0003 (statistical); "11 s.d." removed. Sources of 0.5307, 0.5996, 0.3863 cited (Atas et al., Table I read on 24 Nov). |
| P4 | Nuclear headline overstated | Abstract now quotes 0.509 +- 0.029 (0-2.5 keV) and the strong-rows result. New table row: 91 strong rows, <r> = 0.485; nulls with 20 % missing: GOE 0.513 +- 0.032 (-0.9 s.d.), GUE 0.564 +- 0.032 (-2.5 s.d.). These are from this revision's own Monte Carlo (600 samples); the referee's independent run gave 0.8 and 2.7, and both are quoted. 23 weak rows of 114, 290 l = 1 rows, and 43 levels against 47.2 +- 1.2 expected below 1 keV are stated in Section 5.1 (combined significance computed here as about 2.5 s.d., not 3). "9 s.d. in Delta_3" and "excluded" removed; 0-10 keV marked file-internal, not evidence. The text says the orthogonal class rests on Dyson's theorem and the nuclear data ensemble, and the file is an illustration. |
| P5 | Wigner's bound at zero channel radius mis-stated and listed as an RH-equivalent | Removed from the table of equivalents. New paragraph in Section 4.4 with the correct form phi' >= sin(2 phi)/(2t), a four-line proof under (W), and a numerical check rerun here (margins +2.1e-5, +9.6e-6, +3.7e-6 at a = 1/2, 1/4, 0.1). Stated as not shown equivalent to RH; added to the open questions. Section 5.2 and dictionary row 6 changed. |

## 2. Should-fix items

Mathematics and claims:

- 5 (fixed-a equivalence): abstract and Summary item 2 now say (HB) holds at a given a exactly when a >= Delta, the other forms are equivalent to it when E_a and E_a^# have no common zero in the upper half-plane, and all a > 0 together give RH.
- 6 ((W) "no other terms"): (W) now allows alpha z + beta, with the argument that alpha = beta = 0 for E_a.
- 7: Remark 4.1(i) now reads "min phi' = 19.03 (tau = 38.07)".
- 8: spacing-variance formula: THEOREM for the uniform mean over t; first-order heuristic and NUMERICAL OBSERVATION at the zeros of A_a (text and P9).
- 9: modular surface: "equals, up to a sign, one bound-state Blaschke factor and k -> -k, the scattering coefficient at k = z/2", with the explicit formula S_{1/2}(2k) = -[(1+2ik)/(1-2ik)] phi(1/2-ik).
- 10: Berry-Keating compression relabelled THEOREM (Suzuki 2012, section 1.5; transcribed, not re-derived); dissipative form: spectrum is the zero set of S_a in C_+.
- 11: "THEOREM-level" dropped; "none of the many-body systems considered here".
- 12: QNM tower: spacing 1 needs both parities; half-plane and real part stated.
- 13: "destroys passivity at sufficient height" replaced by "in the range computed, the passive interval shrinks"; Hermite-Kakeya-Obreschkoff limits stated (text, Section 8, P12).
- 14: K_1 and the point z = 5i/2 defined; E_+-(t,h) defined from the author's catalogue.
- 15: Heisenberg-time statement relabelled THEOREM (asymptotic).

Physics:

- 6: coupling compared through the transmission coefficient: nucleus 6.4e-4, 2.0e-2, 9.1e-2 at 1 eV, 1 keV, 20 keV; two-rail 1 - (t/2 pi)^(-2a). The number pi s = 0.095 is kept only with the statement that it depends on the channel radius.
- 7: nu = 1.01 +- 0.11 and 1.06 +- 0.06 (bootstrap, recomputed here); KS p-values replaced by parametric-bootstrap values 0.87 and 0.50; caveat that the test is of the evaluators' prior; Koehler et al. 2010 cited.
- 8: D_0 = 21.19 eV called "evaluated (missing-level corrected)"; file mean spacings and 20.3 +- 0.6 eV quoted; 1.1 s.d. difference stated.
- 9: reason for the linear unfolding given; 12 % quadratic coefficient read as incompleteness; sensitivity paragraph added (random removal, p-wave admixture, nulls).
- 10: plain Bethe: 9.38 eV with the same spin cut-off (factor 2.3), 5.86 eV with Gilbert-Cameron (factor 3.6).
- 11: both temperature definitions (0.438 and 0.490 MeV); the source's constant-temperature finding stated; title added to the bibliography. The constant-temperature parameter for U-239 was not transcribed (stated in the paper).
- 12: exponent "about 10 to 12 (model)".
- 13: citations added: Oganesyan-Huse, Atas et al., Dyson-Mehta, Bohigas-Haq-Pandey 1983, Mahaux-Weidenmueller, Weidenmueller-Mitchell.
- 14: Bohigas-Giannoni-Schmit separated from the empirical nuclear statement and marked as linked by analogy.
- 15: Fermi factor relabelled ANALOGY; common element exp(-2 pi E) stated; IDENTITY kept only for the phase.
- 16: zeta(3) moment stated as the k = 2 member of a family; "where zeta(3) sits" removed.
- 17: in/out convention stated for S_even against the Betzios-Gaddam-Papadoulaki eigenvalue; break (ii) rewritten.
- 18: random-matrix class of horizon microstates made model-dependent in the text; Kitaev cited.
- 19: membrane paradigm attributed to Damour and Thorne-Price-Macdonald, with the negative bulk viscosity; Kovtun-Son-Starinets 2003 and 2005 and Iqbal-Liu for the holographic statement; evaporation-time formula and Page 1976.
- 20: bound-state poles added to the statements on the collision function.

## 3. Notes acted on

Liquid-drop coefficient set named; Buchdahl assumptions stated; Kerr mode stability (Whiting) mentioned in Section 8.3; "short periodic orbits" rephrased; falsifier band widened to 3 s.d.; Sigma^2(10) quoted with its spread (+2.1 s.d.); double beta decay clause added; "gamma pole at depth 1/2" called definitional; Derrien report title corrected from the OSTI record; Zurek's 4/3 relabelled IDENTITY (closed-form computation); "Schwarzschild" added to the interior statement; label definition of EQUIVALENT TO RH says none is new; Krein-Langer sentence qualified "in the finite windows computed"; Suzuki 2012, Suzuki 2021 and Lugar-Milinovich-Quesada-Herrera journal records confirmed by search and updated; Burnol entry replaced by one specific paper (flagged [U]) and Open question 9 reworded.

One correction not raised by either referee: the notation section said 0 <= Delta < 1/2; it now says Delta <= 1/2 (each zero has displacement below 1/2, the supremum is not known to be).

## 4. Not done, or left open

- References flagged [U] (from memory, not searched): Oganesyan-Huse, Dyson-Mehta, Mahaux-Weidenmueller, Damour, Thorne-Price-Macdonald, Iqbal-Liu, Page, Kitaev, Regge-Wheeler, Vishveshwara, Whiting, Burnol; the double-beta-decay numbers for U-238; the page number of Bohigas-Haq-Pandey 1983. Connes 1999 journal pages were not re-verified.
- Mughabghab's Atlas and RIPL-3 values were not obtained. The exact wording of the evaluators' quotation was not re-read from the PDF.
- The Betzios-Gaddam-Papadoulaki equations were not re-read; the convention statement relies on the earlier automated reading.
- No test of the s-wave purity independent of the evaluators' assignment was possible. The attribution of the 0-20 keV long-range excess to missing levels was not tested.
- de Branges' uniqueness (ordering) theorem, on which the diagonal-form argument rests, was not re-read.
- Whether the zero-radius Wigner bound for all a implies RH was not examined.
- Figures were not regenerated; the spacing-distribution figure still shows the 0-10 keV window beside the 0-2.5 keV one.
- The Alpöge proof, its Lean archive and Rubinstein's guide were not read.

---

## Entry of 25 November 2026: six follow-up sections merged

Done by an AI system (Claude). No person has checked the merged paper. Nothing was committed.

The repository copy of `main.tex`, `sec_a.tex` .. `sec_d.tex`, `refs.tex` was compared with the working
copy: the six files were byte-identical. The
section sources were identical to the standalone copies of those sections, which are not part of this release (the limiting-temperature
section had no copy in the repository).

### What was merged

| New file | Source | Section |
|---|---|---|
| `sec_e_vacuum.tex` | `vacuum/section_vacuum.tex` | 11 Single-rail energy and vacuum energy |
| `sec_f_balance.tex` | `balance/section_balance.tex` | 12 Vacuum energy and jitter energy of a rail |
| `sec_g_heavy.tex` | `heavy/section_heavy.tex` | 13 Beyond uranium and the limit of infinite mass |
| `sec_j_limiting.tex` | `limiting-temperature/section_limiting.tex` | 14 The limiting temperature |
| `sec_h_fluid.tex` | `fluid/tex/sec_fluid.tex` | 15 The zeta fluid, the horizon, and strings, I |
| `sec_i_strings.tex` | `fluid/tex/sec_strings.tex` | 16 The zeta fluid, the horizon, and strings, II |

Order in `main.tex`: sec_a, sec_b, sec_c, vacuum, balance, heavy, limiting, fluid, strings, sec_d (appendices),
refs. The new sections follow Section 10; Sections 1 to 10 keep their numbers. The limiting-temperature section
precedes the fluid sections because they now refer to it for the common statements. PDF: 45 pages before, 80 after.
Figures copied: `figs/fluid_fig1_eos_mechanisms.png`, `figs/fluid_fig3_height_mean_kink.png` (the only two figures
used by the new sections). No scripts or data were copied.

Mechanical changes: header comments ("not yet included", insertion instructions, script paths) and the
commented bibliography blocks removed; `\CLA`, `\EST`, `\NONE` moved from `\providecommand` in the section files
to `main.tex`, with a new `\FAL` for the label FALSE; `\fsfig` removed (figures resolve through `\graphicspath`);
label clash `prop:window` (Section 4 against the vacuum section) resolved by renaming the new one
`prop:railwindow` / `eq:railwindow`; `\phi_a` changed to the paper's `\varphi_a` in the vacuum section; the
hadron exponent `a` in the limiting section renamed `a_h`; the surface gravity in the fluid dictionary written
`\kappa_g` to keep it apart from the overlap parameter `\kappa`; a note added that `h` in `E_+ - E_- = W_h/h`
is the boundary shift; the proof of Proposition 14.1 put in a proof environment; table caption in Section 11 no
longer names a script directory.

Bibliography: 92 entries before, 164 after. 3 entries from the balance section (in-text references turned into
`\cite`), 22 from the heavy section, 14 from the limiting section, 33 from `refs_fluid.tex` (its 41 less the eight duplicates below). Eight works were
cited under two keys and now have one entry each, carrying both verification statements: Julia, BostConnes,
Titchmarsh, Hagedorn65, AtickWitten, DeoJainTan, HotQCD19, Elliott13 (the `FS...` duplicates were dropped and the
citations in Sections 15 and 16 re-keyed). The flag [M] of the limiting section is written [U].

Existing text updated: abstract (one paragraph on the six sections; one clause on falsifiers); date line;
Section 1.1 (paragraph on Sections 11 to 16); Section 1.2 (labels FALSE, CLASS A, ESTIMATE, NONE);
Section 1.4 (items 9 to 14); Section 8.2 (three items and a closing paragraph); Section 8.4 (pointer to the
falsifiers of the new sections; the table of twelve tests is unchanged); Section 9 (one item); Section 10 (one
paragraph). Title and author block unchanged. No label of any claim was changed.

### Overlaps consolidated

- Ladder sums `-1/12`, `+1/24`, `-B_2/2` and `zeta(-1) = -zeta(2)/2 pi^2`: stated once in Section 12
  (eqs. vac-ladder, jit-ladder, hurwitz-balance); Section 16.2 now refers to them (its displayed copy removed) and
  Section 11.3 identifies its `1/48` as the case alpha = 1/4. The residue `-1/(48 pi)` is stated in
  Proposition 11.5 and referred to from Section 12.5.
- Limiting temperature of the primon gas (Laurent expansion at beta = 1, the count `floor(e^E)`, uniqueness of
  the equilibrium state below the limit, Mertens at beta = 1, the mean square `zeta(2 sigma)`): stated once in
  Section 14 (eq. lim-U, Propositions 14.1, 14.2, Section 14.2); Proposition 15.2 is kept as a restatement in the
  notation of Section 15 with a reference, and the duplicate sentences of Sections 15.2, 15.4 and 16.3 are
  cross-references.
- The constant `-gamma_E`: the statement of Section 14.4 is the one statement; Sections 15.5 and 16.7 refer to it.
- Dense matter: saturation properties in Section 13.3 (referring to Section 6.6 for `n_0` and 16 MeV);
  Section 15.3 refers to it and to Section 6.6 for the maximum mass, Buchdahl's theorem and the membrane
  description; row 9 of the dictionary of Section 15.4 refers to eq. T-kappa.
- `V(a)`: defined in Section 5.4; Sections 13.5 and 14.3 refer to it.

### Numbers compared between sections

Agree (recomputed with mpmath where marked *): `U - 1/v = -0.577028` and `C_v v^2 = 1.002001` at `v = 1e-3`
(Section 15) against eq. lim-U; `(beta-1)U = 0.99425` at `v = 0.01`; `U(1/2) = -2.686` against `-2.68609...`;
`4V(a) = 7.1828, 1.6104, 0.3210` (Section 13) against Table 14 and Section 5.4 *; `sigma_a^2` at a = 1, 2, 3
(Section 12) against the last column of Table 14 *; the constant `-0.3157184521` *; string exponents `d/2+1`,
`(D+1)/2`, `27/2`; temperatures 156.5 MeV, 17.9 MeV, 150 to 160 MeV; the local-temperature distances
1.75 fm, 31.4 fm, 0.20 fm, 256 fm; `K n_0/9 = 4.27 MeV fm^-3`; horizon entropy; maximum mass.

Discrepancies:

1. Section 13.5 gave `sqrt(8 a^2 V(a)) = 0.995, 0.984` at `a = 0.05, 0.1`. From `V(a)` of Table 14 these are
   `0.99445, 0.98349`. Recomputed here (mpmath, 30 digits, from `sum Lambda^2 n^-s = sum_K c(K) (log zeta)''(Ks)`):
   `0.994452, 0.983487`. Section 13.5 corrected to `0.994, 0.983`. The other five values of that list agree.
2. Overlap parameter at `t = 1e4`, `a = 1/2`: `1.189` in Table 12 (Section 13) and `1.177` in Table 15
   (Section 14); at `a = 1/4`: `0.594` and `0.588`. Not an error: the windows differ (`[1e4, 1.2e4]` against
   `[1e4, 1e4+400]`) and kappa is taken from the window mean or midpoint. Both kept; the caption of Table 15
   says so. The measured variances differ for the same reason (`1.610` against `1.618` at `a = 1/2`;
   `7.042` against `7.073` at `a = 1/4`); at `t = 1e6`: `1.6106` against `1.603`, `7.171` against `7.169`.
3. Status of the variance `4V(a)` for `0 < a <= 1/2`: Section 13.5 labels the limit NUMERICAL OBSERVATION;
   Section 14.3 says "under RH for fixed 0 < a <= 1/2". Neither label was changed; Section 14.3 now mentions the
   other. The conditional statement was not verified against a reference.
4. The constant `-gamma_E`: Section 15.5 calls it "one untested number specific to zeta" and Section 16.7 lists
   its string counterpart as an open computation; Section 14.4 concludes that it is a property of the integer
   spectrum and "cannot be tested against a physical limiting temperature". Both texts are kept, with
   cross-references and the qualification that a comparison is a number for one specified compactification.
5. Deo, Jain and Tan, Phys. Rev. D 40 (1989) 2626: the two sources gave different titles ("String statistical
   mechanics above Hagedorn energy density"; "String distributions above the Hagedorn energy density") and
   different flags ([U]; [V, abstract]). One entry is kept with the first title and a note; the title is flagged U.
6. The level-density numbers for U-239 differ between Section 6.3 (`a_LD = 26.67 MeV^-1` with back-shift,
   `sqrt(a_LD U) = 11.7`; plain `A/8` formula 9.38 eV) and Section 13.2 (`a_LD = A/8` with shift `12/sqrt(A)`,
   31.1 eV, `sqrt(a_LD U)` about 11). These are different parametrisations, each stated; not changed.

### Not done

- The standalone copies of those sections (not part of this release) were left as they are; they are now superseded by
  the `sec_e` .. `sec_j` files.
- The appendix dictionary (Appendix C) and the table of twelve tests were not extended.
- The symbol `Z` is the partition function in Sections 14 to 16 and `sum gamma^-s` in Section 11.3; `kappa` is
  the surface gravity in Section 6.2 and the overlap parameter from Section 13 on. Each is defined where used.
- No statement of the new sections was re-derived, except the numbers marked above.

Build: `latexmk -pdf main.tex`; no undefined reference or citation, no multiply defined label; three overfull
boxes, the widest 8.8 pt (none above 20 pt). Pages 40, 43, 46, 49, 53, 56, 58, 60 of the PDF were rendered and
inspected (tables and both new figures display).

---

## Entry of 27 November 2026: Section 14 added ("From one nucleus to a horizon: the path in mass")

Done by an AI system (Claude). No person has checked the new section or the merged paper. Nothing was committed.

### What was added

- `sec_k_path.tex`: new Section 14, placed after Section 13 (heavy nuclei). The limiting temperature, the two
  fluid/string sections become Sections 15, 16, 17; Sections 1 to 13 keep their numbers. 12 pages. PDF: 80 pages
  before, 94 after. (The PDF found in the working tree at the start, dated 27 November 07:23, had 71 pages and a
  Quartz producer string, i.e. it was a re-export of the 80-page file; it was replaced by the pdfTeX build. A copy
  is in the working folder, `path/backup/`.)
- `From_Nucleus_To_Horizon.tex` and `From_Nucleus_To_Horizon.pdf` (21 pages: preface, the section, the paper's
  bibliography): standalone copy with the paper's preamble. Cross-references into the paper are resolved from the
  paper's label file (procedure in the header comment); section, equation, table and figure numbers are set to
  those of the paper by hand and must be updated if anything before Section 14 changes.
- Figures: `figs/path_fig1_mass_radius.png`, `figs/path_fig2_compactness_kappa.png`.
- Scripts and data were not in the repository at this date (they were added on 30 November 2026, see below). In
  the working folder of the computations: `scripts/tov.py` (stellar sequences and radial
  modes -> `data/tov.json`), `scripts/scalars.py` (-> `data/scalars.json`), `scripts/tau_grid.py` and
  `scripts/run_tau.sh` (time-delay windows -> `data/tau_a*_t*.npz`), `scripts/model_path.py`
  (-> `data/model_path.json`), `scripts/figs.py`, `scripts/patch_merge.py` (the edits listed below).

### Content, with the checks made

Physical path (class A; standard results recomputed): seven stages in baryon number A (Table 14).
Computed against literature:

| Quantity | Computed here | Literature | Source status |
|---|---|---|---|
| Free neutron gas, maximum mass | 0.7102 M_sun, R = 9.16 km | 0.71 M_sun (Oppenheimer-Volkoff); 0.712, 9.14 km in later recalculations | confirmed by search |
| SLy fit, maximum mass | 2.048 M_sun | about 2.05 M_sun | from memory |
| SLy fit, radius at 1.4 M_sun | 11.71 km | about 11.7 km | from memory |
| APR4, MPA1, H4 fits, maximum mass | 2.188, 2.456, 2.014 M_sun | 2.21, 2.46, 2.03 M_sun | from memory |
| Causal limit, maximum compactness | GM/Rc^2 = 0.3540 (R = 2.824 GM/c^2) | R >= 2.823 GM/c^2 | confirmed by search |
| Causal limit, mass coefficient | 4.07 M_sun at eps_s = 2.7e14 g/cm^3 | 4.1 M_sun | from memory |
| SLy below 2 n_0, causal above | 2.93 M_sun | 2.9 M_sun (Kalogera-Baym, other low-density EOS) | confirmed by search |
| Minimum mass, SLy fit | 0.0951 M_sun | 0.094 M_sun (Haensel-Zdunik-Douchin) | confirmed by search |
| Buchdahl bound | not computed (theorem, 4/9) | 4/9 | Section 6.6 |

No computed value differs from its literature value by more than 1.2 %. Radial mode (SLy fit): 3.03 kHz at
1.4 M_sun, zero at the maximum mass; check by the turning-point theorem: |omega^2| < 1e-8 km^-2 at the central
density of maximum mass (2e-6 of the value at 1.4 M_sun); for the free neutron gas the zero of omega^2 is at
1.0000003 times that density. Mode frequencies away from the turning point were not compared with published
tables. Other numbers: N_* = (hbar c / G m_n^2)^(3/2) = 2.19e57; horizon forms at A about 2.8e57 to 3.6e57 for
the four fits; ringing 4.83 kHz and 0.138 ms for 2.5 M_sun; S_BH per baryon 6.0e19 (free neutron gas) to 2.0e20
(causal above 2 n_0) k_B.

Model path: observables of the two-rail system against kappa = (a/pi) log(t/2 pi) for 25 windows
(Table 17; a = 0.01 to 1, t = 1e2 to 1e12; new grids for a = 0.01, 0.05, 0.1, the grids of Section 13 for
a >= 1/4). New observable: maxima of tau_a per zero: 0.99 to 1.00 for kappa <= 0.34 (12 windows); c(a)/kappa for
kappa > 2 with c(a) from Rice's formula for the spectrum of the prime sum, c -> sqrt(5)/pi = 0.7118 (agreement
within 6 % in 9 windows, within 2 % in 6). V(a) recomputed and equal to the table of V(a) in the limiting-temperature section (Table 19)
for the six values of a.

Verdicts (Table 18 of the paper): isolated resonances and overlapping resonances: IDENTITY of function class /
Moldauer algebra, otherwise ANALOGY. End of charged nuclei, the gap, the onset of gravity, the bulk and
equation of state, the compactness bounds, the maximum mass and turning point, the collapse, no-hair, the
entropy jump: NO COUNTERPART. Horizon: IDENTITY for the archimedean factor only (as in Section 6); black
absorber not adopted and quasi-normal ringing adopted only as "a in units of kappa_g", both as in Section 16.4.
No verdict of Section 16.4 changed. Four statements labelled SPECULATION with tests (S1 to S4); none was run.

### Existing text updated

`main.tex`: `\input{sec_k_path}` after `sec_g_heavy`; date line; abstract (seven further sections; new item (4),
later items renumbered); comment on the label macros. `sec_a.tex`: Section 1.1 paragraph (seven questions),
Section 1.2 (CLASS A also used in Section 14; date of the new [V] flags), Section 1.4 item 15. `sec_c.tex`:
Section 8.2 (one item), Section 9 item 16 (tests S1 to S4 and the constant), Section 10 (paragraph on
Section 14). `sec_g_heavy.tex`: three cross-references (13.3, 13.6, 13.7). `sec_h_fluid.tex`: two
cross-references (16.3, 16.4). `sec_d.tex`: compute note in Appendix A; rows 18 to 23 of the full dictionary
(Appendix C). `refs.tex`: 164 entries before, 193 after (29 new, no duplicate key; existing keys `FSTOV`,
`FSRead`, `Buchdahl`, `Leaver`, `BohrWheeler`, `Strutinsky`, `AME2020`, `NUBASE2020`, `Ericson63` reused); note
at the head extended. No label of any earlier claim was changed and no earlier number was changed.

### Reference verification (web search, general queries, 27 November 2026)

Confirmed at abstract or record level: Antoniadis 2013 (2.01 +- 0.04), Fonseca 2021 (2.08 +- 0.07), Abbott 2018
(11.9 +- 1.4 km), the four NICER radii (through search summaries), Rezzolla-Most-Weih (upper limit 2.16, through a
citing review), Ruiz-Shapiro-Tsokaros (2.16 to 2.28), Shibata et al. (about 2.3), Rhoades-Ruffini (3.2),
Kalogera-Baym (2.9), Haensel-Zdunik-Douchin (0.094), Lattimer-Prakash (2.823 GM/c^2), Koranda-Stergioulas-Friedman,
Douchin-Haensel, Gondek-Haensel-Zdunik, Kokkotas-Ruoff, Chandrasekhar 1964, Harrison-Thorne-Wakano-Wheeler,
Witten 1984, Farhi-Jaffe 1984 (records). Not confirmed, flagged [U] or "from memory" in the text: the
piecewise-polytrope parameters and published maximum masses of Read et al. (the tables were not reachable through
the page reader); the SLy values 2.05 M_sun and 11.7 km; the Margalit-Metzger value (not quoted); Landau 1932;
Lindblom 1992; Baym-Pethick-Sutherland; Israel 1967; Carter 1971; Baiotti et al. 2005; light-nucleus binding
energies; the alpha-decay energy of Og-294; cooling times; the fission time scale; the cold-catalysed
white-dwarf maximum mass; the effect of rotation on the maximum mass.

### Not done

- Tests S1 to S4 of Section 14.9. No computation above t = 1e12. No L-function of degree above 1.
- No rotating, hot or magnetised stellar model; no tabulated equation of state (fits only); no dynamical
  collapse; mode frequencies not compared with published tables.
- The table of twelve tests (Section 8.4) was not extended. The standalone copies of the sections (not part of
  this release) were not touched.
- No interval certification of the new numerics.

Build: `latexmk -pdf -outdir=<temporary directory> main.tex`, PDF copied in place; no undefined reference or
citation, no multiply defined label; overfull boxes: the widest is the earlier 8.8 pt one, three overfull boxes in all, none new.
Pages 52 to 63 were rendered and inspected. No build by-products are left in the directory.

---

## Entry of 29 November 2026: three wording inconsistencies settled, tables extended, tests S1 to S4 run, references verified

Done by an AI system (Claude). No person has checked the changes. Nothing was committed. No remote machine was used.
Scripts and data: the working folder of the computations, `scripts/` (`patch_1129_*.py`, `patchlib.py`,
`kappa_windows.py`, `ltau_grid.py`, `s1_analyse.py`, `s2_dh_zeros.py`, `s2_refine.py`, `s3_precursor.py`,
`s4_zeros_rs.py`, `s4_lambda.py`, `tau_grid2.py`, `maxima_analyse.py`, `maxima_check.py`, `run_*.sh`) and
`path/data/rev1129/`. Sources before this entry: `path/backup/pre1129/`. All computations ran under
`scripts/memcap.sh 8` with at most 4 processes. The machine slept during the last two grids; they resumed and completed.

### 1. Inconsistencies of the entry of 25 November (items 2, 3, 4 there)

(a) Constant `-gamma_E`. One statement, in Section 15.4, used by Sections 16.5 (row B1 and the closing paragraph) and
17.7 (open computation 1): the constant is specific to the integer spectrum; it is defined only once the ground state
is put at E = 0 (a shift E_0 of the zero of energy adds E_0 to U; identity, added); no physical system with a
parameter-free additive constant was found, so no comparison was made. "Untested", "not tested" and "cannot be tested"
were removed. The string-gas constant at one compactification stays listed as open, with the statement that its
outcome is a number for that compactification and not a test of a universal constant.

(b) Variance `4V(a)` of the time delay. New Proposition 15.3 (`prop:lim-var`, Section 15.3) with a proof sketch:
(i) theorem for a > 1/2 (absolutely convergent Dirichlet series); (ii) theorem at a = 1/2 without hypothesis (smoothed
explicit formula, Montgomery-Vaughan mean value theorem, zero-free region, Ingham's density estimate; the sum over
zeros has mean square O(T^-1 log^9 T) with X = T^3); (iii) for 0 < a < 1/2 a theorem under the hypothesis that zeta has
no zero with real part above 1/2 + a - delta, hence for every a > 0 under RH. Not shown equivalent to RH (finitely many
off-line zeros change the integral by o(T)); not covered: 0 < a <= Delta if Delta > 0. Values in finite windows are
NUMERICAL OBSERVATION at every a. Sections 13.5 and 15.3 now carry this same label; Sections 1.4, 5.4, 8.4 (row P6),
9 and the summary table of Section 13 refer to it. The proof of (ii) was written for this revision and was not
compared with a reference; the section number quoted for Titchmarsh's formula is from memory. One bibliography entry
added (Montgomery-Vaughan 1974, record confirmed by search; pages 73-82, one citing list gives 73-81).

(c) Overlap parameter at t = 10^4, a = 1/2 (mpmath, 30 digits; `kappa_windows.json`): 1.1734 at t = 10^4; 1.1765 at the
midpoint 10 200 of [10^4, 10^4+400] (range 1.1734 to 1.1796; window mean 1.1765); 1.1885 at the midpoint 11 000 of
[10^4, 1.2x10^4] (range 1.1734 to 1.2024; window mean 1.1883). At a = 1/4: 0.5867, 0.5883, 0.5943. Both table entries
(1.177, 1.189) are correct midpoint values; the captions of Tables 12 and 22 now state the windows and all three numbers.

### 2. Tables extended

- Table of tests (Section 8.4): 12 rows before, 61 after (P13 to P61: 6 vacuum, 3 balance, 4 heavy, 7 limiting
  temperature, 14 fluid, 7 strings, 8 path). Rows are taken from the sections' own statements; refuted and false
  statements are entered as such; 4 tests are entered as not run (P30, P32, P51, falsifier of P37).
- Full dictionary (Appendix C): 23 rows before, 54 after (24 to 26 heavy, 27 to 29 vacuum and balance, 30 to 33 limiting
  temperature, 34 to 46 fluid, 47 to 53 strings, 54 path).
- The range of sections given for rows P1 to P12 was corrected to Sections 3 to 5.

### 3. Tests of Section 14.9 and the count of maxima

| Test | What was computed | Outcome | Label after the test |
|---|---|---|---|
| S1 degree as mass | zeta and 8 primitive Dirichlet L-functions (conductors 5, 13, 101, 1009), a = 0.05 to 1, windows from t = 1000; 6 products of degree 2, 3, 4, 6 (4 Dedekind zeta functions) | Degree 1: 0.988 to 1.007 maxima per zero in 13 windows with kappa <= 0.31; +2.0 % and -3.7 % from c/kappa in 2 windows with kappa > 2.5: holds. Products: 0.929 to 0.947 per zero at kappa = 0.19 to 0.23 (degree 2), 0.853 at kappa = 0.33 (degree 3): fails in the isolated regime; kappa > 2.5 (10 windows): +0.9 % to -16.5 %, mean -6.0 %; variance equal to its prime sum within 4.7 % for kappa >= 1.9 | NUMERICAL OBSERVATION (degree 1); FALSE (products, isolated regime); SPECULATION (primitive degree >= 2, not computed) |
| S2 T*(a) of the Davenport-Heilbronn function | argument of f along Re s = 0.87 (t <= 20 060) and 0.90 (t <= 50 000), Newton, Arb refinement | T* = 2442.530 for 0.37 <= a < 0.39775; 20 011.160 up to 0.40022; 24 415.479 up to 0.41860; 49 688.343 up to 0.43706. No zero with displacement above 0.45 below 50 000: T*(0.45), T*(0.49) not found. No zero with Re s > 1 located. Not a rigorous count | finiteness THEOREM (quoted, original not read); values NUMERICAL OBSERVATION |
| S3 no precursor | a = 0.25, DH on [20, 84] against L(chi), L(chibar), zeta and 35 comparison windows | DH is -1.3, -0.5, -1.0, +0.3 standard deviations from the comparison mean in the four statistics: no precursor seen | NUMERICAL OBSERVATION (one window, 38 zeros) |
| S4 second coupling | lambda_-(a;T), lambda_+(a;T) for T <= 10^6, a = 0.05 to 2 | No dependence on T: lambda_- binds at t = 0, lambda_+ at t = 17.7 for every T from 18 to 10^6 (values of Section 4.8); smallest ratio per decade rises (a = 0.05: 1.0478, 1.0562, 1.0637). Statement not supported: recorded as failed. Not settled above 10^6 | NUMERICAL OBSERVATION for T <= 10^6 |

Count of maxima per zero (Table 18, new): 8 further windows at t0 = 2x10^12 and 2.9x10^12 (above all 25 earlier windows,
below the verified height). kappa <= 0.34 (3 windows, kappa = 0.17, 0.26, 0.34): 1.008, 0.994, 0.988 per zero.
kappa > 2 (5 windows, kappa = 2.1 to 8.5, 142 to 309 maxima): deviations from c(a)/kappa of -4.0, +1.2, -0.3, -2.1,
-2.4 %. The one window meeting the falsifier's conditions has +1.2 %. The observation holds; it keeps the label
NUMERICAL OBSERVATION. Check of the grids: 40 points per window at 128 bits agree to 5e-9.

Not done in S1: a primitive L-function of degree 2 or more (no software for it in the environment). S2 was stopped at
t = 50 000. A first zero list for S4 missed 40 zeros (20 close pairs) and gave two false minima; it was replaced by a
list with the exact count, and the 40 lowest blocks per decade were re-evaluated with Arb.

### 4. References of Section 14

The 29 entries added on 27 November were searched again (general queries). No author, year, journal, volume or page
was wrong. Added: first page 448 (Antoniadis et al.), page ranges for Israel 1967 (1776-1779) and Carter 1971
(331-333), arXiv numbers for Baiotti et al., Read et al., Riley et al. 2021, Rezzolla-Most-Weih. 20 flags now carry
the date 29 November 2026; none of the 29 is left [U]. Read et al. (arXiv:0812.2163, Tables II and III, read in the
arXiv source): all parameters used (log p1, Gamma1-3 for SLy, AP4, MPA1, H4; dividing densities; the four crust
polytropes) equal the published ones in every digit, so no stellar model, table or figure was recomputed. Published
maximum masses 2.049, 2.213, 2.461, 2.032 M_sun (tabulated) and 2.049, 2.189, 2.457, 2.015 M_sun (fits) against 2.048,
2.188, 2.456, 2.014 computed here; R_1.4 of SLy 11.736 km (tabulated), 11.71 km (fit and here). The text now quotes
these. Also confirmed: 4.1 M_sun (search summary), rotation (1.203 +- 0.022) M_TOV, Margalit-Metzger 2.17 M_sun,
Davenport-Heilbronn zeros with Re s > 1 (through citing papers). Still from memory: light-nucleus binding energies,
fission barrier and time scale, collapse time, cooling times. Two entries added: Montgomery-Vaughan 1974;
Balanzario and Sanchez-Ortiz 2007 (record only, not read). Bibliography: 193 entries before, 195 after.

### 5. Other text changed

`main.tex`: date line; abstract (item (4): one sentence on the new windows and on products; "twelve tests" replaced by
61 tests and comparisons). `sec_a.tex`: Section 1.4 items on the heavy limit and on the path. `sec_c.tex`: Section 8.4
(table, intro and count paragraph), Section 9 (open items), Section 10 (paragraph on Section 14). `sec_k_path.tex`:
intro paragraph, Section 14.5 (fit parameters and published values), Section 14.7 (further windows, Table 18),
Section 14.8 (T* values), Section 14.9 (outcomes, Table 20), Section 14.10 (limits). `From_Nucleus_To_Horizon.tex`:
date and header comment; counters unchanged (section 14, equations 65 to 68, tables from 14, figures 11 and 12 agree
with the paper). No earlier number was changed. No statement in the paper is evidence for or against RH.

### Not done

- No interval certification of the new numerics; no person has read Proposition 15.3.
- The standalone copies of the sections (not part of this release) were not touched and do not contain these changes.
- The rows added to the two tables were written from the sections and were not checked against them a second time.

Build: `latexmk -pdf -outdir=<temporary directory>` for both files, PDFs copied in place. `nucleus-horizon-twin-ladder.pdf`:
94 pages before, 106 after. `From_Nucleus_To_Horizon.pdf`: 21 pages before, 24 after. No undefined reference or
citation, no multiply defined label; widest overfull box 8.8 pt (the earlier one). No build by-products are left in
the directory.

## Entry of 30 November 2026: scripts and data added to the repository

No mathematical or physical statement of the paper was changed. No number, table or figure was changed.

### What was added

- `scripts/` (175 files, 1 MB): the programs behind the numbers, tables and figures, one subdirectory per section
  (`s02_model_checks`, `s03_hamiltonian`, `s04_coupled`, `s05_nucleus`, `s06_horizon`, `s07_zeta3`, `s11_vacuum`,
  `s12_balance`, `s13_heavy`, `s14_path`, `s15_limiting`, `s16_fluid`, `s17_strings`), copied from the working folder
  of the computations, plus one new helper, `common/make_zeros.py`.
- `data/` (656 files, 90 MB): the result files of the original runs (JSON, CSV, text, arrays below 5 MB) and the small
  public inputs (the U-238 resonance table extracted from ENDF/B-VIII.0, three of Odlyzko's blocks of zeros, per-element
  mass and resonance files of the TALYS structure library), each with its source in `scripts/README.md`.
- `scripts/README.md`: section, script, output, and the figure, table or number produced; requirements; run times;
  what is not stored and how to regenerate it; the tests listed below.

### Changes made to the scripts

- Paths. Every absolute path of the machine of the original runs was removed. Scripts now find `data/` relative to
  their own location or take file names as arguments; the shell drivers take the interpreter from `PYTHON`.
- Four scripts read the first 10^6 zeros from a file outside the working folder; they now take a `.npy` file as an
  argument (`cs_identities.py`, `zeta3_ladder.py`, `casimir_check.py`, `vac_1e6.py`), as `spectra/analyze.py` does
  in place of a JavaScript data file. `casimir_check.py` therefore reads float64 values instead of 9-decimal strings;
  its output agrees with the stored one to 19 digits.
- Comments naming the memory-cap wrapper and the virtual environments of the original machine were reduced to
  `python <script>`. No formula, constant, grid or tolerance was edited.

### Not stored

- Three files above 5 MB: `n-092_U_238.endf` (14.9 MB), `pencil_T5000.npy` (20 MB), `zeros_1e6.npy` (14 MB); and the
  8 MB file of the first 10^6 zeros that several scripts take as an argument. `scripts/README.md` gives the command
  or source for each.
- The working notes cited by name in some comments, the scripts that only edited the TeX source, the reference PDFs,
  two logs holding only an interrupted run, one trial output of an earlier script version, and the Python environment.

### Tests (30 November 2026)

Run from the repository copy, each process under an 8 GB cap, python 3.14 with python-flint 0.9.0; matplotlib from a
second environment for the four `matplotlib` figure scripts.

- 44 scripts in the 13 section directories were rerun and wrote output byte-identical to the stored file
  (list in `scripts/README.md`), among them `tov.py` (maximum masses 0.7102 and 2.048 solar masses, compactness
  0.3540), `stats_u238.py` (spacing ratio 0.509), `spectra/analyze.py` (0.6000 near the 10^12-th zero),
  `validate_closed_forms.py` (4.0e-4, 2.8e-5, 5.7e-4), `vac_rails.py` (2.0090598...), `acf_theory.py`
  (4V = 7.1828, 1.6104, 0.3210), `assemble.py` (summary of Section 12), `eos_zeta.py` (505 s).
- Figures: the 17 PNG files of Sections 3, 14 and 16 are byte-identical to the files in `figs/`; the SVG files of
  Sections 4 and 6 and the PNG files of Section 5 are byte-identical to the originals, and the PDF files of Section 5
  have the same text content. The PNG files `coupled_fig*` and `horizon_model_fig*` in `figs/` are raster
  conversions of the SVG files; the conversion step was not recorded and was not repeated.
- Eight generators were run at reduced size only (they complete and write output).
- One input gap was found: `assemble.py` needs `limits_gam_a*.json`, which were not in the working folder. They were
  regenerated with `limits.py gam <a>`; `assemble.py` then reproduces the stored `summary.json` byte for byte.
- Not rerun: the long generators at full size (hours in total), the shell drivers, and the scripts not named
  in the list.

### Text changed

`sec_d.tex`: in Appendix A the sentence saying that the scripts are kept outside the paper's folder is replaced by a
pointer to `scripts/` and `data/`; in Appendix B (Numerical methods and precision, Software) one paragraph "Scripts"
points to `scripts/README.md`.

Build: `latexmk -pdf -outdir=<temporary directory>` for both files (the standalone copy of Section 14 with the label
file of the full paper), PDFs copied in place. `nucleus-horizon-twin-ladder.pdf`: 106 pages before and after.
`From_Nucleus_To_Horizon.pdf`: 24 pages before and after. No undefined reference or citation, no multiply defined
label; widest overfull box 8.8 pt (the earlier one). No build by-products are left in the directory.

### Not done

- No person has run the scripts from the repository copy.
- The licence file of the TALYS repository was not re-read; Odlyzko's page carries no licence statement.
- 90 MB of result files is large for a source repository; `scripts/README.md` (Size) names the groups of
  intermediate arrays that could be dropped and regenerated.
