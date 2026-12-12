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

## 2026-12-01: Sections 15 to 17 added (forces and strings; surface tension; Hawking radiation, interior, statistics)

Written by an AI system (Claude) from four working notes of 30 November and 1 December 2026 (strings and forces;
surface tension; Hawking radiation and the horizon; statistics). No person has checked the new sections. Nothing
was committed.

### Brought in from the released version 2

Before the additions, this folder was brought to the text of version 2 of 1 December 2026 (the released copy):
`main.tex` (date line and PDF fields), `sec_a.tex` (Section 1.5: the sentence on the certification of the Lean 4
proof as a formal statement and proof on 21 November 2026, with no human referee report published),
`v2_record.tex`, `v2_related.tex`, `v2_verification.tex` (Section 1.6), `From_Nucleus_To_Horizon.tex` and
`From_Nucleus_To_Horizon.pdf`. The author line and the status wording are those of version 2 and were not edited.
The date line and the PDF title now read "Draft of 1 December 2026 after version 2"; the draft is not a released
version and has no version number.

### New files

- `sec_l_forces.tex`: Section 15, "Forces in the nucleus, strings, and the ladder". Plain account of what holds
  U-238 together (3748.5 - 683.6 - 971.1 - 290.4 + 0.7 = 1804.2 MeV against 1801.69 MeV); the chain forces ->
  Hamiltonian -> levels -> one open channel -> flux conservation -> R-function -> two-rail system, with the
  statement that the forces explain losslessness for the nucleus while for zeta losslessness is the statement
  to be proved. Flux tube, Regge trajectories, Veneziano amplitude, limiting temperature, holographic models
  (established physics). Exact statements: the crossing-symmetric Veneziano amplitude as three bridge factors;
  one channel of the p-adic amplitude as the geometric series over the rungs of p; thickness = 1/2 + Regge
  variable on the zero-energy locus; zeta(k) in the expansion; Bethe count = partition count. Five candidate
  connections (F1) to (F5), stated as speculation and tested: none survived.
- `sec_m_surface.tex`: Section 16, "Surface tension". The earlier work (imp-142, imp-143 of 4 April 2026;
  imp-138, imp-147, imp-914, imp-2323, the route map of 19 June 2026, imp-2673, imp-2696, imp-2859, imp-34813,
  imp-34790) with a recomputation of each claim: the 2 pi per zero is the argument principle; the absolute-value
  form, the Laplacian "blow-up", the free-energy minimum and the ground-state claim for the functional H are
  not reproduced or false as stated; the bubble-radius ratio 0.99 is not reproduced (0.75). Nuclear surface
  tension (0.98 to 1.08 MeV/fm^2). Five candidates for a surface energy of the two-rail system, all without
  counterpart; Proposition 16.1 (the main term of N(2T) is the cusp term of the Weyl law of the modular
  surface). Two speculations with tests not run, (M1) and (M2).
- `sec_n_hawking.tex`: Section 17, "Hawking radiation, the interior, and black-hole statistics", organised by
  seven questions, each answered in one labelled paragraph before the detail. One speculation with a test, (N1),
  negative for SYK at N = 30 and 32.
- `figs/stat_fig1_spacing_ratio.png`, `figs/stat_fig3_number_variance.png` (Figures 13 and 14).
- `scripts/sec_l_forces/` (7 scripts), `scripts/sec_m_surface/` (3), `scripts/sec_n_hawking/` (15), with
  `data/sec_l_forces/` (7 files), `data/sec_m_surface/` (2), `data/sec_n_hawking/` (47): 25 scripts and 56 data
  files, 1.2 MB. Absolute paths, the address of the server and the name of its job launcher were removed; inputs
  are located relative to the script or passed as an argument. `scripts/README.md` has a table of directory
  against section number and one block per new section.

### Changed files

- `main.tex`: three `\input` lines after `sec_k_path`; one paragraph added to the abstract (items 8 to 10); the
  count of tests 61 -> 84; date line and PDF title as stated above.
- `sec_a.tex`: one paragraph in Section 1.1 on the three new sections; items 16 to 18 in the summary of findings;
  the list of labels and the note on bibliographic flags name the new sections.
- `sec_c.tex`: rows P62 to P84 in the table of tests (7 + 7 + 9) and the paragraph after it; one paragraph in
  "What was not done".
- `sec_d.tex`: rows 55 to 74 in the full dictionary (7 + 5 + 8); one paragraph in "Data provenance".
- `refs.tex`: 40 entries in a separate block at the end ("Entries added on 1 December 2026"), no duplicate key;
  works already in the bibliography are cited under their existing keys.
- `scripts/README.md`: as above.

### Section numbers

The new sections are 15, 16, 17. The former Sections 15 (limiting temperature), 16 (fluid) and 17 (strings) are
now 18, 19 and 20; all cross-references in the text are symbolic and follow. The script directories
`s15_limiting`, `s16_fluid`, `s17_strings` were not renamed (the mapping is in `scripts/README.md`). Table and
figure numbers after Section 14 moved: the new tables are 21, 22, 24 to 29 and the new figures 13 and 14.

### Differences between the working notes, and how they were settled

- Spacing variance and spacing ratio of the Gaussian ensembles: one note had 0.184 and 0.593 (unitary) and 0.283
  and 0.537 (orthogonal) from 60 matrices with a moving-average unfolding and quoted 0.178 as the unitary limit
  (that is the Wigner surmise); another had 0.180, 0.5996 and 0.286, 0.5307. Recomputed with 400 matrices of size
  600 (`sec_l_forces/crosscheck.py`): 0.179, 0.600 and 0.287, 0.531. Table 21 uses the recomputed values and
  quotes the reference values 0.180, 0.5996, 0.286, 0.5307.
- Error of the U-238 spacing ratio in 0 to 2.5 keV: one note quoted 0.020; the paper's value 0.029 is kept.
- Pairing: one note used 12/sqrt(A) = 0.78 MeV for the gap; the mass formula of the paper has 11.18/sqrt(A) =
  0.72 MeV. Both are stated in Section 15.1.
- Fissility of U-238: 0.710 with the coefficients of the paper, 0.711 with (Z^2/A)/50 in Table 9, 0.770 with the
  Myers-Swiatecki surface energy; Section 16.2 states which is which.
- Planck transform in the strip: recomputed at 30 digits (residual 2e-28; 1.2e-28 at the first zero); the note's
  values (1.9e-18, 1.8e-19) were from a quadrature of lower accuracy. The paper quotes the recomputation.
- One note stated that all SYK spectra are reproducible from the seeds in the driver script. The driver holds
  the seeds for N = 30, 32 and the controls only; the paper and the README say so.

### Checks of 1 December 2026

- `crosscheck.py`: liquid-drop terms of U-238 and surface modes (1.27, 3.58, 6.18 MeV), one point of the
  three-bridge identity (2e-31), flux 6.283185307179586, C_4 = 5.29665707, N_eff limits 11.4607, 43.176, 447.73,
  V(1/2) = 0.402605, Bethe ratios 1.145, 1.046, 1.014, psi''(1/2) + 14 zeta(3) = 3e-30, one-solar-mass mode
  frequencies (1412 Hz, 6219 Hz, 51.19 microseconds).
- Run from the repository copy with identical output: `s06_regge`, `s02_veneziano`, `q5_qnm`, `q1_identities`,
  `q3_pairing`, `nuclei_stats`.
- References: 9 records confirmed by web search on 1 December 2026 (Veneziano 1968; Sakai-Sugimoto 2005;
  Hashimoto-Sakai-Sugimoto, arXiv record; Bohr-Mottelson-Pines 1958; Hartnoll-Herzog-Horowitz 2008; Penington
  2020; Jia-Verbaarschot 2020 and You-Ludwig-Xu 2017; Rudnick 2005); the search for Witten 1979 returned no
  record and the entry is flagged [U]. The other new entries carry the flags of the notes (30 November 2026).

### Build

`latexmk -pdf -outdir=<temporary directory> main.tex`; PDF copied in place.
`nucleus-horizon-twin-ladder.pdf`: 134 pages (108 in version 2, 106 in version 1). No undefined reference or
citation, no multiply defined label; widest overfull box 8.8 pt (the earlier one). No build by-products are left
in the directory.

### Not done

- `From_Nucleus_To_Horizon.pdf` is the released version 2 (24 pages) and was not rebuilt against this draft; a
  trial build against the draft's label file compiles (26 pages, no undefined reference) and then shows the
  draft's numbers 18 to 20 for the former Sections 15 to 17.
- Not rerun from the repository copy: `s01_adelic`, `s03_spacings`, `s04_hagedorn`, `s05_growth`, `st_compute`,
  `st_compute2`, `q4_neff`, `q26_lossless_interior`, `zeros_longrange`, `syk_stats`, `make_figs`, the SYK runs.
- Tests (M1), (M2) not run; the constant of the compact string gas not computed; SYK widths in a channel not
  computed; no horizon model other than SYK with four-fermion couplings examined for (N1).
- Meson masses and widths other than rho(770) and rho_3(1690), and the formulas marked "from memory" in
  Sections 15 to 17, were not verified.
- The seeds of the SYK runs for N = 20 to 28 were not recorded.
- The public copy of the paper was not changed.

---

## Revision of 2 December 2026 (2026-12-02): Section 18 added; the reading of the bridge thickness corrected

Made by an AI system (Claude). No person has checked it. Nothing in this revision is evidence for or against the
Riemann Hypothesis; no identity, theorem, equivalence or number of the earlier sections was changed.

### What was done

- New Section 18, `sec_o_syk_open.tex` ("One open channel in the SYK model against the two-rail system"), placed
  after `sec_n_hawking.tex`. Its Sections 18.1 to 18.4 and 18.6 are the text and tables of the study of
  1 December 2026 (a working note of the author, not published), with the numbers unchanged. Section 18.5 ("The
  reading of the bridge thickness") was written for the paper.
- The framing that the study overturns was corrected in every place found (list below). What is unchanged: the
  function class. `m_a` is a one-channel R-function and `S_a` its Cayley transform, with the exact algebra of
  one-channel R-matrix theory. What changed: the physical reading of the bridge thickness. In a system with one
  open channel a width is a property of each level (its coupling to the channel) and fluctuates; in the two-rail
  system the common shift `a` is uniform absorption: the unshifted function `R_zeta = -Xi'/Xi` read at complex
  energy `t + ia`, with `tau_a(t) = 2 Im R_zeta(t + ia)`; equivalently `diag(g_n) - ia`; equivalently infinitely many
  weak channels. Both descriptions are the same function: an R-function read off the real axis has `|S| < 1` there
  (absorption), and "passive on the shifted line" is condition (T), so the passivity theorems (Theorems A to D) are
  as before. The nuclear counterpart of `a` is the radiative width in the Reich-Moore denominators
  (`a <-> Gamma_gamma/2`, labelled ANALOGY), not the neutron width.
- Abstract, summary of findings (item 19 new; items 1, 5, 16 changed), table of tests (P85 to P91 new; P5 changed;
  84 -> 91 rows) and dictionary (rows 75 to 79 new; rows 4, 5, 8, 9, 24, 25, 55, 68, 71, 72 changed; 74 -> 79 rows)
  updated.
- Bibliography: seven entries moved from the commented block at the end of the study's TeX file into `refs.tex`
  (FyodorovSommers97, GoparMelloButtiker96, LSSS95, Lyuboshitz77, SavinFyodorovSommers01, Simonius74,
  SokolovZelevinsky89), with the flags of the study. None of the seven was already present under another key. The
  other works cited by the section (Moldauer67, MahauxWeidenmuller, VWZ, Wigner55, Smith60, Atas, GGV16,
  JiaVerbaarschot) were already in the list.
- Figures: the six `sykopen_fig*.png` files of the study copied into `figs/`; Section 18 uses two (Figures 15, 16).
- Scripts and data: `scripts/sec_o_syk_open/` (12 files) and `data/sec_o_syk_open/` (22 files), with the table of
  `scripts/README.md` extended. Changes to the copies are listed there: output paths; `queue.sh` takes the ssh
  destination, the working directory and the job wrapper from environment variables; the timing line with a local
  path removed from `zeta_side.log`; one file renamed `units_and_store.txt`. The copies contain no
  absolute local path, machine name, address or user-and-host string (checked by search).
- `ANSWERS_2026-12-01.md`: a note of correction appended (the answer of 1 December on the forces read "one lossless
  channel" without the distinction made here).
- Author line and status wording (the footnote of the title, "not released") unchanged. The date line and the PDF
  title field now say "Draft of 2 December 2026 after version 2" and name Section 18 and the correction.

### Changed passages, in the order of the files (before and after, one line each)

"..." marks text left out; formulas are written in plain text.

1. `main.tex`, PDF title field. Before: Draft of 1 December 2026 after version 2 After: Draft of 2 December 2026 after version 2
2. `main.tex`, date line. Before: Draft of 1 December 2026 ...: Sections 15-17 added ... (not released; ... applied to these three sections) After: Draft of 2 December 2026 ...: Sections 15-17 (1 December) and Section 18 (2 December) added ..., and the reading of the bridge thickness corrected (not released; ... applied to Sections 15-17)
3. `main.tex`, abstract, paragraph 2 (definition of the objects). Before: ... and the bridge kernel K_a is a stored-energy form. At a given a ... After: ... stored-energy form. These are identities of function class. The thickness a is not a width of the one-channel kind ...: it is the same absorption on every level, the unshifted function read at complex energy t + ia. At a given a ...
4. `main.tex`, abstract, paragraph 3 (nucleus). Before: shares the function class and the algebra ... in the elastic one-channel idealisation, and nothing else; the measured ... After: ... and nothing else: in a system with one channel the width of a level is its coupling to the channel and fluctuates ..., whereas the common width 2a is uniform absorption, whose nuclear counterpart is the radiative width and not the neutron width; the measured ...
5. `main.tex`, abstract, item (8). Before: ... the losslessness is the statement to be proved, and the forces have no counterpart. After: ... and the forces have no counterpart; the chain ends at the function class, and the width that a level has in that channel is not the counterpart of the bridge thickness (item 11).
6. `main.tex`, abstract, new paragraph (11) before the closing paragraph. Before: (no paragraph on Section 18) After: new paragraph (11): SYK with one and with M channels; one channel differs (Porter-Thomas, Fyodorov-Sommers); two-rail system = limit M to infinity = uniform absorption; 3 % for kappa <= 0.34, 0.93 to 0.61 for kappa = 0.6 to 4; function class unchanged, thickness read as uniform absorption
7. `main.tex`, abstract, count of tests. Before: records 84 tests and comparisons (12 ... and 72 from the later ones) After: records 91 tests and comparisons (12 ... and 79 from the later ones)
8. `main.tex`, list of input files. Before: \input{sec_n_hawking} After: \input{sec_n_hawking} \input{sec_o_syk_open}
9. `sec_a.tex`, Section 1.1, part (i) of the answer. Before: ... The model is this reading; it is defined from xi and adds no input to it. After: ... adds no input to it. "One-channel" names the function class (S_a is a scalar). It does not mean that the width of each resonance is the coupling of its level to one channel: the shift a is the same absorption on every level.
10. `sec_a.tex`, Section 1.1, paragraph on the sections added later. Before: (no paragraph on Section 18) After: new paragraph: Section 18 added on 2 December 2026; function class unchanged; the bridge thickness is uniform absorption, not the width a level has through its coupling to one channel
11. `sec_a.tex`, Section 1.3, paragraph "The two-rail system". Before: ... S_a is the object compared with an S-matrix. For a >= 1/2 ... After: ... compared with an S-matrix. The comparison is one of function class; the common width 2a of the resonances of S_a is uniform absorption and not a coupling of each level to a channel. For a >= 1/2 ...
12. `sec_a.tex`, Section 1.4 (summary of findings), item 1. Before: item 1 ends: ... (stored energy) (Section 4). After: item 1 adds: This is a statement of function class. The thickness a is not the width that a level has through its coupling to one channel: it is uniform absorption, tau_a(t) = 2 Im R_zeta(t + ia).
13. `sec_a.tex`, Section 1.4, item 5. Before: differ in symmetry class, in width statistics, in level density law and in transmission coefficient; they share ... After: differ in symmetry class, in width statistics, in level density law, in transmission coefficient and in the way the continuum is coupled (one channel with a random vector against the same absorption on every level); they share ...
14. `sec_a.tex`, Section 1.4, item 16 (forces). Before: ... the forces have no counterpart. The crossing-symmetric ... After: ... the forces have no counterpart. The chain ends at the function class: the width that a nuclear level has in its one channel is not the counterpart of the bridge thickness (item 19). The crossing-symmetric ...
15. `sec_a.tex`, Section 1.4, new item 19. Before: (18 items) After: new item 19: SYK with one channel (Porter-Thomas, Fyodorov-Sommers) differs from the two-rail system; M channels: (2/(beta M))(1 - M/n); two-rail system = uniform absorption; 3 % for kappa <= 0.34 and 0.93, 0.89, 0.79, 0.61 for kappa = 0.6 to 4; corrected reading of the thickness
16. `sec_b.tex`, Section 4.1, after the paragraph "Resonances": new paragraph. Before: (no such paragraph; the text read the common width 2a beside one-channel widths without comment) After: new paragraph: the one-channel objects are an identity of function class; the width 2a is not the coupling of a level to a channel; tau_a(t) = 2 Im R_zeta(t + ia); the bridge thickness is uniform absorption (complex energy t + ia; diag(g_n) - ia; infinitely many weak channels); passivity statements unchanged
17. `sec_b.tex`, Section 4.4, text under the table of four vocabularies. Before: ... positivity is the statement equivalent to RH. After: ... equivalent to RH. The rows are statements of function class. In the second row "one-channel" describes the class of m_a and S_a; it does not say that the width 2a is the coupling of each level to one channel.
18. `sec_b.tex`, Section 4.6 (optical model), new closing paragraph. Before: (subsection ended with the falsifier; "black" was read as strong coupling to one channel) After: new paragraph: the thickness is the absorption of the optical model (collision function read at complex energy; tau_a = 2 Im R_zeta(t + ia)); |S| < 1 off the axis is absorption; passive on the shifted line is (T); transmission = Moldauer relation for many weak channels; one-channel coupling is tanh(pi kappa/2) < 1
19. `sec_b.tex`, Section 4.7 (effective Hamiltonian), sentence on the realisation. Before: ... consistency check of the realisation "real levels plus one decay channel": ... not an independent computation of zeros. After: ... not an independent computation of zeros. The rank-one matrix is one representation of S_a. Another is diag(g_n) - ia, the same width on every level, and that one is the physical reading: in the rank-one form e_n and w_n are tied to each other by the common width; an independent channel vector gives fluctuating widths.
20. `sec_b.tex`, Figure 4 (effective Hamiltonian), caption. Before: Left: eigenvalues of H_eff = diag(e_n) - i v v^T against g_n - ia. Right: ... After: Left: ... against g_n - ia (a one-channel representation of S_a; the common depth a is uniform absorption). Right: ...
21. `sec_b.tex`, Section 5.2, paragraph "The idealisation", fourth item. Before: ... Its counterpart on the zeta side is S_a read on a horizontal line Im z = c > 0 ... ANALOGY. After: ... ANALOGY. The Reich-Moore denominators are the shift E -> E + i Gamma_gamma/2, the same for every level, and Gamma_gamma is a sum over many weak photon channels. The bridge thickness is a shift of this kind, a <-> Gamma_gamma/2 (ANALOGY).
22. `sec_b.tex`, Section 5.2, the correspondence (after the display for R_zeta). Before: (the correspondence listed R <-> m_a, gamma^2 <-> w_n, U <-> S_a and the causality bound; the width 2a was left to be read as a one-channel width) After: new paragraph: the width of a resonance is not in this list; Gamma_lambda = 2 P gamma_lambda^2 is the coupling of a level to the channel; 2a is the shift of R_zeta to Im z = a, the same for every level; nuclear counterpart Gamma_gamma/2, not the neutron width
23. `sec_b.tex`, Section 5.2, "Where the correspondence breaks", item (d). Before: (d) The nucleus has many channels; the two-rail system has one, so the symmetry of the S-matrix is empty. After: (d) The nucleus has many channels; S_a is a scalar, so the symmetry of the S-matrix is empty. The scalar is a determinant: ... the same absorption on every level (limit of infinitely many weak channels), not one channel to which each level is coupled with a strength of its own.
24. `sec_b.tex`, Section 5.2, "Where the correspondence breaks", item (f), last sentence. Before: ... the two-rail system is strongly coupled at every height above the first few zeros. After: ... the two-rail system absorbs strongly at every height above the first few zeros. This is not strong coupling of the levels to one channel: T = 1 - exp(-2 pi kappa) is the summed transmission of the weak channels of uniform absorption; the one-channel coupling tanh(pi kappa/2) stays below 1.
25. `sec_b.tex`, Table 4 (reduced widths), caption. Before: ... The nuclear widths are elastic partial widths from a Reich-Moore fit. After: ... Reich-Moore fit. The w_n are the residues of m_a in its one-channel form; they are not couplings of independent levels to a channel, and their regularity follows from the common width 2a.
26. `sec_b.tex`, Section 5.4, paragraph after the variance formula. Before: The widths are deterministic arithmetic functions of position: the nuclear channel vector is random relative to the eigenvectors, the ladder's is fixed by the primes. After: The widths are deterministic arithmetic functions of position. The earlier wording ... is corrected: the w_n are not couplings of independent levels to a channel; their near-uniformity follows from the common width 2a (SYK levels with equal widths: 7e-5 to 0.016 against 4e-5 to 0.015). The difference from the nucleus is in the way the continuum is coupled.
27. `sec_c.tex`, Section 8.2, item on the reduced widths. Before: ... values of an arithmetic function with small mean-square fluctuation V(a). After: ... V(a). The regularity is that of any spectrum whose resonances all have the same width: it reflects uniform absorption, not a property of the zeros and not a channel vector fixed by the primes.
28. `sec_c.tex`, Section 8.2, item on "black". Before: ... the ratio of width to spacing grows as (a/pi) log(t/2 pi). After: ... grows as (a/pi) log(t/2 pi); the absorption is the same on every level and is not the coupling of the levels to one channel.
29. `sec_c.tex`, Table 6 (candidate realisations), row "Compound nucleus". Before: ... wrong density law, random instead of arithmetic widths, many channels ... After: ... wrong density law, widths that fluctuate from level to level (one channel with a random vector) instead of one common width (uniform absorption), many channels ...
30. `sec_c.tex`, Section 8.4, text above the table of tests: range of rows. Before: Rows P13 to P84 list the tests After: Rows P13 to P91 list the tests
31. `sec_c.tex`, Section 8.4, table of tests, row P5. Before: P5 outcome: Confirmed as a consistency check: 649 zeros, worst error 1.6e-6. After: P5 outcome adds: The one-channel H_eff is a representation of S_a; the common width is uniform absorption, not a coupling of each level to the channel.
32. `sec_c.tex`, Section 8.4, table of tests, new rows P85 to P91. Before: (table ended at P84) After: new rows P85 to P91: theorems checked on SYK; reduced widths (differs); widths of one channel (differs); M channels and the limit; equal widths on SYK levels (agrees for kappa <= 0.34, 0.93 to 0.61 above); map g = tanh(pi kappa/2M); long range (differs)
33. `sec_c.tex`, Section 8.4, text below the table of tests: count of rows. Before: The table has 84 rows: 12 from ... After: The table has 91 rows. Seven (P85 to P91) are from Section 18, added on 2 December 2026: ... Of the other 84, 12 are from ...
34. `sec_c.tex`, Section 9 (open questions), item 5. Before: ... For a = 1/2 the modular surface is such a system; for a > 1 Suzuki's formula gives one. After: ... gives one. By Section 18 such a system is not a generic system with one channel: all its resonances have the same width, which a chaotic system with one open channel has at no coupling ... The physical reading of S_a is uniform absorption on the levels g_n.
35. `sec_c.tex`, Section 9 (open questions), item 14. Before: ... the two-rail object is one-channel and carries no symmetry-class information. After: ... the two-rail object is a scalar function (one-channel as a function class) and carries no symmetry-class information.
36. `sec_c.tex`, Section 10 (what was not done), paragraph on Sections 15 to 17. Before: Not done: ... widths of the SYK model in a channel; ... After: Not done: ... widths of the SYK model in a channel (computed since: Section 18); ...
37. `sec_c.tex`, Section 10 (what was not done), new paragraph on Section 18. Before: (no paragraph on Section 18) After: new paragraph: Section 18 added on 2 December 2026; the reading of the bridge thickness corrected in the sections listed; no identity, theorem or number changed; what was not done; tests 84 -> 91 rows, dictionary 74 -> 79 rows
38. `sec_d.tex`, Appendix A (data provenance), new paragraph on Section 18. Before: (no paragraph on Section 18) After: new paragraph: provenance of the SYK runs with channels (one graphics processor, 16 jobs, 3.6 hours, seeds 1000 + N), the zeros used, and the script and data directories
39. `sec_d.tex`, Appendix C (dictionary), introduction. Before: Rows 55 to 74 were added on 1 December 2026 ..., with the same conventions. After: ... with the same conventions. Rows 75 to 79 were added on 2 December 2026 for Section 18; row 75 is the corrected reading of the bridge thickness, and rows 4, 5, 8, 9, 24, 25, 55, 68, 71 and 72 were changed with it (the function class of row 2 is unchanged).
40. `sec_d.tex`, Dictionary, row 4 (resonance poles), last column. Before: Ladder widths all equal; nuclear widths random; ... After: Ladder widths all equal; nuclear neutron widths random. The common width is uniform absorption, not the coupling of each level to a channel (row 75); ...
41. `sec_d.tex`, Dictionary, row 5 (reduced widths), last column. Before: The nuclear channel vector is random relative to the eigenvectors; the ladder's is fixed by the primes After: The nuclear channel vector is random relative to the eigenvectors. The ladder's w_n are not couplings of independent levels to a channel: their uniformity follows from the common width (rows 75, 78)
42. `sec_d.tex`, Dictionary, row 8 (effective Hamiltonian). Before: ... one channel; eigenvalues g_n - ia to 1.6e-6 | ... | The ladder's H_eff is assembled from xi itself After: ... to 1.6e-6. The same poles from diag(g_n) - ia (row 75) | ... | ... assembled from xi itself. The rank-one form is a representation of S_a; it does not say that each level is coupled to one channel with a strength of its own
43. `sec_d.tex`, Dictionary, row 9 (optical model), last column. Before: The ladder tends to complete absorption; the nucleus is weakly coupled to its neutron channel at these energies After: ... at these energies. The ladder's transmission is the summed transmission of the weak channels of uniform absorption (row 75), not that of one strongly coupled channel
44. `sec_d.tex`, Dictionary, row 24 (overlapping resonances), last column. Before: ... one channel, equal widths; overlap grows logarithmically, not exponentially After: ... a scalar S_a with equal widths, which is uniform absorption and not one channel (row 75); overlap grows logarithmically, not exponentially
45. `sec_d.tex`, Dictionary, row 25 ("fluid"), second column. Before: ... a nearly black one-channel absorber After: ... a nearly black absorber, the same absorption on every level (row 75)
46. `sec_d.tex`, Dictionary, row 55 (forces), last column. Before: ... for the ladder nothing does After: ... for the ladder nothing does. The chain from the forces ends at the function class: the width of a level in the one nuclear channel is not the counterpart of the thickness (row 75)
47. `sec_d.tex`, Dictionary, row 68 (losslessness). Before: |S_a| = 1 on the real axis; |S_a| < 1 on Im z = h > 0 After: |S_a| = 1 on the real axis; |S_a| < 1 on Im z = h > 0; the thickness a is itself a shift of this kind, applied to R_zeta (row 75)
48. `sec_d.tex`, Dictionary, row 68, last column. Before: ... one channel and no entropy against e^S states After: ... a scalar function and no entropy against e^S states
49. `sec_d.tex`, Dictionary, row 71 (compound levels and widths), second column. Before: Poles g_n - ia: many real parts, one width After: Poles g_n - ia: many real parts, one width (uniform absorption, row 75)
50. `sec_d.tex`, Dictionary, row 72 (interior), last column. Before: ... one channel, no entangled state After: ... a scalar S_a, no entangled state
51. `sec_d.tex`, Dictionary, new rows 75 to 79. Before: (dictionary ended at row 74; no row stated what the bridge thickness is physically) After: new rows 75 to 79; row 75 (corrected reading): bridge thickness a is not a coupling of each level to one channel but uniform absorption, R_zeta read at complex energy t + ia; nuclear counterpart Gamma_gamma/2, not the neutron width
52. `sec_g_heavy.tex`, Section 13.5, paragraph "Absorption". Before: ... this is Moldauer's relation with Gamma/D = kappa. At kappa = 1 it is 0.9981. After: ... with Gamma/D = kappa. In that relation 2 pi Gamma/D is the sum of the transmission coefficients of the open channels. A width 2a common to all levels is the limit of infinitely many channels of vanishing transmission with the sum fixed, that is, uniform absorption; it is not one channel of transmission 1 - exp(-2 pi kappa). At kappa = 1 it is 0.9981.
53. `sec_g_heavy.tex`, Section 13.5, paragraph "Verdict", item (iii). Before: (iii) There is one channel and all widths are equal; there is no Porter-Thomas law. After: (iii) S_a is a scalar and all widths are equal; there is no Porter-Thomas law. Equal widths are not what one open channel gives: ... relative variance at least 2/nu at every coupling, and equal widths are the limit of infinitely many weak channels, uniform absorption.
54. `sec_g_heavy.tex`, Table 13 (three systems in the limit of large size), row "what fluid means". Before: ... a nearly black one-channel absorber; no bulk ... After: ... a nearly black absorber with the same absorption on every level; no bulk ...
55. `sec_k_path.tex`, Table 19 (the physical path against the model path), row 1-2, last column. Before: widths equal against Porter-Thomas; one channel; the measured neutron channel is lossy; ... After: widths equal against Porter-Thomas, that is, uniform absorption against one channel; the measured neutron channel is lossy; ...
56. `sec_l_forces.tex`, Section 15, opening paragraph. Before: ... and are not reopened. After: ... and are not reopened. One reading in the chain of Section 15.1 was corrected on 2 December 2026: the chain ends at the function class, and the width that a level has through its one channel is not the counterpart of the bridge thickness.
57. `sec_l_forces.tex`, Section 15.1, chain "from the forces to the object of the comparison", step 6. Before: step 6: ... the positivity of its residues is the statement equivalent to RH, and nothing in steps 1 to 5 supplies it. After: step 6 adds: The identity is one of function class and goes no further. In steps 3 to 5 the width of each level is its coupling to the one channel ... The common width 2a is not such a coupling. It is the same absorption on every level: R_zeta read at complex energy t + ia, or infinitely many weak channels; passive on the shifted line when tau_a > 0.
58. `sec_l_forces.tex`, Section 15.1, paragraph after the chain. Before: ... and the two-rail system has nothing that plays that part. After: ... plays that part. In particular the short range of the force, which gives the nucleus its one neutron channel (step 3), has no counterpart: the continuum of the two-rail system is coupled to every level in the same way.
59. `sec_l_forces.tex`, Section 15.5 (summary), item 1. Before: ... The model has no counterpart of the forces. After: ... no counterpart of the forces. The chain from the forces ends at the function class; the bridge thickness is uniform absorption and not the width of a level in one channel.
60. `sec_n_hawking.tex`, Section 17.2, "Which side the model matches", item (ii). Before: ... a greybody factor exponentially (...). After: ... exponentially (...). The thickness a is itself a shift of this kind, applied to R_zeta: uniform absorption.
61. `sec_n_hawking.tex`, Section 17.2, item (iii). Before: It breaks because the model has one channel and no entropy, ... After: It breaks because S_a is a scalar function with no entropy, ...
62. `sec_n_hawking.tex`, Section 17.5, verdict (ii). Before: ... not e^S microstates. After: ... not e^S microstates. A width common to all members is not what a model of a horizon with one decay channel gives: in the light-ring family it is one classical decay rate, in the model uniform absorption.
63. `sec_n_hawking.tex`, Table 28 (interior against the model), row on the reflections. Before: ... one channel and no entangled state. After: ... a scalar S_a and no entangled state.
64. `sec_n_hawking.tex`, Section 17.8, limits. Before: ... were not computed. After: ... were not computed in this section (computed since: Section 18).
65. `sec_n_hawking.tex`, Section 17.8, computations that could be done next, item (a). Before: (a) Open one channel in SYK ... (the comparison of Section 5.4, for a horizon model). After: (a) ... for a horizon model); done, Section 18.
66. `refs.tex`, note on verification. Before: ... begin with FS. After: ... begin with FS. The seven entries for Section 18 were added on 2 December 2026 at the end of the list, with the flags of the study (searches of 1 December 2026).
67. `refs.tex`, seven new entries at the end. Before: (seven works not in the list) After: added: FyodorovSommers97, GoparMelloButtiker96, LSSS95, Lyuboshitz77, SavinFyodorovSommers01, Simonius74, SokolovZelevinsky89 (none was already present under another key)

New files: `sec_o_syk_open.tex`; `figs/sykopen_fig1_reduced_widths.png`, `sykopen_fig2_widths_one_channel.png`,
`sykopen_fig3_time_delay.png`, `sykopen_fig4_many_channels.png`, `sykopen_fig5_autocorrelation.png`,
`sykopen_fig6_maxima_rigidity.png`; `scripts/sec_o_syk_open/*`; `data/sec_o_syk_open/*`.

### Changes made to the text of the study when it became Section 18

68. Opening sentence. Before: "... the computation proposed at the end of Section 17.7 (statistics) ..." After: "... proposed at the end of Section 17.8 (summary, limits, and computations not done) ...", where the proposal is; the name of the model written out; a sentence added that the outcome corrects one reading of Sections 4, 5, 13 and 15.
69. Answer paragraph. Before: ends "... more rigid than a unitary-class spectrum." After: adds "The bridge thickness is therefore read as uniform absorption and not as the coupling of each level to one channel (Section 18.5)."
70. Section 18.3, last sentence. Before: "by (f) one channel gives equal widths only on a picket fence." After: "By (f) equal reduced widths give equal widths on a picket fence. On levels that are not equally spaced, one channel gives equal widths only when the closed levels and the reduced widths are tied to each other as in Table 33, which no vector chosen independently of the levels provides." (The earlier sentence contradicted Table 33 and the two-rail system itself, both of which are one-channel forms with equal widths on levels that are not equally spaced.)
71. Section 18.4. Before: "The picket on SYK levels has the sine-kernel variance ... within its errors." After: "... within 2 % (+1.3, +1.6, +1.5, 0.0, -1.3 % at kappa = 0.2, 0.34, 1, 2, 4; up to 3 standard errors; its realised overlap is 0.6 % below the nominal kappa)." (0.918 +- 0.004 against 0.906 is 3 standard errors.)
72. Verdict 3. Before: "... agree with the two-rail system within 3 %, 1 % and 3 % for kappa <= 0.34; for kappa >= 0.6 the two-rail variance is lower by the factor 0.934 to 0.606". After: the same, with "the variance being compared with the sine-kernel value (against the measured row of Table 32 the two-rail variance is lower by 2.6 % at kappa = 0.2 and 4.6 % at kappa = 0.34)" and "lower than the sine-kernel value by the factor 0.934 to 0.606".
73. New Section 18.5 "The reading of the bridge thickness" (unchanged function class; corrected reading in three equivalent forms; consistency of the two descriptions with the passivity theorems and the optical model; the corrected dictionary row). New heading 18.6 "Limits and falsifiers" over the existing paragraph; labels added to the subsections.
74. The header comment and the commented bibliography block of the study's file were not carried over (the entries are in `refs.tex`).

### The corrected dictionary row (row 75, as written)

Nucleus: "Width of a level. Neutron width Gamma_(lambda n) = 2 P gamma_lambda^2: the coupling of that level to the one
neutron channel, a property of the level, Porter-Thomas distributed. Radiative width Gamma_gamma (mean 23.3 meV): a
sum over many weak photon channels; in the Reich-Moore form it is the shift E -> E + i Gamma_gamma/2 of every level."
Twin ladder: "Bridge thickness a: not a property of a level and not a coupling of each level to one channel. It is
uniform absorption: the function R_zeta = -Xi'/Xi = sum 1/(g_n - z) read at complex energy t + ia,
tau_a(t) = 2 Im R_zeta(t + ia); equivalently S_a = det S for H_eff = diag(g_n) - ia; equivalently the limit M -> infinity
of weak channels with total transmission 2 pi kappa. |S| < 1 off the real axis is absorption, and 'passive on the
shifted line' is tau_a > 0 (theorem for a >= 1/2; for all a > 0 equivalent to RH). The one-channel form m_a,
diag(e_n) - i v v^T (rows 2, 8) is another representation of the same function." Horizon column: "SYK with M
equivalent channels: relative variance of the widths (2/(beta M))(1 - M/n), zero in the limit; a black hole coupled
to a bath through a few operators is on the few-channel side." N-T: "IDENTITY of function class (row 2), unchanged.
ANALOGY a <-> Gamma_gamma/2; the reading 2a <-> Gamma_(lambda n) is withdrawn." T-H: "THEOREM for the limit; NUMERICAL
OBSERVATION for the approach." Where it breaks: "'Infinitely many channels' is only the displacement of the line by
a: it restates the definition of S_a and carries no information on the zeros. Photon channels are countable decay
modes with Gamma_gamma/D of about 1e-3; the fluctuation of Gamma_gamma in the file was not examined."

### Section, table and equation numbers

The new section is 18. The former Sections 18 (limiting temperature), 19 (fluid) and 20 (strings) are now 19, 20
and 21; all cross-references are symbolic and follow. New tables 30 to 33 and figures 15, 16; new equations (80) to
(84). The script directories were not renamed (mapping in `scripts/README.md`).

### Build

`latexmk -pdf -outdir=<temporary directory> main.tex`; PDF copied in place.
`nucleus-horizon-twin-ladder.pdf`: 145 pages (134 in the draft of 1 December 2026). No undefined reference or
citation, no multiply defined label; widest overfull box 8.8 pt (the earlier one). No build by-products are left
in the directory.

### Found and not resolved

- `summary.json` of the study (read by `make_figs.py` and `report_numbers.py`) is not among the files of the study,
  nor are the `one_*.npz` files for N = 16 to 28 and the controls and the `multi_*.npz` files; so the figures and
  Tables 31 and 32 cannot be regenerated from the repository alone. Not copied from elsewhere.
- The same three wordings corrected in items 70 to 72 remain in the study's own files (the working note
  and its TeX section, not published), which were not edited.
- The formula of Fyodorov and Sommers for one channel is quoted from memory (flag in `refs.tex`); it was not
  compared with the source.
- The fluctuation of the radiative width from level to level in the U-238 file was not examined, so
  `a <-> Gamma_gamma/2` is labelled ANALOGY and carries no number.
- The standalone copies of earlier sections (not part of this release; for example that of the heavy-nucleus section: "one channel and all widths are equal",
  "a nearly black one-channel absorber") are dated originals of sections of the paper and were not edited.
- `From_Nucleus_To_Horizon.pdf` (released version 2, standalone copy of Section 14) was not rebuilt; its row 1-2
  still reads "widths equal against Porter-Thomas; one channel". Its source inputs `sec_k_path.tex`, which now
  carries one reference to Section 18.5, and its preface names references to Sections 1 to 13 and 15 to 17 only.
- Not rerun: any script of Section 18 (the copies compile; `queue.sh` passes a syntax check).

---

## Release as version 3 (3 December 2026)

Made by an AI system (Claude) at the author's request. No person has checked it.

- The text of the draft of 2 December 2026 is released as version 3. Changed for the release: the date line and
  the PDF title field of `main.tex` ("Version 3, 3 December 2026" in place of "Draft of 2 December 2026 after
  version 2 ... not released"); a paragraph "Changes since version 2" at the head of Section 1.6
  (`v2_record.tex`, whose title is now "Versions 2 and 3: ..."); one source comment in `sec_o_syk_open.tex`.
  No other sentence, formula, number, table or figure of the draft was changed.
- `v2_related.tex` is the list of version 2 with the correction of 2 December 2026 (entry for Baiying Liu), as
  already published; the working copy of the draft still had the list before that correction.
- `nucleus-horizon-twin-ladder.pdf` rebuilt: 145 pages, no undefined reference or citation, no multiply defined
  label.
- `From_Nucleus_To_Horizon.pdf` (Section 14 alone) rebuilt, because its source `sec_k_path.tex` changed in the
  revision of 2 December 2026 (rows 1-2 of the table: "one channel" replaced by the reading as uniform
  absorption, with a reference to Section 18.5): 26 pages (24 in version 2; the two pages are the longer list
  of references, which is that of the paper). Version line and preface updated; section, equation, table and
  figure numbers equal those of the paper (Section 14, equations 65 to 68, Tables 14 to 20, Figures 11, 12).
- `ANSWERS_2026-12-01.md` and `REFEREE_2026-12-01.md` are released as `ANSWERS.md` and `REFEREE.md`, each with a
  head note; the status sentence of `ANSWERS.md` was brought to the wording of the verification record.
- Scripts and data of Sections 15 to 18: released as described at the head of `scripts/README.md`. Not stored:
  18 run logs, the eleven ENDF/B-VIII.0 extracts (third-party data; fetch command and SHA-256 values given),
  `data/sec_o_syk_open/zeta_side.npz` (regenerable in 8 s).
- References to the unpublished working note of the open-channel study were reworded in this file (4 places) and
  in `scripts/README.md` (2 places); the note itself is not released, and only what was taken into Section 18 is.
- Not done: no script was rerun for the release; no person has read the new sections.

## Revision of 6 December 2026 (2026-12-06): the finite-height variance formula corrected; Section 19 added

Made by an AI system (Claude). No person has checked it. Nothing in this revision is evidence for or against the
Riemann Hypothesis. No theorem, identity or equivalence of the earlier sections was changed; one heuristic formula
was replaced by a conjectural formula of the literature, and the table columns computed from it were recomputed.
The author line and the statements on the status of the paper and of RH were not changed. This entry was
written for the working draft of that date; the draft was released, with the revision of 7 December 2026, as
version 4 (last entry of this file).

### The correction

Before (all versions up to the draft of 2 December 2026): for bridge thickness `a < 1/2` the variance of the time
delay in a window at height `t` was taken as

    4V(a) - <(t/2pi)^(-2a)> / (2a^2),      written in the text as
    2 sum_{n <= t/2pi} Lambda(n)^2 n^(-1-2a) + (L/a)(t/2pi)^(-2a),  L = log(t/2pi)   ("truncated", heuristic),

with the limit `L/a - L^2` for `a << 1/L`.

After:

    (1/T) int_T^2T tau~_a(t)^2 dt = 4V(a) - C(a) <(t/2pi)^(-2a)> + O(T^(-1/2+eps)),
    C(a) = -2 zeta(1-2a) zeta(1+2a) A(2a),
    A(eta) = prod_p (1 - p^(-1-eta)) (1 - 2/p + p^(-1-eta)) / (1 - 1/p)^2 = prod_p [1 - (1 - p^(-eta))^2/(p-1)^2],

equation (86), label `eq:lim-finite`, Section 20.3. `C(a) = 1/(2a^2) + 4V_0 + O(a)` with `4V_0 = -3.1463`, so the
earlier form is the leading term of the coefficient at small `a`; `C = 197.271, 47.6125, 6.33550` at
`a = 0.05, 0.1, 0.25` (earlier: 200, 50, 8). `4V(a) - C(a) = O(a)`, so for `a << 1/L` the corrected form is
`(1 - e^(-2aL))/(2a^2) + O(aL) = L/a - L^2 + ...` with no constant term (the earlier form had the constant
`4V_0`).

Status, as written in the paper. Conjectural: the formula is Theorem 2.5 (equation (2.12)) of Conrey and Snaith,
"Applications of the L-functions ratios conjectures" (arXiv:math/0509480, read on 6 December 2026) with both
shifts equal to `a`; it is derived there from the ratios conjecture of Conrey, Farmer and Zirnbauer (their
Conjecture 2.1), the paper assumes RH throughout, and the stated range is `1/log T << a < 1/4`. For
`1/4 <= a < 1/2` the paper uses the same expression as an extrapolation and says so. The pair-correlation form is
their Theorem 4.1 (equations (4.25) to (4.27), principal value at r = 0); integrating it against the overlap of
two Lorentzians gives the same expression from the residue at `r = -2ia`, a formal step because that theorem is
stated for test functions holomorphic in `|Im r| < 2`. First found heuristically by Bogomolny and Keating.
Proved: only the limit `4V(a)` (Proposition 20.3: without hypothesis for `a >= 1/2`, under RH for `0 < a < 1/2`).
Identity (checked numerically): the two product forms of `A`; `(zeta'/zeta)'(s) - B(s-1) = sum Lambda(n)^2 n^(-s)`;
the expansions of `C(a)` above (to `a = 0.002`). Numerical: everything in the next paragraph.

Recomputation for this revision (`scripts/sec_p_real_data/variance_zeros.py`; pair sums on Odlyzko's `zeros6`,
sha256 of the `.gz` file `6acacb47...86d155da`; python with numpy and mpmath under an 8 GB cap):

| zeros | a | measured | block error | earlier form | corrected form | earlier, rel. | corrected, rel. |
|---|---|---|---|---|---|---|---|
| 1,000,001 to 2,000,000 | 0.05 | 137.272066 | 0.0124 | 136.430153 | 137.267334 | -0.61 % (68 errors) | -3.5e-5 (0.4) |
| | 0.1 | 43.882177 | 0.0049 | 43.654896 | 43.879673 | -0.52 % (47) | -5.7e-5 (0.5) |
| | 0.25 | 7.165687 | 0.00049 | 7.161033 | 7.165571 | -0.065 % (9.5) | -1.6e-5 (0.2) |
| 200,001 to 400,000 | 0.05 | 127.708790 | 0.0265 | 126.754770 | 127.723966 | -0.75 % | +1.2e-4 |
| | 0.1 | 42.347289 | 0.0136 | 42.053277 | 42.354531 | -0.69 % | +1.7e-4 |
| | 0.25 | 7.146695 | 0.0018 | 7.137491 | 7.146927 | -0.13 % | +3.3e-5 |
| 50,001 to 100,000 | 0.05 | 118.456859 | 0.0526 | 117.346636 | 118.444201 | -0.94 % | -1.1e-4 |
| | 0.1 | 40.666898 | 0.0314 | 40.271447 | 40.657783 | -0.97 % | -2.2e-4 |
| | 0.25 | 7.117362 | 0.0059 | 7.098383 | 7.115956 | -0.27 % | -2.0e-4 |
| 10^12+1 to 10^12+10^4 | 0.05 | 181.08 | 0.70 | 180.49 | 180.72 | not discriminating | |

The study's numbers for the first window (0.62, 0.52, 0.065 % low; agreement 6 parts in 10^5) are confirmed
(0.61 % here against 0.62 % there at a = 0.05: the same difference 0.842 divided by the measured value instead of
the predicted one). The earlier form is low by up to 0.6 % on the window of the test, and by up to 1.0 % on the
two lower windows of the same table. Further check on data not taken from a table of zeros
(`finite_height_tables.py`, stored ball-arithmetic grids of Section 18, windows of 3000 at 5e5 and 3e4): the
corrected form is within 1.1 standard errors of the measured variance at the five overlaps with a < 1/2; the
earlier form is 0.4 to 0.9 % low at overlap 0.1 to 0.34.

### Every changed passage for the correction (before and after)

1. `sec_j_limiting.tex`, remark after Proposition 20.3 (15.3 in the numbering of the 106-page version). Before:
   "... which is reached only as T -> infinity at fixed a. The proof of case (ii) ..." After: "... at fixed a; the
   approach to the limit is (86) below. The proof of case (ii) ...". The proposition and its proof are unchanged.
2. `sec_j_limiting.tex`, Table 37 (`tab:lim-var`), sixth column. Before: header "truncated", values 1.609, 6.993,
   37.05, 102.5, 317.6, 684.7 (t = 10^4) and 1.610, 7.163, 43.81, 137.4, 473.1, 1062.2 (t = 10^6). After: header
   "(86)", values 1.610, 7.026, 37.51, 103.6, 319.5, 686.9 and 1.610, 7.167, 44.02, 138.2, 475.0, 1064.6.
3. Same table, caption. Before: "'Truncated': 2 sum_{n <= t/2pi} Lambda(n)^2 n^(-1-2a) + (L/a)(t/2pi)^(-2a)
   (heuristic of Section 13.5). Sixth column: exact variance for sine-kernel points ..." After: "Sixth column: the
   right-hand side of (86) with the power averaged over the window (conjectural; for a >= 1/4 outside the range in
   which [Conrey-Snaith] state it; at a = 1/2, where C = 1, it differs from 4V by 2pi/t). Until 6 December 2026
   this column held the heuristic ..., with the values ..., lower by up to 1.2 %. Seventh column: exact variance
   for sine-kernel points ..." (the old text miscounted the sine-kernel column as the sixth).
4. `sec_j_limiting.tex`, paragraph after the tables. Before: "[NUM] (Table 37). At a finite height the 1/a^2
   divergence is rounded: for a >~ 1/L the measured variance is 4V(a) within 1.5 %; for a << 1/L it is
   L/a - L^2 + ..., the sum of isolated Lorentzians corrected by the repulsion of neighbouring zeros, and agrees
   with both rounded forms within 1.2 %. The crossover is at 2aL of order 1." After: a paragraph headed "The
   variance at finite height (corrected on 6 December 2026)" with equation (86), the definition of C and A, the
   status statement, the expansions of C, the two regimes, a paragraph "Correction" stating the earlier form, that
   it is the leading term of C, and the measured sizes of its error (0.61, 0.52, 0.065 % on zeros 1,000,001 to
   2,000,000; 0.13 to 0.97 % on the lower windows), and for Table 37: "4V(a) within 1.5 % for a >~ 1/L; (86)
   within 0.7 % in the twelve rows and within 0.35 % in the eight rows with a <= 0.1 (the sine-kernel form within
   0.35 % in the four rows with a <= 0.02)". The sentences on the reduced widths that follow are unchanged.
5. `sec_g_heavy.tex`, Section 13.5, sentence before (64). Before: "The behaviour of V(a) as a -> 0 and its
   rounding at finite height are in Section 20.3." After: "... and the form of the variance at finite height, (86),
   are in Section 20.3."
6. `sec_g_heavy.tex`, Table 12 (`tab:heavy-tau`), ninth column. Before: header "truncated". After: header "(86)".
   Six entries changed: 0.7142 -> 0.7184 and 0.3674 -> 0.3677 and 0.1660 -> 0.1659 (t_0 = 10^2, a = 1/4, 1/2, 1);
   0.3542 -> 0.3551 (10^4, a = 1/4); 0.1264 -> 0.1265 (10^10, a = 1/4); 0.1038 -> 0.1039 (10^12, a = 1/4). The
   other twelve entries are the same to four digits.
7. Same table, caption. Before: "'Truncated': diagonal prime sum cut at n <= t/2pi plus the term
   (L/a)(t/2pi)^(-2a) (heuristic)." After: "Ninth column: square root of the right-hand side of (86), with the
   power averaged over the window, over the measured mean (conjectural; outside the stated range of the formula
   for a >= 1/4; at a = 1/2 the correction to 4V is -2pi/t, at a = 1 it is below 3e-4 of 4V). Until 6 December
   2026 this column held the heuristic ...; six entries changed (...)."
8. `sec_g_heavy.tex`, text after Table 12. Before: "... and for a = 1/4 once the diagonal sum is cut at
   n <= t/2pi and the term (L/a)(t/2pi)^(-2a), L = log(t/2pi), is added (a heuristic of the type of [Berry;
   Bogomolny-Keating], not a theorem)." After: "... and for a = 1/4 once the finite-height term of (86) is included
   (within 0.15 % from 10^2 to 10^10; 0.6 % in the window of 200 units at 10^12). That term is a formula of the
   literature that follows from the ratios conjecture [Conrey-Snaith; Bogomolny-Keating], not a theorem; it
   replaced, on 6 December 2026, the heuristic of a prime sum cut at n <= t/2pi plus (L/a)(t/2pi)^(-2a), which
   amounts to its leading term for small a and was low by up to 0.6 % in the variance on the zeros numbered
   1,000,001 to 2,000,000 (Section 20.3)." (The exception at 10^12 was already present with the old column and
   was not stated before.)
9. `sec_k_path.tex`, Section 14.7, regime (a). Before: "the variance is that of separate Lorentzians, L/a - L^2
   with L = log(t/2pi), far below its limit 4V(a) (Section 20.3)". After: "... L/a - L^2 with L = log(t/2pi) to
   leading order in aL, far below its limit 4V(a) (the form at finite height, corrected on 6 December 2026, is in
   Section 20.3)".
10. `sec_o_syk_open.tex`, Section 18.4. Added after "... for kappa >= 1.": "(Added 6 December 2026: for
    kappa <= 1 the finite-height form (86) gives 0.997, 0.988, 0.972, 0.936, 0.886 for these ratios at
    kappa = 0.1, 0.2, 0.34, 0.6, 1, each within one standard error of the measured variance; the form used before
    that date gives 0.991, 0.982, 0.966, 0.934, 0.886.)" The measured ratios 0.996, 0.987, 0.970, 0.934, 0.885
    are unchanged.
11. `sec_c.tex`, table of tests, row P28. Before: "Window variance of tau_a: 4V(a) for a >~ 1/L, L/a - L^2 for
    a << 1/L | limit: as for P24; the rounded forms are heuristic; windows NUM | 4V(a) within 1.5 % for a >~ 1/L;
    both rounded forms within 1.2 % for a << 1/L". After: "... L/a - L^2 to leading order for a << 1/L; in between,
    (86) for a < 1/2 (corrected 6 December 2026, P92) | limit: as for P24; (86) is conjectural (ratios conjecture,
    quoted); windows NUM | 4V(a) within 1.5 % for a >~ 1/L; (86) within 0.7 % in the twelve rows and 0.35 % for
    a <= 0.1; the sine-kernel form within 0.35 % for a <= 0.02 ... The heuristic used before was lower than (86)
    by up to 1.2 % in these windows".
12. `sec_d.tex`, dictionary row 33, last column. Before: "in finite windows the divergence at a = 0 is rounded to
    L/a - L^2". After: "in finite windows the divergence at a = 0 is rounded: 4V(a) - C(a)(t/2pi)^(-2a) of (86)
    (conjectural; row 83), which is L/a - L^2 to leading order for a << 1/L".
13. `sec_a.tex`, Summary of findings, item on the heavy limit. Added after "in finite windows NUM).": "At finite
    height and a < 1/2 the variance is lower than 4V(a) by the term C(a)(t/2pi)^(-2a) of (86), a formula of the
    literature that follows from the ratios conjecture (conjectural); earlier versions used the leading term
    1/(2a^2) of C(a) and were low by up to 0.6 % on the zeros numbered 1,000,001 to 2,000,000 (corrected
    6 December 2026; item 20)."
14. `main.tex`, abstract: new paragraph (12) (see below) states the earlier form, its error and the corrected
    coefficient with its status. The earlier abstract did not quote the finite-height form.

Checked and not changed, with the reason:

- `sec_j_limiting.tex`, expansion `V(a) = 1/(8a^2) + V_0 + V_1 a + ...` and Table 36 (`tab:lim-V`): the prime sum
  at infinite height. `4V` at a = 0.05, 0.1, 0.25 recomputed by the identity and by a direct sum (197.787136,
  48.362297, 7.182845): equal to the table.
- "4V(a) ~ 1/(2a^2) as a -> 0" in dictionary rows 33 and 72, in `sec_n_hawking.tex` (table of the interior) and
  "sum Lambda(n)^2 n^(-s) ~ (s-1)^(-2)" in Section 13.5: statements about the same sum; they stand.
- Sine-kernel comparison values `(1 - e^(-2aL))/(2a^2)` (Tables 17, 37, Section 13.5, Section 18, Figure 12): a
  theorem about a comparison process, not the formula corrected here.
- Measured variances and ratios of Tables 12, 17, 32, 33, 37: measurements; unchanged.
- No figure used the earlier form (`figs/` unchanged; no figure script reads the `truncated` entries).
- The Observatory: no text of the paper quotes it (search for the word in all source files: none).

### The record: new Section 19

15. New file `sec_p_real_data.tex`, "Is anything here measurable? A search for predictions in experimental data"
    (5 pages), placed after `sec_o_syk_open.tex`: answer; criteria (kinds A, B, C and the five scores); the ranked
    table of the study's report; the three pre-registered tests with outcomes; the corrected formula and what
    else it touches; the status of the maxima constants in the literature (0.551: Brink and Stephen 1963; 0.712
    and 0.872 not found after a limited search); bottom line; the one proposed experiment with its limit; what is
    not worth pursuing; limits of the record. Table 34 (ranking), Table 35 (variance, recomputed for this
    revision). Numbers of tests 1 and 2, the maxima counts and the skewness are those of the study
    (a working note of the author, not published) and were not recomputed.
16. `sec_c.tex`: rows P92 to P97 added to the table of tests (91 -> 97 rows); "Rows P13 to P91" -> "P13 to P97";
    the paragraph after the table extended; new paragraph "Section 19" in "What was not done".
17. `sec_d.tex`: dictionary rows 80 to 83 with a heading row (79 -> 83 rows); the introduction of the appendix
    names them; new paragraph "Data of Section 19" in the data appendix (zeros6 with size and sha256, Planck
    files, the Maryland deposit, the trapped-ion table).
18. `main.tex`: `\input{sec_p_real_data}` after `sec_o_syk_open`; abstract paragraph (12); "91 tests and
    comparisons (12 ... and 79 ...)" -> "97 ... (12 ... and 85 ...)"; the date line and the PDF title now read
    "Draft of 6 December 2026 after version 2" and name Section 19 and the corrected formula. The author line,
    its footnote, the words "not released" and the last sentence of the abstract on the machine-checked proof are
    unchanged.
19. `sec_a.tex`: Summary of findings, new item 20 (written here as "item 12" until 7 December 2026; 12 is the
    number of the paragraph of the abstract); "Standard of evidence": the date of the new bibliography
    entries added to the sentence on flags.
20. `sec_k_path.tex`: Section 14.7 (after (68)): "..., which is the classical count of maxima of Brink and
    Stephen (Section 19.7)" added. Section 14.10. Before: "the density 0.551/Gamma for the Ericson case is derived
    here from the same formula and was not compared with the literature on Ericson fluctuations." After: "...,
    derived here from the same formula, is the constant of Brink and Stephen (identified on 6 December 2026 from
    the notes of the study of Section 19; the article was not read)."
21. `refs.tex`: nine entries added at the end, none a duplicate of an existing key (`ConreySnaith07`, `CFZ08`,
    `GGM01`, `FGLL13`, `BrinkStephen63`, `DietzRichterSamajdar15`, `Planck18V`, `ErbAnlage25`, `He21`); the note
    at the head of the list extended. `BogomolnyKeating`, `Berry88`, `Ericson63`, `Odlyzko` existed.
22. `scripts/sec_p_real_data/` (new): `variance_zeros.py`, `finite_height_tables.py` (written for this revision),
    and `study/` with 21 scripts of the study as written (no absolute path, machine name or address in any of
    them; all paths are arguments). `data/sec_p_real_data/`: the two result files. `scripts/README.md`: mapping
    table, a note under Section 15, the new section, the size line.

### Section, table and equation numbers

The new section is 19. The former Sections 19 (limiting temperature), 20 (fluid) and 21 (strings) are now 20, 21
and 22; Proposition 19.3 of the draft of 2 December is Proposition 20.3. New tables 34 and 35 (later tables moved
by two); new equation (86); no new figure. All cross-references are symbolic and follow.

### Build

`latexmk -pdf -outdir=<temporary directory> main.tex`; PDF copied in place.
`nucleus-horizon-twin-ladder.pdf`: 155 pages (145 in the draft of 2 December 2026). No undefined reference or
citation, no multiply defined label; widest overfull box 8.8 pt (the earlier one). No build by-products are left
in the directory.

### Could not be confirmed, or not done

- Read for the corrected coefficient: only the arXiv version of Conrey and Snaith. Its theorem and equation
  numbers are those of that version; the journal volume, year and pages are from memory. Not read: Bogomolny and
  Keating (1996); Conrey, Farmer and Zirnbauer (title and arXiv number from a search record); Goldston, Gonek and
  Montgomery (record confirmed; its content is quoted from later papers); Farmer, Gonek, Lee and Lester (record
  through citing papers).
- The stated range of the source is a < 1/4. The comparison at a = 1/4 is at the edge of that range, and the
  paper uses the expression up to a < 1/2 (and, in two table columns, formally at a = 1/2 and 1, where the term
  is at most 2pi/t) as an extrapolation.
- The O(T^(-1/2+eps)) error term is that of the conjecture; the measured agreement (6 parts in 10^5 on 10^6
  zeros) is of the size of the block errors and does not test it.
- Second height: no second table of zeros with enough zeros was available. The two lower windows are from the
  same table; the block of 10^4 zeros at the 10^12-th zero does not discriminate between the two forms (0.8
  against 0.5 block errors at a = 0.05).
- The pair-sum method uses full-line integrals for the pairs; its absolute accuracy is about 5e-5, which matters
  only for the identity rows a = 1/2, 1 (1.610359, 0.320919 here against 1.610402, 0.320966 on the study's grid).
- Tests 1 and 2, the maxima counts, the skewness and the class simulations were not recomputed; the scripts of
  `study/` were not rerun. The five references of the study (Brink and Stephen; Dietz, Richter and Samajdar;
  Planck; Erb et al.; He et al.) were not searched again and carry that flag; some titles and initials are from
  memory.
- "0.712 not found in the literature" rests on two searches made in the study; none was made for this revision.
- `From_Nucleus_To_Horizon.pdf` (standalone copy of Section 14) was not rebuilt; `sec_k_path.tex` now carries two
  references to Section 19 and the citation of Brink and Stephen.
- The files of the study were not edited; three of its scripts (not copied) contain a local path.
- The earlier scripts `s15_limiting/delay_small_a.py` and `s13_heavy/analyse.py`, `make_tables.py` still compute
  the earlier form; they are kept as the record and are superseded for the two columns by
  `sec_p_real_data/finite_height_tables.py`.

## Revision of 7 December 2026 (2026-12-07): the novelty wording on the maxima constant corrected; Section 19 revised from two later studies

Revised by an AI system (Claude) at the author's request. No person has checked this revision. Sources: the two
studies of 6 December 2026 that followed the study of Section 19, both working notes of the author, not
published: the sharpened test of the comb (report, pre-registration, figures, scripts) and the maxima constants
(theory, literature, data, pre-registration, proposal, figures, scripts). Their numbers are quoted and were not recomputed. No theorem, identity or
equivalence changed. The correction of 6 December (the finite-height variance formula) stands as entered above.

### Correction 2: the maxima constant sqrt(5)/pi is not new

What was wrong. Versions 1 to 3 presented the constant sqrt(5)/pi = 0.712 of the maxima law (equation (68)) as a
result of Section 14 ("What is new in this section: ... the count of maxima of tau_a per zero as a function of
kappa and the constant (68)"), said that the companion value 0.551 "was not compared with the literature", and
the draft of 6 December said that 0.712 "was not found in the literature after a limited search". The literature
search of the later study, and a check of three attributions on 7 December 2026, show:

- the autocorrelation function of the time delay, Gamma^2 (Gamma^2 - eps^2)/(Gamma^2 + eps^2)^2, is published:
  Shushin and Wardlaw (1992; in a scattering model whose poles are the zeros of zeta), Lehmann, Savin, Sokolov
  and Sommers (1995), Vallejos, Ozorio de Almeida and Lewenkopf (1998);
- the number sqrt(5)/pi as a density of maxima is published for the conductance of quantum dots, whose
  correlation function has that form: Barbosa, Hussein and Ramos (2013);
- the cross-section constant sqrt(3)/pi = 0.551 is reported as that of Brink and Stephen (1963), and the
  single-transfer-function value 0.562 is that of Schroeder and Kuttruff (1962: 3.91/T60).

So 0.712 per width for the time delay is Rice's formula applied to a published correlation function: an immediate
corollary of published results, not new theory. No source was found that states it for a time delay.

Level of the check of 7 December 2026 (web search and fetch, general queries only):

| attribution | checked how | result |
|---|---|---|
| Shushin and Wardlaw 1992, time-delay autocorrelation | publisher's abstract; the form of the function in Eckhardt, arXiv:chao-dyn/9303013, equation (15), text read | verified at that level; the article itself not read |
| Barbosa, Hussein and Ramos 2013, sqrt(5)/pi | arXiv:1306.5157, text read ("from sqrt(3)/pi to a new chaos number sqrt(5)/pi") | verified |
| Brink and Stephen 1963 | Crossref record (no abstract); Dietz, Richter and Samajdar, arXiv:1507.04966, text read | record verified; content "reported as" (the letter not read) |
| Schroeder and Kuttruff 1962, 3.91/T60 | Crossref record with deposited abstract | verified at the level of the abstract |

Passages changed for this correction (before -> after):

1. `sec_k_path.tex`, Section 14.7, after (68). Before: "..., which is the classical count of maxima of Brink and
   Stephen (Section 19.7)." After: "..., which is the classical count of maxima for many channels, reported as
   that of Brink and Stephen by [Dietz et al.] (Section 19.8). The limit sqrt(5)/pi is not new either: it is
   Rice's formula applied to the published autocorrelation function of the time delay of the class [three
   references], and the same number is published as a density of maxima for the conductance of a quantum dot,
   whose correlation function has that form [reference]; it is an immediate corollary of those results
   (Section 19.8; stated here on 7 December 2026). For the unitary class with equal widths the value holds within
   0.5 % for kappa >= 3.5, with corrections of -1.4 to +14 % below that (Section 19.4)."
2. `sec_k_path.tex`, Section 14.9, "What is new in this section". Before: "on the model side, the count of maxima
   of tau_a per zero as a function of kappa and the constant (68) [NUMERICAL OBSERVATION], and the outcomes ...".
   After: "on the model side, the count of maxima of tau_a per zero as a function of kappa on zeros and
   L-functions [NUMERICAL OBSERVATION] (the limit sqrt(5)/pi of the constant (68) is not new: it is a corollary
   of published results, Section 19.8; versions 1 to 3 listed the constant here as new), and the outcomes ...".
3. `sec_k_path.tex`, Section 14.10. Before: "the constant (68) rests on a Gaussian heuristic; the density
   0.551/Gamma for the Ericson case, derived here from the same formula, is the constant of Brink and Stephen
   (identified on 6 December 2026 ...; the article was not read)." After: "the constant (68) rests on a Gaussian
   heuristic, and its limit sqrt(5)/pi is an immediate corollary of published results (the autocorrelation
   function of the time delay, 1992 to 1998, and the same number for the conductance of a quantum dot, 2013;
   Section 19.8), which the versions before 7 December 2026 did not say; the density 0.551/Gamma ... is the
   constant reported as that of Brink and Stephen (identified on 6 December 2026 ...; checked on 7 December 2026
   through [Dietz et al.]; the letter itself was not read)."
4. `sec_g_heavy.tex`, Section 13.5, "Correlation length". Added after "the mark of a rigid spectrum": "this
   small-a form, with its zero at one width, is the published autocorrelation function of the time delay of the
   class [three references], Section 19.8". (The paragraph did not claim novelty; it did not cite the source.)
5. `sec_a.tex`, Summary of findings, the item on the path in mass. Added after "c -> sqrt(5)/pi for kappa >~ 2
   [NUMERICAL OBSERVATION]": "(the limit sqrt(5)/pi is an immediate corollary of published results on the time
   delay of chaotic scattering and is not new; item 20)".
6. `sec_a.tex`, Summary of findings, item 20 (the entry of 6 December above called it item 12, which is the
   number of the paragraph of the abstract). Before (last sentence): "The constant 0.551 of the Ericson case is
   that of Brink and Stephen (1963); 0.712 was not found in the literature after a limited search." After: the
   item is rewritten in three parts (comb; class constants and their literature status; zeros); its part (ii)
   says "The constant sqrt(5)/pi = 0.712 is not new: ... 0.712 for the time delay is an immediate corollary.
   Versions 1 to 3 listed it among what is new in Section 14; that is corrected."
7. `main.tex`, abstract, paragraph (12): rewritten (below); it now says that the constant "is an immediate
   corollary of published results ... and is not new theory, contrary to the wording of the earlier versions".
8. `sec_c.tex`: row P56, second column, "its limit sqrt(5)/pi is a corollary of published results and not new
   (Section 19.8)" added; row P97, second column, the same statement. `sec_d.tex`: rows 18 and 80 of the
   dictionary say the same; row 81 now reads "reported as Brink and Stephen 1963" and names Schroeder and
   Kuttruff for the single-channel value.
9. `sec_p_real_data.tex`, Section 19.8 (was 19.7), "The maxima constants in the literature": rewritten. Before:
   "The constant sqrt(5)/pi = 0.712 for the equal-weight time delay and the constant 0.872 for the determinant
   delay of a lossy device were not found in the literature after a limited search ... Both follow from Rice's
   formula in two lines, so no priority is claimed". After: the three attributions above with the level of each
   check, the sentence "It is an immediate corollary of published results and not new theory", the earlier
   wording quoted, and what the paper adds (the identification of tau_a with the equal-weight observable; the
   corrections; the counts on zeros and L-functions; the prime-specific excess of c(a)).

Not claimed as known: the group-delay constant 0.869 for one transfer function and the port-number formula were
not found in the same search; they are stated as "not found in the literature searched", which is not a proof of
absence.

### Section 19 revised from the two later studies

10. Section 19.3 (test 1, the comb): the account of the first look (thin-shell projection factor, diagonal
    errors, 2000 white-noise simulations; TE with EE 3.96 standard errors, global p = 0.48; largest fluctuation
    p = 0.024, 0.07 after trials; limits 0.003 to 0.04) is replaced by the sharpened test: CAMB transfer with
    lensing, the Planck plik_lite covariance, LCDM and nuisance directions projected out, ACT DR6 and SPT-3G D1
    added, 5000 simulations per scan, a comb-specificity statistic, and a replication registered in advance.
    Numbers: Planck 4.05 standard errors, global p = 0.43; joint 3.93, p = 0.52; comb against single tone
    p = 0.38; Planck TE+EE fluctuation of 5.35 standard errors (p = 0.0056; 0.017 over three scans) not
    replicated in Planck TT (expected 5.3; found 0.3 of the opposite sign) or in ACT with SPT (expected 7.3;
    found 0.25); 95 % limits 0.0012 to 0.020. One sentence keeps the verdict of the first look. New Table 35
    (the five scans) and Figures 17 and 18.
11. Section 19.4 (test 2): the paragraph on the three constants is replaced by Table 36 (five observables:
    0.7118, 0.5513, 0.5613 +- 0.0005, 0.8717 / 1.0314, 0.869 +- 0.001) and a paragraph of corrections (finite
    overlap in both classes; the port-number formula, new equation (85); width scatter; grid and noise; width;
    zeros as a third check), with Figure 19. The first look at the three two-port files is kept unchanged as the
    last paragraph.
12. New Section 19.5, "Pre-registered counts on public room and reverberation-chamber data (kind A)": the five
    data sets, the registration, the results (cross-section count within -6.7 to +4.0 % in twelve bands;
    group-delay count within -1.5 to +2.5 % in ten bands and +6.9 % in one; chamber ratio 1.432 +- 0.013 and
    1.435 against 1.434; 9 of 15 usable bands consistent; two classroom bands 10 % high against the single-width
    value; one-port reflection delay not discriminating; summed energy 25 to 35 % below all registered
    alternatives, unexplained), Figure 20, and the statement that this is a test of a universality class and not
    of the zeta model.
13. Section head, Answer, Table 34 (rows 1 to 3), Sections 19.9 (bottom line), 19.10 (the proposed experiment:
    at least 15 kappa ports, kappa >= 3.5, 2000 maxima for 1 %, deviation threshold 5 % after corrections; the
    constant not new; a written proposal exists as a working note), 19.11 (two items changed, one added) and
    19.12 (limits) brought into line. The former Sections 19.5 to 19.10 are now 19.6 to 19.12.
14. `sec_c.tex`: rows P96 and P97 rewritten; rows P98 (single transfer functions on public data) and P99 (summed
    energy, unexplained) added (97 -> 99 rows); "Rows P13 to P97" -> "P13 to P99"; the paragraphs after the table
    and under "What was not done" extended. `main.tex`: "97 tests and comparisons (12 ... and 85 ...)" ->
    "99 ... (12 ... and 87 ...)".
15. `sec_d.tex`: dictionary rows 80 to 82 revised, row 84 added (83 -> 84 rows), row 18 extended; the
    introduction of the appendix says so; new paragraph "Data of the two later studies of Section 19" in the
    data appendix (Planck plik_lite copy, ACT DR6, SPT-3G D1, the half-mission maps; the DTU, Maryland and NIST
    data sets with their DOIs; Odlyzko's blocks). None of these data is stored.
16. `main.tex`: abstract paragraph (12) rewritten (the comb result; the constant as a corollary of published
    results; the counts on public data as a test of a class; the variance formula unchanged); "used for spacing
    statistics" -> "used for spacing statistics and for counts of maxima" (the blocks near the 10^21-st and
    10^22-nd zero); date line and PDF title "Draft of 7 December 2026 after version 2", naming the withdrawn
    novelty statement. Author line, footnote, "not released" and the last sentence of the abstract unchanged.
17. `sec_a.tex`, "Standard of evidence": "on 6 December 2026" -> "on 6 and 7 December 2026" for the entries of
    Section 19.
18. `refs.tex`: 15 entries added at the end (`ShushinWardlaw92`, `Eckhardt93`, `LehmannEtAl95`, `VallejosEtAl98`,
    `BarbosaHusseinRamos13`, `SchroederKuttruff62`, `DallimoreHall65`, `RamosEtAl11`, `CAMB`, `PrinceDunkley19`,
    `ACTDR6`, `SPT3GD1`, `DTUrooms`, `UMDcavities`, `NISTchamber`), none a duplicate of an existing key; the flags
    of `BrinkStephen63` and `DietzRichterSamajdar15` updated after the check of 7 December; the note at the head
    of the list extended.
19. `figs/`: four figures added, copies of figures of the two studies (`realdata_fig1_comb_scans.png`,
    `realdata_fig2_comb_replication.png`, `realdata_fig3_maxima_overlap.png`, `realdata_fig4_public_data.png`;
    0.6 MB together).
20. `scripts/sec_p_real_data/comb_sharpened/` (15 scripts) and `scripts/sec_p_real_data/maxima_constants/`
    (13 scripts): copies of the scripts of the two studies as written (no absolute path, machine name or address
    in any of them). Not copied: 14 helper scripts that inspect or fetch remote files, the vendored HDF5 reader,
    the outputs, and all third-party data. `scripts/README.md`: the numbering note, a section "Added on
    7 December 2026" with both tables and the list of third-party data with their sources, the size line.
21. `From_Nucleus_To_Horizon.tex`: date line and PDF title "Draft of 7 December 2026 after version 2" with the
    list of changes of 2, 6 and 7 December; preface "Sections 1 to 13 and 15 to 22". The standalone PDF was
    rebuilt (its source `sec_k_path.tex` changed).

### Section, table, figure and equation numbers

Section 19 has twelve subsections (ten before). New tables 35 and 36 (the variance table is 37; later tables moved
by two; the two tables whose columns were recomputed on 6 December are Tables 12 and 39). New figures 17 to 20
(later figures moved by four). New equation (85), the port-number formula; the corrected variance formula is (87).
All cross-references are symbolic and follow.

### Build

`latexmk -pdf -outdir=<temporary directory> main.tex`; PDF copied in place.
`nucleus-horizon-twin-ladder.pdf`: 163 pages (155 in the draft of 6 December 2026). No undefined reference or
citation, no multiply defined label; widest overfull box 8.8 pt (the earlier one).
`From_Nucleus_To_Horizon.pdf`: rebuilt with the labels of the full paper, 28 pages (26 in version 3; the
bibliography is longer), no undefined reference or citation. No build by-products are left in the directory.

### Could not be confirmed, or not done

- The numbers of the two later studies were not recomputed, their scripts were not rerun, and no referee pass is
  recorded for either study. Their registrations were written by the same pipeline on the same day as the runs.
- Not read: Brink and Stephen (1963); Shushin and Wardlaw (1992; abstract only); Schroeder and Kuttruff (1962;
  abstract only); Dallimore and Hall (1965). Lehmann et al. (1995), Vallejos et al. (1998) and Ramos et al. (2011)
  were read in the study of 6 December and not again; their records were checked on 7 December, the last one not.
- The entries `CAMB` and the three data-set entries (`DTUrooms`, `UMDcavities`, `NISTchamber`) are from the notes
  of the studies; the names of the depositors of the data sets were not recorded.
- "Not found in the literature" for the group-delay constant 0.869, for a maxima count of a time delay, and for
  the port-number formula rests on the search of 6 December (25 queries, listed in the notes of the study); a
  keyword search for the number sqrt(5)/pi did not find the 2013 article, which was reached through citing
  papers, so the negative results are weak.
- The earlier scripts of the first look at test 1 (`study/test1/`, `study/prereg/pB_comb.py`,
  `study/referee/ref_t1*.py`) are kept as the record of that look; the paper now quotes the later study.
- The files of the two studies were not edited.

---

## Release as version 4 (7 December 2026)

Made by an AI system (Claude) at the author's request. No person has checked it. Version 4 corrects version 3
in two places and adds Section 19.

- The text of the draft of 7 December 2026 (the two entries above) is released as version 4. The two
  corrections, with every changed passage before and after, are in the entries of 6 December (the finite-height
  variance formula) and of 7 December (the novelty wording on the maxima constant); a summary is in `README.md`
  under "CORRECTIONS to version 3".
- Changed for the release: the date line and the PDF title field of `main.tex` ("Version 4, 7 December 2026. It
  corrects version 3 in two places ..." in place of "Draft of 7 December 2026 after version 2 ... not
  released"); a paragraph "Changes since version 3" at the head of Section 1.6 (`v2_record.tex`, whose title is
  now "Versions 2, 3 and 4: ..."), which states both corrections; in `sec_p_real_data.tex` the source comment at
  the head, "a draft of 6 December 2026, not released, said ..." in Section 19.8, and one clause of the first
  paragraph of Section 19.3; in `sec_j_limiting.tex` "Earlier versions of this paper (versions 1 to 3; up to the
  text of 2 December 2026)". No other sentence, formula, number, table or figure of the draft was changed.
- The public sources were not overwritten with the working files: the changes of the two entries above were
  merged into the released sources file by file (three-way merge against the text from which version 3 was
  made), so that the release edits of versions 1 to 3 stand. Conflicts, resolved by hand: the date lines of
  `main.tex` and `From_Nucleus_To_Horizon.tex`, the preface of the latter, the end of this file, and two
  paragraphs of `scripts/README.md` (head and "Size"). `v2_related.tex` and `v2_verification.tex` are unchanged.
- `nucleus-horizon-twin-ladder.pdf` rebuilt: 164 pages (145 in version 3; 163 in the draft, one more with the
  paragraph of Section 1.6), no undefined reference or citation, no multiply defined label, widest overfull box
  8.8 pt.
- `From_Nucleus_To_Horizon.pdf` (Section 14 alone) rebuilt, because its source `sec_k_path.tex` changed with
  both corrections: 28 pages (26 in version 3; the two pages are the longer list of references). Version line
  and preface updated; section, equation, table and figure numbers equal those of the paper.
- References to the working notes of the three studies of Section 19 were reworded in this file (5 places) and
  in `scripts/README.md` (1 place): the notes are not released, and only what was taken into Section 19 is.
- Scripts and data of Section 19: 51 scripts and 2 result files, as described in `scripts/README.md`. Not
  stored: every third-party data set (listed there with its source or DOI), the outputs of the scripts of the
  three studies, 14 helper scripts of the third study and its copy of an HDF5 reader.
- Not done: no script was rerun for the release; the verification record of Section 1.6 was not taken again;
  no person has read Section 19 or checked the two corrections.

---

## Revision of 11 December 2026 (2026-12-11): Sections 20 and 21 added (the horizon as an absorber; motion); the verdict "lossless where a horizon absorbs" corrected; one stored number checked

This entry was written for the working draft of that date; the draft was released, with the addendum below, as
version 5 (last entry of this file). Made by an AI system (Claude) from two studies of 8 December 2026 (working
notes of the author, not published: a note, answers to the author's questions, section drafts, scripts, figures).
No person has checked the studies, the new sections or this revision. Nothing added is evidence for or against the
Riemann Hypothesis, and nothing is a statement about real black holes beyond the established physics quoted.
Author line, footnote, "not released" and the last sentence of the abstract (status of the proof announced on
20 November 2026) are unchanged. The public copy (version 4) was not touched by this revision.

### New files

- `sec_q_absorber.tex`: Section 20, "The horizon as an absorber: Kirchhoff's law, greybody factors, and echoes
  within the model" (eight subsections; the Klein surface, its puncture and Hawking points are Section 20.7), from
  the section draft of the study. Harmonised: the diagonal absorption is written `A_{a,a}` (in the
  paper `A_a` is the even rail); three figures and the citations added; statements taken over from the note of the study where
  the draft was shorter (the Beer-Lambert reading, the status of (S) below 1/2, the echo literature with its
  limits, what is from memory in the Klein part, the stable-observable remark on greybody factors).
- `sec_r_motion.tex`: Section 21, "Motion: the heat flow of the zeros, thickness as heat time, and what does not
  resemble infall or spin" (ten subsections), from the section draft of the study. Harmonised: zero
  ordinates `g_n` (the draft had `gamma_n`; `gamma_a` is the Hamiltonian profile in the paper); the sum of
  Csordas, Smith and Varga is `Sigma_K` (the draft had `g_K`); the logarithmic derivative of the fluid paragraph
  is `w` as in (fs:eq:burgers) (the draft had `G`, which is the gamma part of xi in Section 20); a sentence on
  which `t` is the heat time; three more figures; new Section 21.3 (below).
- `figs/`: `abs_fig1_absorption.png`, `abs_fig3_greybody.png`, `abs_fig5_echo.png`, `mot_fig1_tracks.png`,
  `mot_fig5_thickness.png`, `mot_fig6_rindler.png`, `mot_fig7_chirality.png` (copies; the other six figures of the
  studies are not released).
- `scripts/sec_q_absorber/` (9 scripts), `scripts/sec_r_motion/` (19 scripts: 16 of the study and 3 written on
  11 December for Section 21.3). Copies with two changes: output directory `data/<section>/`, and the first 10^6
  zeros from the environment variable `ZEROS_1E6_NPY` (three scripts loaded them from a local path). No absolute path, machine name or address. `scripts/README.md`: new section with both tables, numbering
  note, size line.
- For the check of the stored number: a record of the check (a working note of the author, not published), the
  three scripts `t15_check_zeros_9_10.py`, `t15b_local_approximations.py`, `t15c_csv_criterion.py` (released in
  `scripts/sec_r_motion/`) and their two output files (not released).

### 1. The corrected verdict, every passage (before -> after)

Corrected statement, as written in Section 17.2 and repeated in Section 20.6: |S_a| = 1 on the real axis is the
unitarity of a determinant over all channels; every one-channel reading with coupling b and absorption c absorbs,
A_{b,c}(t) = 1 - |xi(1/2+c-b+it)|^2 / |xi(1/2+c+b+it)|^2 = 1 - exp(-int_{c-b}^{c+b} tau_u(t) du) (IDENTITY); the
differences from a horizon are the law of the mean, the lines at the zeros, the fate of the absorbed flux, and
A(0) > 0; "a black hole is the strong-overlap limit of the model" is an analogy that holds only for the absence
of resolved lines.

1. `main.tex`, abstract, item (10).
   Before: "The exterior of a horizon absorbs (greybody factors computed) and the model does not."
   After: "The exterior of a horizon absorbs (greybody factors computed), and so does the model in every
   one-channel reading, by a different law (item 13; the earlier drafts said here that the model does not absorb)."
2. `sec_a.tex`, summary of findings, item 18.
   Before: "The horizon exterior absorbs and the model does not."
   After: "The horizon exterior absorbs, and so does the model in every one-channel reading: |S_a| = 1 on the real
   axis is the unitarity of a determinant, not the losslessness of a one-channel scatterer (corrected 11 December
   2026, item 21; the earlier text said 'the horizon exterior absorbs and the model does not')."
3. `sec_n_hawking.tex`, Section 17.2, answer to "Is the fluid at the horizon lossless, like the idealised nucleus?".
   Before: "[NO COUNTERPART]/[ANALOGY] No for the horizon seen from outside: it absorbs. The model on the real axis
   returns all flux (|S_a| = 1), which matches the idealised nucleus and, as a formal analogy only, the assumption
   that the complete process of formation and evaporation is unitary. It does not match the absorbing exterior,
   and no information passes in either direction."
   After: "[IDENTITY]/[ANALOGY] (corrected 11 December 2026; Section 20.) Neither is lossless in the sense of the
   question: the horizon seen from outside absorbs, and so does the model in every one-channel reading. |S_a| = 1
   on the real axis is the unitarity of a determinant over all channels; it matches the idealised nucleus and, as
   a formal analogy only, the assumption that the complete process of formation and evaporation is unitary. Every
   one-channel reading with coupling b and absorption c absorbs, [displayed formula A_{b,c}] [IDENTITY] (86). The
   differences from a horizon are the law of the mean, the lines at the zeros, the fate of the absorbed flux, and
   A(0) > 0. 'A black hole is the strong-overlap limit of the model' is an analogy that holds only for the absence
   of resolved lines. No information on the zeros passes in either direction. (The drafts up to 7 December 2026
   said here that the model returns all flux and does not match the absorbing exterior; that compared the
   determinant S_a with a one-mode transmission.)"
4. `sec_n_hawking.tex`, Section 17.2, "Which side the model matches", item (i).
   Before: "[NO COUNTERPART] A classical horizon has transmission tending to 1 above the barrier; the model has
   none at any real energy. The fluid of the membrane paradigm is dissipative (Section 6.6)."
   After: "[IDENTITY]/[ANALOGY] A classical horizon has transmission tending to 1 above the barrier. The
   determinant S_a has modulus 1 at every real energy; that is a statement about the determinant only. In a
   one-channel reading with coupling b and absorption c the system absorbs, with A_{b,c} of (86), complete at
   every zero when c = b (87). The fluid of the membrane paradigm is dissipative (Section 6.6); the model in that
   reading is dissipative as well, without a universal resistivity (Section 20.5)."
5. Same place, item (ii).
   Before: "The absorbing exterior corresponds to S_a read on a line Im z = h > 0, as for the Reich-Moore nucleus:
   |S_a| = 0.9505, 0.5681 at h = 0.1 and 0.8057, 0.2594 at h = 0.5 (a = 1/4; t = 20, 1000). It breaks at the
   functional form: ..."
   After: "The absorbing exterior corresponds to the two-parameter family S_b(t+ic), the function S_b read on the
   line Im z = c > 0, as for the Reich-Moore nucleus: [same numbers, h renamed c]. The absorption is exact,
   A_{b,c} = 1 - |xi(s_1)|^2/|xi(s_2)|^2 with s_{1,2} = 1/2 + c -+ b + it, symmetric in b and c (86); its mean is
   1 - M(b,c)(t/2pi)^(-2b) with the constant M(b,c) of (88), and its ripple falls as exp(-2 pi kappa)
   (Section 20.1). It breaks at the functional form: ... [unchanged numbers]; the other breaks are listed in
   Section 20.6." Item (iii) is unchanged.
6. `sec_n_hawking.tex`, Section 17.8, summary item 3.
   Before: "the model matches a unitary description and not the absorbing exterior"
   After: "the determinant S_a is unitary on the real axis, and each one-channel reading of the model absorbs, by a
   different law from a horizon (corrected 11 December 2026, Section 20.6)"
7. `sec_c.tex`, table of tests, row P77.
   Before: "The model is lossless on the real axis; a horizon exterior absorbs | ... | ...; model transmission 0 at
   real energy; power-law against exponential approach to 1 on a line Im z = h"
   After: "A horizon exterior absorbs. The determinant S_a has modulus 1 on the real axis (unitarity over all
   channels); every one-channel reading of the model absorbs, A_{b,c} of (86) (corrected 11 December 2026: [the
   old wording is quoted]) | ... | ...; one-channel absorption of the model in rows P100 to P102; power-law against
   exponential approach to 1"
8. `sec_d.tex`, dictionary row 68.
   Before: model column "|S_a| = 1 on the real axis; |S_a| < 1 on Im z = h > 0; the thickness a is itself a shift
   of this kind, applied to R_zeta (row 75)"; T-H label "NO COUNTERPART for the exterior; ANALOGY for an assumed
   unitary S-matrix"; breaks "Power-law against exponential approach of the transmission to 1; a scalar function
   and no entropy against e^S states".
   After: model column "|S_a| = 1 on the real axis: unitarity of a determinant over all channels. Every one-channel
   reading with coupling b and absorption c absorbs, A_{b,c} = 1 - |S_b(t+ic)|^2 (86); the thickness a is itself a
   shift of this kind, applied to R_zeta (rows 75, 85)"; T-H label "ANALOGY for the absorbing exterior (both
   absorb; corrected 11 December 2026, the entry was 'NO COUNTERPART for the exterior'); ANALOGY for an assumed
   unitary S-matrix"; breaks "Law of the mean (power law against exponential step); lines at the zeros; fate of
   the absorbed flux (other channels of a determinant, no interior); A(0) > 0; a scalar function and no entropy
   against e^S states".
9. `sec_b.tex`, Section 6.7 ("What breaks, in one list"). The list did not carry the verdict; item 6 was added:
   absorption does not separate the two systems as kinds; what breaks is the law (four differences), and the
   strong-overlap sentence holds only for the absence of resolved lines.

Passages brought into line with it without a change of verdict (list of the note of the absorber study):

10. `sec_n_hawking.tex`, contact (c): sentence added (with the model's absorption the transform is elementary: the
    optical part subtracts a copy of Gamma zeta shifted by 2b; the arithmetic factor gives a double Hurwitz series).
11. `sec_n_hawking.tex`, "Greybody factors". Before: "This fills the entry 'greybody factors (not computed)' of
    dictionary row 9." After: "Dictionary row 9 quotes these values. They were recomputed with the far-field tail
    corrected and for l <= 8 in Section 20.3; the entries of the table are unchanged to the digits shown, and the
    Hawking powers that follow from them agree with the published ones to 0.2 %." Caption of Table 25: "far-field
    tail not corrected" -> "the recomputation with the far-field tail corrected, Section 20.3, leaves these digits
    unchanged".
12. `sec_n_hawking.tex`, limits. Before: "The greybody factors were not compared with a published table." After:
    "... in this section; the Hawking powers computed from them in Section 20.3 agree with the published values to
    0.2 %."
13. `sec_n_hawking.tex`, "Quasi-normal modes": sentence added (the stable quantity of the black-hole side is the
    greybody factor; its counterpart is A_{b,c}).
14. `sec_d.tex` row 9. Before: horizon column "Absorption cross-section / greybody factors (not computed)". After:
    "(computed: Table 25, Section 20.3; one smooth step per mode; Hawking powers within 0.2 % of the published
    values)"; the model column gains the exact absorption and the mean with M(b,c); the last column gains "Against
    a horizon: power law against one exponential step per mode (row 85)".
15. `sec_d.tex` rows 25 and 45 ("black absorber not adopted" stands): added "ripple of the absorption
    exp(-2 pi kappa); the reflected part stays fully modulated", and in row 45 "'a black hole is the strong-overlap
    limit' holds only for the absence of resolved lines (row 85)".
16. `sec_d.tex` row 67 (Planck transform): the two elementary identities with absorption added.
17. `sec_p_real_data.tex`, Table 34 row 7 and the list of Section 19.11. Before: "no prediction; not run" and "no
    prediction exists." After: the same, followed by "Within the model the reflection has echoes at the delays
    log n (90), an identity; as a statement about gravitational waves it is SPECULATION (Section 20.4)" and "...
    no search was run."
18. `sec_c.tex`, Section 10. Before: "Greybody factors for Hawking emission were not computed." After: "... were
    not computed for the first ten sections (computed since: Table 25 and Section 20.3)."

Not done from that list: the scalar l = 1 column of Table 25 (the output files of the study are not stored).

### 2. Other corrections

(a) Thickness is not a distance to a horizon (failed Rindler test, Section 21.7: the delay fluctuation demands
d = a/(pi sqrt2), the primon temperature d = (1/2 + a)/2pi, the boost temperature d = 1). Seven passages changed
and one added. Searched: `sec_c`, `sec_h_fluid`, `sec_j_limiting`, `sec_k_path` as instructed, and also `sec_a`,
`sec_b`, `sec_d`, `sec_g_heavy`, `sec_i_strings`, `sec_n_hawking`, `main.tex`. No sentence read the thickness as a
proper distance without a label. What was found and done:

1. `sec_n_hawking.tex`, Section 17.6, answer. Before: "Its only inward parameter is the thickness a." After: "The
   only parameter that could be read as inward is the thickness a, and that reading fails: a is not a distance to
   a horizon (the Rindler consistency test of Section 21.7 fails; three quantities demand three different
   distances)."
2. Table 28 (interior), first row (label ANALOGY, kept). Before: "...; a is not a distance". After: "...; a is not
   a distance: the Rindler consistency test fails, three temperature-like quantities demanding three different
   distances (Section 21.7)".
3. Table 28, singularity row. Before: "the double pole of V is at a = 0, the 'horizon', not deeper". After: "the
   double pole of V is at a = 0, which is not a horizon (Section 21.7) and not a deeper point".
4. Table 28, row of the two exteriors ("a = 0 as the bifurcation surface", label ANALOGY): breaks extended by "a is
   not a distance from that surface (Section 21.7); the quotient of the two exteriors by the antipodal map (the
   RP^3 geon, which is orientable) is compared with the Klein involution in Section 20.7".
5. `sec_d.tex` row 72. Before: "a is not a distance or a time; ...". After: "a is not a distance or a time: the
   Rindler consistency test fails (row 90); ...".
6. `sec_h_fluid.tex`, Section 23.5 (class B, every statement labelled SPECULATION), after "sigma = l/l_H and l_H
   the proper distance at which T_loc = T_H. No adopted row reaches r < r_s.": added that this reading of
   sigma = 1/2 + a as a proper distance, and of the primon temperature as a local temperature, is the hypothesis
   of the subsection and not a property of the model; the Rindler test fails; the two temperatures weight
   different variables.
7. `sec_i_strings.tex`, B10 (radial map sigma = l/l_H, SPECULATION, already "refuted as a map"): added
   "Independently, the Rindler consistency test of Section 21.7 fails: the thickness is not a proper distance to a
   horizon." And the sentence on the composite "sigma = 1 <-> Hagedorn point <-> stretched horizon" (SPECULATION):
   added that it does not make sigma a distance from the horizon and that beta = 1 is not the dilation temperature.
8. `sec_b.tex`, Section 6.7: item 7 added (the thickness is not a distance to the horizon; no infall, rotation or
   superradiance).

The instruction was to relabel such sentences ANALOGY with the failed test cited, or to remove them. Passages 2 and
4 already carried ANALOGY and now cite the test; 6 and 7 are conditional statements labelled SPECULATION and
already refuted, and were left with that label (ANALOGY would be a stronger label than they have) with the test
cited; `sec_c` rows P40 and P52 summarise them and are unchanged, and the new row P109 records the test.
`sec_j_limiting.tex` and `sec_k_path.tex`: nothing found ("Stages 6 and 7: the approach to the horizon" in Section
14 is about a star, not about the thickness).

(b) No natural temperature (beta = 1 of the prime gas weights log n; the dilation temperature 1/(2 pi) weights
the frequency t). No sentence identified the two outright. Three passages extended, and the two of (a) 6 and 7:

1. `sec_n_hawking.tex`, contact (b), after "with inverse temperature 2 pi in boost units, are moduli of the same
   gamma function.": added "This temperature weights the frequency E; the limiting value beta = 1 of the prime gas
   weights log n, a delay in the scattering picture. The two are not the same temperature and the model has no
   natural one (Section 20.2)."
2. `sec_d.tex` row 15 ("No temperature"): the conjugate-variable statement added.
3. `sec_b.tex`, Section 6.7, item 5: sentence added (the dilation temperature is not the temperature of the prime
   gas).

(c) The glued two-exterior hole of the literature (RP^3 geon) is orientable. Nothing in the paper called it
non-orientable; it was not mentioned before this revision (0 passages changed). It is now stated as orientable in
Section 20.7 (b), in Table 28 (item (a) 4 above), in the abstract, in summary item 21 and in dictionary row 88,
each time against the Klein bottle, which is not. The statements about the geon are flagged "from memory".

### 3. One stored number checked (Section 21.3)

The heat-flow collision time of the zeros 9 and 10: the study had -1.87791, the author's site -1.8837. Both are for
the same definition (the exact collision time of H_t for this pair). Recomputed with mpmath at 50 digits:
-1.877909072972535 (double zero by Newton iteration, two quadrature rules; bisection on the sign of the extremum
agrees to 1e-17; two extrapolations agree to 1e-7). Two-body value -1.564117; three bodies -1.608 or -1.656; other
truncations -1.71 to -1.88; the bound lambda_K is not defined for this pair (criterion value 1.31 against the
required 4/5). The site value is not reproduced
(difference 0.0058); probable cause, not verified by running the site's program: double-precision rounding near
the double zero. The files of the site that carry -1.8837 are listed in the record of the check (a working note of
the author, not published); they were not edited in this revision.

### 4. Abstract, summary, tables

- `main.tex`: abstract paragraph for 11 December with items (13) and (14); "99 tests and comparisons (12 ... and
  87 ...)" -> "113 ... (12 ... and 101 ...)"; date line and PDF title "Draft of 11 December 2026 after version 2",
  naming the two sections and the corrected verdict; `\input{sec_q_absorber}`, `\input{sec_r_motion}` after
  `sec_p_real_data`.
- `sec_a.tex`: summary items 21 (absorber) and 22 (motion) added; item 18 corrected (above) and extended by "the
  thickness is not a distance to a horizon (item 22)"; "Standard of evidence": the flags of the new entries refer
  to 8 December 2026.
- `sec_c.tex`: table of tests, rows P100 to P113 added (99 -> 113): absorption identity; mean and ripple; the
  strong-overlap analogy with the recomputed greybody factors; echoes at log n; Klein verdicts; heat-flow law and
  the next pairs to collide; the collision time of zeros 9 and 10; forward flow; thickness as heat time with the
  exact integral formula; the failed Rindler test; the dwell-time reading; the chirality formula; no
  superradiance; tracers. Paragraph after the table, the header sentence ("P13 to P113") and Section 10 (a
  paragraph for the two sections) updated.
- `sec_d.tex`: dictionary rows 85 to 94 added (84 -> 94): absorption; Kirchhoff emission and no natural
  temperature; echoes; Klein verdicts; heat flow against collapse with the next pairs; thickness as heat time and
  the Rindler test; dwell time; chirality; superradiance and the other signatures of rotation; tracers. Row 44
  extended (the exponent 1/2 is that of overdamped motion). Introduction of the appendix and a paragraph of the
  data appendix added.
- `refs.tex`: 21 entries added at the end (13 for Section 20, 8 for Section 21), none a duplicate of an existing
  key (`Hawking75`, `Page76`, `Damour78`, `ThornePriceMacdonald`, `tHooft16`, `FSdeBruijn`, `FSNewman`,
  `FSRodgersTao`, `Whiting`, `Hinkkanen`, `Lagarias99`, `SondowDumitrescu` were reused). Flags are those of the
  studies; "from memory" is kept ([U]), in particular for the RP^3 geon, the Euclidean period, the Kerr
  statements, Csordas-Smith-Varga 1994 and Ki-Kim-Lee 2009. Titles that the notes of the studies do not record
  were written from memory and say so. No web search was made on 11 December (no reference was changed).

### Section, table, figure and equation numbers

Sections 20 and 21 are new; the limiting temperature, the fluid and the strings are now Sections 22, 23, 24. New
figures 21 to 27, new tables 38 (next pairs to leave the line) and 39 (summary of Section 21), new equations (86)
to (95); later numbers moved accordingly. All cross-references are symbolic and follow.

### Build

`latexmk -pdf -outdir=<temporary directory> main.tex`; PDF copied in place. `nucleus-horizon-twin-ladder.pdf`:
184 pages (163 in the draft of 7 December 2026). No undefined reference or citation, no multiply defined label;
widest overfull box 8.8 pt (the earlier one). No build by-products are left in the directory.
`From_Nucleus_To_Horizon.pdf` was not rebuilt: its source section `sec_k_path.tex` did not change.

### Could not be confirmed, not done, or left inconsistent

- The numbers of the two studies were not recomputed and their scripts were not rerun (their output files are not
  stored), except the collision time of Section 21.3. No referee pass by a second system is recorded for the new
  sections beyond the referee parts of the two notes.
- `From_Nucleus_To_Horizon.pdf` (standalone Section 14) reads its cross-references from the label file of the full
  paper as built on 7 December: where it cites the limiting temperature, the fluid or the strings it prints
  Sections 20, 21, 22, which are 22, 23, 24 in the full paper from this draft on; its preface says "Sections 1 to
  13 and 15 to 22". Its text is otherwise unaffected. It should be rebuilt when Section 14 next changes.
- Table 25 has no scalar l = 1 column (see above).
- `scripts/README.md`: the output-file names of the copied scripts were read from the scripts and the run times are
  not recorded. (The copies were syntax-checked only when this entry was written; see the addendum below.)
- Literature marked "from memory" was not looked up. The titles of eight entries are from memory.
- The site records -1.8837 in several files (listed in the record of the check); they were not edited, as
  instructed.
- The files of the two studies were not edited; the record of the check, three scripts and two small output
  files were added to them.

### Addendum of 11 December 2026: two loose ends closed

Made by an AI system (Claude); not checked by a person.

1. `From_Nucleus_To_Horizon.pdf` (standalone Section 14) was rebuilt with the label file of the full paper of
   11 December 2026 (184 pages). Its references into the paper now print the section numbers of that paper: the
   limiting temperature, the fluid and the strings are Sections 22, 23 and 24 (the copy of 7 December printed 20,
   21, 22). `From_Nucleus_To_Horizon.tex`: preface "Sections 1 to 13 and 15 to 24", date line and PDF title
   field; the counters are unchanged (Section 14 lies before the inserted sections). 30 pages (28 before: the
   bibliography, which is that of the paper, has 21 more entries); no undefined reference. The text of Section 14
   did not change. This replaces the item "was not rebuilt" above.
2. Scripts of Sections 20 and 21 run from the copies in `scripts/sec_q_absorber` and `scripts/sec_r_motion`
   (in a scratch copy of the directory tree, so that no output file was written into this folder; 8 GB cap,
   at most four processes; python 3.14, python-flint 0.9.0). Every number compared reproduces to the digits
   printed in the paper; no number of the paper was changed.

   | script | quantity | paper | run of 11 December |
   |---|---|---|---|
   | `abs_identities.py` | absorption identity (86): modulus form at four points; exponential form | 1e-40; 5e-41 | at most 3.4e-41; 4.9e-41 |
   | | A_{a,a}(0) at a = 1/4, 1/2, 1 | 0.0115, 0.0451, 0.168 | 0.011484, 0.045123, 0.168273 |
   | | M(1/4, 1); rms of X; G_0(1/4), g_1(1/4) | 1.04393; 0.31954; 0.23125, 3.2477 | 1.04393104; 0.319537; 0.23125221, 3.24768722 |
   | `mellin_check.py` | Mellin identity, optical and with the arithmetic factor | 30 digits | residuals 4.6e-41 and 1.1e-39 |
   | `echo_fft.py 10000 3000` | echo amplitudes n = 2..6, (b,c) = (1/4, 1), measured | 0.1228, 0.1069, 0.0515, 0.0739, 0.0131 | 0.12275, 0.10685, 0.05146, 0.07389, 0.01307 |
   | | the same, predicted | 0.1232, 0.1071, 0.0518, 0.0739, 0.0132 | 0.12315, 0.10705, 0.05178, 0.07393, 0.01318 |
   | `klein_puncture.py` | seam identity S_even = G/conj(G) | 6e-42 | 5.7e-42 |
   | `t01_validate.py` | 649 zeros of H_0 against 2 g_n | 4e-11 | 3.7e-11 |
   | `t02_flow.py fwd` | mean displacement of zeros 101 to 640 at t = 0.5, 1, 2, 5 (against -pi t/4) | -0.3905, -0.7809, -1.5611, -3.8964 | -0.39052, -0.78090, -1.56111, -3.89637 |
   | | variance of the normalised gaps at t = 0, 0.5, 1, 2, 5 | 0.1415, 0.0506, 0.0213, 0.0047, 0.00013 | 0.14153, 0.05058, 0.02129, 0.00466, 0.000127 |
   | `t03_collisions.py` | Table 38, first eight rows (g_K, gap, two-body time, t_c, lambda_K) | as printed | all 40 entries agree to the digits printed |
   | | pairs with lambda_K defined, each with lambda_K < t_c < -dx^2/8 | 29 | 29 |
   | `t09_spin.py` | character mod 5, chi(2) = i: first zeros, t > 0 | 6.18358, 8.45723, 12.67495 | 6.183578, 8.457229, 12.674946 |
   | | the same, t < 0 | -4.13290, -9.44293, -11.28290 | -4.132904, -9.442931, -11.282896 |
   | | zeros with abs(t) < 100; rms of the odd and of the even fluctuating part of the delay at a = 1/4 | 54 and 53; 3.59, 1.70 | 54 and 53; 3.586, 1.699 |
   | `t15_check_zeros_9_10.py` | collision time of zeros 9 and 10 (Newton, 1200 and 1900 nodes); x_c; H_0 at x = 97 | -1.877909072972535; 99.328469305576; 8e-39 | -1.87790907297253526; 99.32846930557575; 7.6e-39 |
   | `t15b_local_approximations.py` | the nine local approximations of Section 21.3 | as printed | all agree to the six decimals printed |
   | `t15c_csv_criterion.py` | criterion value with 400 zeros | 1.31 | 1.3059 |

   The mean displacement is not an output of `t02_flow.py`; it was computed from its file `flow_fwd.npz` as the
   mean of z_k(t) - z_k(0) over the zeros 101 to 640 (the definition in `t10_analysis.py`). The first 10^6 zeros
   for `t03_collisions.py` were a float64 file made earlier from Odlyzko's table. Not rerun: `abs_stats.py`,
   `abs_emission.py`, `greybody.py`, both `make_figs.py`, `t01b_velocity.py`, `t02_flow.py bwd`,
   `t04_tracks.py`, `t06_lehmer.py` (the lower block of Table 38), `t07_delay.py`, `t08_thickness.py`,
   `t10_analysis.py` to `t14_tracers.py`. Sections 20.8 and 21 (first paragraph), the paragraph on the two sections in
   Section 10, the paragraph of the data appendix and `scripts/README.md` now say which numbers were recomputed.
3. The paper was rebuilt after these four sentences changed: 184 pages, no undefined reference or citation.

---

## Release as version 5 (11 December 2026)

Made by an AI system (Claude) at the author's request. No person has checked it. Version 5 corrects version 4
in three places and adds Sections 20 and 21.

- The text of the draft of 11 December 2026 (the entry above with its addendum) is released as version 5. The
  three corrections are: the horizon verdict (section 1 of the entry: every changed passage before and after);
  the reading of the thickness as a distance to a horizon (section 2 (a)); the collision time of the zeros 9 and
  10 (section 3; version 4 of the paper did not quote the number, the site did). A summary is in `README.md`
  under "CORRECTIONS to version 4".
- Changed for the release: the date line and the PDF title field of `main.tex` ("Version 5, 11 December 2026.
  It corrects version 4 in three places ..." in place of "Draft of 11 December 2026 after version 2 ... not
  released"); a paragraph "Changes since version 4" at the head of Section 1.6 (`v2_record.tex`, whose title is
  now "Versions 2 to 5: ..."), which states the three corrections; "versions 3 and 4" in place of "the earlier
  drafts" and "the drafts up to 7 December 2026" in the abstract (two places), in Section 17.2 and in the first
  paragraph of Section 20; the source comments at the head of `sec_q_absorber.tex` and `sec_r_motion.tex`; the
  reference to the record of the check in Section 21.3 and to the two studies in the data appendix ("working
  notes of the author, not published"). No other sentence, formula, number, table or figure of the draft was
  changed.
- The public sources were not overwritten with the working files: the changes of the entry above were merged
  into the released sources file by file (three-way merge against the text from which version 4 was made), so
  that the release edits of versions 1 to 4 stand. Thirteen files were merged; conflicts, resolved by hand: the
  date lines of `main.tex` and `From_Nucleus_To_Horizon.tex`, the end of this file, and two paragraphs of
  `scripts/README.md` (head and "Size"). `v2_related.tex` and `v2_verification.tex` are unchanged.
- `nucleus-horizon-twin-ladder.pdf` rebuilt: 186 pages (164 in version 4; 184 in the draft, two more with the
  paragraphs on versions 4 and 5 in Section 1.6), no undefined reference or citation, no multiply defined
  label, widest overfull box 8.8 pt.
- `From_Nucleus_To_Horizon.pdf` (Section 14 alone) rebuilt with the labels of version 5: 30 pages (28 in
  version 4; the two pages are the longer list of references). Its text did not change; version line and
  preface updated; section, equation, table and figure numbers equal those of the paper.
- Size of the PDF. Built with the figures of `figs/` as they are, the paper is 5.8 MB, above the limit of 5 MB
  for one file of the repository. Both PDFs were built with copies of the 42 PNG figures that have palettes of
  at most 256 colours (`scripts/common/small_figs_for_pdf.py`; maximum-coverage quantisation without dithering,
  then lossless recompression with zopfli; pixel dimensions unchanged; largest change of a colour channel in
  any pixel 19 of 255). The paper is 3,730,383 bytes, the standalone section 861,136 bytes. Text and formulas
  are not affected. The files of `figs/` are not changed. A reduction of the pixel dimensions was tried first
  and made many of the line plots larger as files. One page with a figure was compared by eye.
- References to the working notes of the two studies of Sections 20 and 21 were reworded in this file (13
  places) and in `scripts/README.md` (4 places): the notes are not released, and only what was taken into the
  two sections is.
- Scripts of Sections 20 and 21: 28 scripts, released as written, as described in `scripts/README.md`; one
  script written for the release (`scripts/common/small_figs_for_pdf.py`). Not stored: the outputs of the
  scripts, the files of zeros that five of them read, six figures of the studies that the paper does not use.
- Not done: no person has read Sections 20 and 21 or checked the three corrections; the scripts named as "not
  rerun" in the addendum were not rerun; the verification record of Section 1.6 was not taken again; the
  literature marked "from memory" was not looked up.

