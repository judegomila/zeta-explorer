# Release notes: 7 December 2026 (version 4 of the nucleus paper; it corrects version 3)

This file records what was released into `papers/nucleus-horizon/` on 7 December 2026, the two corrections that
the release makes to version 3, every change made to the released copies, what was left out and why, and the
changes to the site. The copies were made on 7 December 2026 from the author's working copy. The changes were
made by an AI system (Claude) at the author's request; a reviewer checks them before the pull request is merged.
The rules are those of `RELEASE_NOTES.md` (sections 4 to 6), `RELEASE_NOTES_V2.md` and `RELEASE_NOTES_V3.md`.
No release, tag or release asset was created or changed: the releases `papers-2026-11-30` and
`papers-2026-12-01-v2` and their assets stay as they are, and no file of this release is larger than 5 MB (the
largest is the paper, 4.9 MB).

Status, unchanged: the paper is a draft, a physical analogy model with exact dictionaries and numerical
comparisons; it is not a proof of the Riemann Hypothesis, not evidence for it and not a physical derivation of
it; no person has checked it. Author: Jude Gomila. The verification record of version 2, printed in Section 1.6,
was not taken again.

## 1. Corrections to version 3

Version 3 (145 pages, 3 December 2026) has been public in this repository since 3 December 2026. Two of its
statements are corrected. Neither is a theorem, an identity or an equivalence of the paper; no proof changed.

### 1.1 The finite-height variance formula of the time delay (bridge thickness a < 1/2)

- What was wrong. Versions 1 to 3 gave the variance of the time delay at height t as
  4V(a) − (t/2π)^(−2a)/(2a²), also written as a prime sum cut at n ≤ t/2π plus (L/a)(t/2π)^(−2a), with
  L = log(t/2π), and rounded to L/a − L² for a ≪ 1/L. The coefficient 1/(2a²) is inaccurate.
- By how much. On the zeros numbered 1,000,001 to 2,000,000 (A. M. Odlyzko's table) the old form is low by
  0.61, 0.52 and 0.065 per cent of the measured variance at a = 0.05, 0.1, 1/4 (68, 47 and 9.5 standard errors);
  on the zeros 200,001 to 400,000 and 50,001 to 100,000 by 0.13 to 0.97 per cent.
- What replaces it. 4V(a) − C(a)(t/2π)^(−2a), with C(a) = −2 ζ(1−2a) ζ(1+2a) A(2a) and A an Euler product
  (equation (87), Section 20.3 of version 4). C(a) = 1/(2a²) − 3.1463 + O(a), so the old coefficient is its
  leading term at small a. On the first window the new form agrees with the measurement to 6 parts in 10^5
  (0.5 standard errors or less), with no free parameter.
- Status of the replacement. Conjectural; a formula of the literature, not a theorem and not a result of the
  paper: Conrey and Snaith, "Applications of the L-functions ratios conjectures" (Theorem 2.5 of the arXiv
  version, which was read), derived from the ratios conjecture of Conrey, Farmer and Zirnbauer under RH for
  1/log T ≪ a < 1/4; found heuristically by Bogomolny and Keating. The paper uses it up to a < 1/2 as an
  extrapolation and says so. The agreement is post hoc: the registered prediction of the test was the old form.
- Not affected: the limit 4V(a) and its proof (Proposition 20.3), the expansion of V(a), the leading form
  L/a − L² for a ≪ 1/L, all figures. Recomputed: one column each of Tables 12 and 39 (changes up to 1.2 per cent
  of the variance).
- Where: abstract (paragraph 12); summary of findings (the item on the heavy-nucleus limit and item 20);
  Sections 13.5, 14.7, 18.4, 19.6, 19.7, 20.3; rows P28, P92, P93 of the table of tests; rows 33 and 83 of the
  dictionary. Each passage, before and after: `nucleus-horizon/REVISION_NOTES.md`, entry of 6 December 2026.

### 1.2 The novelty wording on the maxima constant √5/π = 0.712

- What was said. Version 3, Section 14.9, listed "the count of maxima of τ_a per zero as a function of κ and the
  constant (68)" under "What is new in this section", and Section 14.10 said that the companion value
  0.551/Γ for a fluctuating cross section "was not compared with the literature on Ericson fluctuations". The
  key-results page of the site carried the label "no literature search is recorded" for this item.
- What the literature shows (search of 6 December 2026 in the study behind Section 19; attributions checked on
  7 December 2026 by web search, general queries only).

  | statement | source | checked how | result |
  |---|---|---|---|
  | the autocorrelation function of the time delay, Γ²(Γ² − ε²)/(Γ² + ε²)², with its zero at one width | A. Shushin, D. M. Wardlaw, J. Phys. A 25 (1992) 1503, in a scattering model whose poles are the zeros of zeta; then Lehmann, Savin, Sokolov, Sommers (1995); Vallejos, Ozorio de Almeida, Lewenkopf (1998) | publisher's abstract of the 1992 article; the form of the function in B. Eckhardt, arXiv:chao-dyn/9303013, equation (15), text read; records of the two later articles | verified at that level; the 1992 article itself was not read |
  | √5/π as a density of maxima, for a correlation function of that form | A. L. R. Barbosa, M. S. Hussein, J. G. G. S. Ramos, Phys. Rev. E 88 (2013) 010901(R), on the conductance of quantum dots | text of arXiv:1306.5157 read | verified |
  | the cross-section constant √3/π = 0.551 (counting of maxima); 0.562 for one transfer function | D. M. Brink, R. O. Stephen, Phys. Lett. 5 (1963) 77; M. R. Schroeder, K. H. Kuttruff, J. Acoust. Soc. Am. 34 (1962) 76 (3.91/T60) | Brink and Stephen: bibliographic record, and the text of Dietz, Richter, Samajdar, arXiv:1507.04966, which attributes the method and the value; Schroeder and Kuttruff: deposited abstract | Schroeder and Kuttruff verified at the level of the abstract; Brink and Stephen "reported as" (the 1963 letter was not read) |

- What follows. The value 0.712 per width for the time delay is Rice's formula applied to a published
  correlation function, and the number is in print for another observable with the same correlation function. It
  is an immediate corollary of published results and not new theory. No source was found that states it for a
  time delay; a negative search result is not a proof of absence.
- Where: abstract (paragraph 12); summary of findings (the item on the path in mass and item 20); Sections 13.5,
  14.7, 14.9, 14.10, 19.8; rows P56 and P97 of the table of tests; rows 18, 80, 81 of the dictionary. Each
  passage, before and after: `nucleus-horizon/REVISION_NOTES.md`, entry of 7 December 2026.
- What the paper still states as its own on this point: the identification of the time delay of the model with
  the equal-weight observable of the class; the corrections for overlap, number of ports, width scatter and
  grid; the counts on zeros and L-functions. The group-delay constant 0.869 and the port-number formula are
  stated as "not found in the literature searched".

## 2. What is released, and where

| document | in the repository | pages | files, size |
|---|---|---|---|
| `nucleus-horizon/`, version 4; version 3 (145 pages) is replaced in the folder and stays in the history | both PDFs, LaTeX sources (one new section file, `sec_p_real_data.tex`), 42 figures (4 new), 263 scripts (51 new), 339 small result files (2 new), `REVISION_NOTES.md`, `REFEREE.md`, `ANSWERS.md`, `README.md` | 164; standalone Section 14: 28 | 675 files, 29 MB; largest file 4.9 MB |

No other folder of `papers/` was changed.

### Additions since version 3

New Section 19, "Is anything here measurable? A search for predictions in experimental data". Its answer is
negative: the model has no model-specific connection to experimental data. It records three studies of
6 December 2026:

- a prime-comb template (no physical derivation) tested on Planck 2018, ACT DR6 and SPT-3G with a Boltzmann
  transfer, the Planck plik_lite covariance, ΛCDM and nuisance parameters projected out, 5000 simulations per
  scan, a comb-specificity statistic and a replication registered in advance: null (Planck global p = 0.43;
  joint 0.52; no preference for companions at prime ratios, p = 0.38; a Planck polarisation fluctuation of 5.35
  standard errors does not replicate in Planck temperature or in ACT with SPT; 95 per cent limits on the
  amplitude 0.0012 to 0.020 depending on a and on the scale). An earlier crude look gave the same verdict;
- the maxima constants of a universality class with corrections (0.712 equal-weight delay; 0.561 one cross
  section; 0.869 group delay of one transfer function; a formula for the number of ports), their status in the
  literature (section 1.2 above), and counts registered in advance on public room and reverberation-chamber
  data of the orthogonal class (group-delay count within −1.5 to +2.5 per cent in ten bands; chamber ratio
  1.432 ± 0.013 against 1.434; 9 of 15 usable bands consistent; two classroom bands 10 per cent high against
  the single-width value; one test on summed energy 25 to 35 per cent below all registered alternatives,
  unexplained). This is stated as a test of a universality class and not of the zeta model;
- the control on a table of zeros that led to correction 1.1.

Table of tests 91 to 99 rows; dictionary 79 to 84 rows; 24 bibliography entries; the former Sections 19, 20, 21
are now 20, 21, 22. Details: `nucleus-horizon/README.md`.

## 3. PDFs built from the released sources

| PDF | reason | pages in the working copy, pages released | engine |
|---|---|---|---|
| `nucleus-horizon/nucleus-horizon-twin-ladder.pdf` | the two corrections and Section 19; date line and PDF title field said "Draft ... not released"; Section 1.6 received the paragraph "Changes since version 3" | 163, 164 | pdfLaTeX (latexmk) |
| `nucleus-horizon/From_Nucleus_To_Horizon.pdf` | its source `sec_k_path.tex` changed with both corrections; version line and preface | 28, 28 | pdfLaTeX (latexmk), with the labels of the full paper |

No undefined reference or citation and no multiply defined label in the two builds; widest overfull box 8.8 pt
(as in version 3). Builds were made in a temporary directory and only the PDF was copied; no by-product is in
the folder. Author "Jude Gomila" on each title page and in the PDF field Author; title fields end in
"Version 4"; no e-mail address. SHA-256 of the paper:
`e53a84a8d24476265ce0e97a562480efa9b21b046611d26e78fa0c9c48d2ab60` (4,908,815 bytes).

## 4. Edits to the released copies

The public sources were not overwritten with the working files. The working copy's changes since the text from
which version 3 was made were merged, file by file, into the released sources (three-way merge), so that the
release edits of versions 1 to 3 stand (citation keys, paths, reworded references, version lines,
`v2_*.tex`). Twelve files were merged: `main.tex`, `refs.tex`, `sec_a.tex`, `sec_c.tex`, `sec_d.tex`,
`sec_g_heavy.tex`, `sec_j_limiting.tex`, `sec_k_path.tex`, `sec_o_syk_open.tex`, `From_Nucleus_To_Horizon.tex`,
`REVISION_NOTES.md`, `scripts/README.md`. Six conflicts, all in text that an earlier release had edited, were
resolved by hand (two date lines, one preface line, the end of `REVISION_NOTES.md`, two paragraphs of
`scripts/README.md`). `v2_related.tex` and `v2_verification.tex` are unchanged.

Release edits made after the merge (20 replacements in 7 files). Kinds:

- 4: version line and PDF title field: unreleased draft wording replaced by "Version 4, 7 December 2026" (and
  "corrects version 3")
- 7: reference to an unreleased document reworded ("a working note of the author, not published")
- 3: scripts README brought into line with the released file set
- 2: wording that named a draft replaced by the version numbers, or marked "not released"
- 1: paragraph "Changes since version 3" added to Section 1.6 (new text for the release; it states both
  corrections)
- 1: standalone preface brought into line with the section numbers of version 4
- 1: source comment at the head of the new section
- 1: release head note in `scripts/README.md` ("Public copy of version 4")

No formula, number, statement or proof of the working copy was changed by these edits.

Every release edit, by file: number of replacements, kind, and the new text (cut at 160 characters).

### `nucleus-horizon/main.tex`

| n | kind | new text |
|---:|---|---|
| 1 | version line and PDF title field | `coupled system. Version 4}` |
| 1 | version line and PDF title field | `\date{Version 4, 7 December 2026. It corrects version~3 in two places (changes since version~3: Section~\ref{sec:v2-record}): the finite-height form of the varia` |

### `nucleus-horizon/v2_record.tex`

| n | kind | new text |
|---:|---|---|
| 1 | paragraph "Changes since version 3" added to Section 1.6 | `\subsection{Versions 2, 3 and 4: changes, verification record, related expositions}\label{sec:v2-record} \emph{Changes since version~3.} Version~3 is dated 3~De` |

### `nucleus-horizon/From_Nucleus_To_Horizon.tex`

| n | kind | new text |
|---:|---|---|
| 1 | version line and PDF title field | `twin ladder". Version 4}` |
| 1 | version line and PDF title field | `\date{Version 4, 7 December 2026 (corrects version~3; changes since version~3: this line; the limit $\sqrt5/\pi$ of the maxima constant is stated to be an immed` |
| 1 | standalone preface brought into line with the section numbers of version 4 | `references to Sections 1 to 13 and 15 to 22, to` |

### `nucleus-horizon/sec_p_real_data.tex`

| n | kind | new text |
|---:|---|---|
| 1 | source comment at the head of the new section | `% Record of three studies of 6 December 2026 (working notes of the author, not published): the search with its three tests and referee report; the sharpened` |
| 1 | wording that named a draft marked "not released" | `a draft of 6 December 2026, not released, said that $0.712$ was` |
| 1 | reference to an unreleased document reworded | `This subsection records the test of 6 December 2026 in its sharpened form.` |

### `nucleus-horizon/sec_j_limiting.tex`

| n | kind | new text |
|---:|---|---|
| 1 | wording that named a draft replaced by the version numbers | `Earlier versions of this paper (versions 1 to 3; up to the text of 2 December 2026) used` |

### `nucleus-horizon/scripts/README.md`

| n | kind | new text |
|---:|---|---|
| 1 | scripts README brought into line with the released file set | `(versions 1 and 2; 29 November and 1 December 2026). In the draft of 1 December 2026 three sections were inserted after Section 14, and in the draft of 2 Decemb` |
| 1 | release head note | `Public copy of version 4 (7 December 2026). 'sec_p_real_data' holds 51 scripts and 'data/sec_p_real_data' two result files. No third-party data set of Section 1` |
| 1 | scripts README brought into line with the released file set | `Added for version 4 (6 and 7 December 2026): 51 scripts (0.2 MB) in 'sec_p_real_data' (2 written for the paper; 21, 15 and 13 copies of the scripts of the three` |
| 1 | reference to an unreleased document reworded | `directory 'study/' holds the scripts of the study of 6 December 2026 as written (its pre-registrations, test reports, referee report and idea files are a workin` |
| 1 | scripts README brought into line with the released file set | `The names 'PREREG.md', 'THEORY.md', 'REPORT.md' and 'DATA.md' in comments and printed labels of these scripts are working notes of the studies; they are not rel` |

### `nucleus-horizon/REVISION_NOTES.md`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `This entry was written for the working draft of that date; the draft was released, with the revision of 7 December 2026, as version 4 (last entry of this file).` |
| 1 | reference to an unreleased document reworded | `(a working note of the author, not published) and were not recomputed.` |
| 1 | reference to an unreleased document reworded | `- The files of the study were not edited; three of its scripts (not copied) contain a local path.` |
| 1 | reference to an unreleased document reworded | `both working notes of the author, not published: the sharpened test of the comb (report, pre-registration, figures, scripts) and the maxima constants` |
| 1 | reference to an unreleased document reworded | `- The files of the two studies were not edited.` |

New files written for the release: this file. `nucleus-horizon/README.md` was revised for version 4 (status
line; a section "Version 4" that begins with "CORRECTIONS to version 3"; counts and sizes);
`nucleus-horizon/REVISION_NOTES.md` received an entry "Release as version 4". In the two working entries of
`REVISION_NOTES.md` the number of the summary item for Section 19 was written "item 12" and is item 20; it was
changed in place (three mentions) with a note.

Scripts of the three studies of Section 19 (49 files) are released as written; a pattern search found no local
path, machine name, user name or address in them, and no edit was needed. Thirteen of the scripts of the study of
the maxima constants were selected (theory, the registered tests, post hoc checks, tables and figures); its 14
helper scripts that inspect or fetch remote files and its copy of a third-party HDF5 reader were left out.

## 5. Not released, and why

- Third-party data of Section 19, none of which is stored: the Planck 2018 plik_lite files, the ACT DR6 and
  SPT-3G D1 band powers and covariances, the Planck half-mission maps; the room data sets of the Technical
  University of Denmark, the cavity data sets of the University of Maryland, the reverberation-chamber data set
  of NIST, the data set of Erb and Anlage; A. M. Odlyzko's table of the first 2,001,052 zeros (14.4 MB
  compressed) and his blocks at greater height. Each is cited in the paper and listed with its source or DOI in
  `nucleus-horizon/scripts/README.md`.
- The outputs of the scripts of the three studies (scan products, simulation tables, JSON results): data dumps;
  the numbers taken from them are in the paper.
- The working notes of the three studies: reports, pre-registrations, literature notes with the search log, a
  four-page proposal for a measurement. Only what was taken into Section 19 is released.
- Nine further figures of the two later studies (four are used in the paper and released).
- As before: the two subfolders with standalone copies of earlier sections; run logs.

## 6. Left as it is, after review

- The names `PREREG.md`, `THEORY.md`, `REPORT.md`, `DATA.md` in comments of the scripts of the studies: the notes
  are not released; `scripts/README.md` says so (as for the working-note names of the first release, section 5
  of `RELEASE_NOTES.md`).
- The first line of `scripts/sec_p_real_data/maxima_constants/zeta_check.py`, which says that all zeros used are
  inside the numerically verified range: the blocks near the 10^21-st and 10^22-nd zero are above it. The script
  is released as written; `scripts/README.md` and the paper state the fact.
- A `sys.path` line in three scripts that points to a `vendor/` directory beside them (the HDF5 reader, not
  stored): harmless when the directory is absent; `scripts/README.md` says what to install.
- The words "the study", "the referee" (a second AI pass), "first look" for the working steps behind Section 19.
- The dates of the working files (6 and 7 December 2026) inside the documents.

## 7. Scan

Scanned after the last edit: every changed or new text file (74 files) with a pattern search, new files in full
and changed files on their added lines; the two PDFs by their extracted text (`pdftotext`), their metadata
(`pdfinfo` and `pdfinfo -meta`) and their raw strings; the four new figures by their strings (they carry the
name and version of the plotting library only). `exiftool` was not installed. Patterns: absolute home and system
paths and home-relative paths; names of the working repositories, of the local clone directories and of the
machines; user-and-host strings; IPv4 addresses; e-mail addresses; key and token prefixes; names of unreleased
folders and documents. Result: no match. The repository checks (`scripts/check-commit-hygiene.sh`,
`scripts/engine-guard.mjs staged`, `gitleaks protect --staged`) were run on the staged changes and passed, as
did `npm run build`, `scripts/smoke-tests.mjs` (32 passed, 0 failed) and `scripts/verify-key-results.mjs`. The only personal name in the released files other than names of cited authors is the author's.

## 8. Points for the reviewer and the author

1. Both corrections concern statements that were public for four days. The README of the paper, the top-level
   README, the manifest entry and Section 1.6 of the paper each say "corrects version 3".
2. The replacement formula of correction 1.1 is conjectural and is used outside the range in which its source
   states it (1/4 ≤ a < 1/2); the paper says so.
3. Correction 1.2 rests on a literature search by an AI system. Two of the four sources were checked through
   their abstracts only, and one (Brink and Stephen 1963) through a later paper; the paper marks each level.
   "Not found" for the group-delay constant 0.869 is a weak negative.
4. The numbers of the two later studies of Section 19 were not recomputed for the paper and had no second pass.
5. The Observatory (`observatory/`, not touched by this release) still shows the earlier finite-height forms in
   its limiting-temperature tab; the places are listed in section 9.
6. The paper is 4.9 MB, close to the 5 MB limit of the repository for a single file.

## 9. Site

`src/data/papers-release-manifest.js`: entry of the nucleus paper (summary with "corrects version 3" and both
corrections, size, pages 164, date, SHA-256). `README.md` (top level): the line of the paper in the papers list.
`src/data/key-results.js`:

- `time-delay-maxima` ("Maxima law for the time delay"): importance 2 to 1, tier "holds, limited consequence"
  to "holds, mainly internal", rank 9 to 11; novelty label "no literature search is recorded" to "the constant
  is a corollary of published results; the counts on zeros are the project's". Reason, by the page's written
  criteria: the headline constant is a known one, so the main content is "a recomputation of known facts" in the
  project's vocabulary (score 1), and the tier for content that is known. Its evidence names the sources and its
  note says why. `geometric-form-argument` and `intertwiner-last-step` move up one rank; no other score changed.
- `limiting-temperature`: the evidence line gives the finite-height form with the coefficient C(a) and its
  conjectural status. The item did not quote the old coefficient; scores unchanged.
- `nucleus-r-function`: counts of version 4; the note names the result of Section 19.
- Labels of links give the page counts of version 4.

Record: `research-checkpoints/key-results-assessment-2026-12-02/README.md`, section "7 December 2026".
`src/pages/KeyResultsPage.jsx`: one clause in the paragraph on how the items were assessed.
`src/pages/HowTheProofWorksPage.jsx` does not mention the formula or the maxima law and was not changed. No other
site text quotes the old formula or the old novelty wording (search of `src/` and of the top-level documents).

Observatory, reported and not changed (the folder is outside this release):

- `observatory/docs/TWIN-LADDER-NUCLEUS.md`, section 6, "Drawn" and "Status": "the rounded form
  (1 − e^(−2aL))/(2a²) ... and its small-a form L/a − L²", "Rounding: numerical observation".
- `observatory/dist/methods.html`, section 06d: "Rounding at height t ... variance ≈ (1 − e^(−2aL))/(2a²) →
  L/a − L² for a ≪ 1/L, → 1/(2a²) for a ≫ 1/L".
- `observatory/dist/rails-model.js`: `roundedVariance` (the same expression) and `truncatedVariance`
  (2 Σ_{n ≤ t/2π} Λ(n)² n^(−1−2a) + (L/a)(t/2π)^(−2a), the form of versions 1 to 3 of the paper).
- `observatory/dist/models-sections.js`: the legend and read-outs of the limiting-temperature tab ("L/a − L²",
  "Truncated prime sum (heuristic)") and its status text.

What would need changing there: the sine-kernel expression (1 − e^(−2aL))/(2a²) is correct as the leading form
for a ≪ 1/L only, and is 1, 3 and 11 per cent above the measured variance at a = 0.05, 0.1, 1/4 at heights near
10^6; the "truncated prime sum" read-out is the form corrected in section 1.1 and should be replaced by
4V(a) − C(a)(t/2π)^(−2a), labelled conjectural, or removed. The Observatory does not present the maxima
constant.

## 10. What was not done

- No person has checked version 4, either correction or this release.
- No script was rerun for the release; the numbers of the two later studies were not recomputed.
- The verification record and the list of related expositions are those of 1 and 2 December 2026.
- The articles of Brink and Stephen (1963), Shushin and Wardlaw (1992) and Schroeder and Kuttruff (1962) were
  not read in full.
- The Observatory was not changed.
- No release or tag was made; version 3 is available through the history of the repository only.
