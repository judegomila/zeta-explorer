# Release notes: 11 December 2026 (version 5 of the nucleus paper; it corrects version 4)

This file records what was released into `papers/nucleus-horizon/` as version 5 of 11 December 2026, the three
corrections that the release makes to version 4, every change made to the released copies, what was left out and
why, and the changes to the site. The copies were made on 11 December 2026 from the author's working copy. The
changes were made by an AI system (Claude) at the author's request; a reviewer checks them before the pull
request is merged. The rules are those of `RELEASE_NOTES.md` (sections 4 to 6), `RELEASE_NOTES_V2.md`,
`RELEASE_NOTES_V3.md` and `RELEASE_NOTES_V4.md`. No release, tag or release asset was created or changed: the
releases `papers-2026-11-30` and `papers-2026-12-01-v2` and their assets stay as they are, and no file of this
release is larger than 5 MB (the largest is the paper, 3.7 MB; section 3 says how).

Status, unchanged: the paper is a draft, a physical analogy model with exact dictionaries and numerical
comparisons; it is not a proof of the Riemann Hypothesis, not evidence for it and not a physical derivation of
it; no person has checked it. Author: Jude Gomila. The verification record of version 2, printed in Section 1.6,
was not taken again.

## 1. Corrections to version 4

Version 4 (164 pages, 7 December 2026) has been public in this repository since 7 December 2026. Three
statements are corrected. None is a theorem, an identity or an equivalence of the paper; no proof changed.
Section numbers below are those of version 5 unless marked.

### 1.1 The horizon verdict: "the model is lossless where a horizon absorbs"

- What version 4 said (as did version 3, public since 3 December 2026). Abstract: "The exterior of a horizon
  absorbs (greybody factors computed) and the model does not." Section 17.2: "No for the horizon seen from
  outside: it absorbs. The model on the real axis returns all flux (|S_a| = 1) [...] It does not match the
  absorbing exterior". The same in item 18 of the summary of findings, row P77 of the table of tests and row 68
  of the dictionary ("NO COUNTERPART for the exterior").
- What is right. |S_a| = 1 on the real axis is the unitarity of a determinant over all channels. Every
  one-channel reading with coupling b and absorption c absorbs:
  A_{b,c}(t) = 1 − |ξ(1/2+c−b+it)|² / |ξ(1/2+c+b+it)|² = 1 − exp(−∫_{c−b}^{c+b} τ_u(t) du),
  an identity (equation (86)), with complete absorption at every zero when c = b. The differences from a horizon
  are the law of the mean (a power of t against one exponential step per mode), the lines at the zeros, the fate
  of the absorbed flux (the other channels of a determinant; no interior), and A(0) > 0. "A black hole is the
  strong-overlap limit of the model" is an analogy that holds only for the absence of resolved lines.
- Why. The earlier answer compared the determinant S_a with a one-mode transmission; it was written before the
  bridge thickness was read as uniform absorption (version 3, Section 18.5) and was not revised with it.
- Status of the replacement. The formula is an identity, checked to 10^−40 at four points (reproduced on
  11 December 2026: at most 3.4 × 10^−41); 0 < A ≤ 1 is a theorem for max(b, c) ≥ 1/2 and, for all b, c > 0,
  equivalent to the Riemann Hypothesis and not asserted. The mean on the diagonal c = b is an estimate. The
  comparison with a horizon is an analogy with four stated differences.
- Not affected: the unitarity of S_a as a formal analogue of an assumed unitary evaporation; "no information on
  the zeros passes in either direction"; every theorem, identity and number of the earlier sections; the
  greybody factors of Table 25 (recomputed with the far-field tail corrected: unchanged to the digits shown).
- Where: abstract, item (10); summary of findings, item 18; Section 17.2 (answer; items (i) and (ii)); Section
  17.8, item 3; row P77; dictionary row 68; Section 6.7 (item added). Nine further passages were brought into
  line without a change of verdict. Each passage, before and after: `nucleus-horizon/REVISION_NOTES.md`, entry
  of 11 December 2026, section 1.

### 1.2 The bridge thickness read as a distance to a horizon

- What version 4 said. Section 17.6: "Its only inward parameter is the thickness a." Table 28: "the double pole
  of V is at a = 0, the 'horizon', not deeper"; a row "a = 0 as the bifurcation surface" (ANALOGY); "a is not a
  distance", with no test. Sections 21.5 and 22.6 of version 4 (class B: SPECULATION, refuted as maps):
  σ = 1/2 + a as a proper distance, σ = ℓ/ℓ_H.
- What is right. The thickness is not a distance to a horizon. In Rindler form the local temperature at proper
  distance d is 1/(2πd). Three temperature-like quantities of the model demand three different distances: the
  standard deviation of the time delay, d = a/(π√2) at small a; the temperature of the prime gas,
  d = (1/2 + a)/2π; the boost temperature of the gamma factor, d = 1 for every a (Section 21.7). The positions
  of the resonances do not depend on a, and thinning the bridge lowers the mean absorption.
- Why. Version 4 denied the reading in one row and used "inward" and "horizon" for the thickness in others; no
  consistency test had been made. The test fails.
- Not affected: the labels of the passages (ANALOGY; SPECULATION, already refuted); the numbers.
- Where: Section 17.6 (answer); Table 28 (three rows); dictionary row 72; Sections 23.5 and 24.6; Section 6.7
  (item added). Same entry of `REVISION_NOTES.md`, section 2 (a). Section 2 (b) of that entry lists three
  passages extended by the statement that the model has no natural temperature.

### 1.3 One number: the heat-flow collision time of the zeros 9 and 10

- What was public. Version 4 of the paper did not quote this number. The site in this repository recorded
  −1.8837 as the exact collision time of the zeros 9 and 10 under the backward de Bruijn–Newman flow.
- What is right. −1.877909073 (−1.877909072972535: Newton iteration on the double zero of the exact H_t at 50
  digits, two quadrature rules; a bisection agrees to 10^−17; two extrapolations to 10^−7). Run again for this
  release: reproduced (section 3).
- Why. The stored value is for the same definition and pair and is low by 0.0058. Probable cause, not verified
  by running the site's program: the sign of H_t near the double zero (3.2 × 10^−18 against terms that sum to
  0.06) is not resolved in double precision.
- Where: Section 21.3; row P106. The key-results page already gives −1.877909 and records the difference. The
  other site files that carry −1.8837 (data modules under `src/data/` and one page) are not part of this
  release and are not changed by it; point 3 of section 8.

## 2. What is released, and where

| document | in the repository | pages | files, size |
|---|---|---|---|
| `nucleus-horizon/`, version 5; version 4 (164 pages) is replaced in the folder and stays in the history | both PDFs, LaTeX sources (two new section files, `sec_q_absorber.tex`, `sec_r_motion.tex`), 49 figures (7 new), 292 scripts (29 new), 339 small result files (none new), `REVISION_NOTES.md`, `REFEREE.md`, `ANSWERS.md`, `README.md` | 186; standalone Section 14: 30 | 713 files, 29 MB; largest file 3.7 MB |

No other folder of `papers/` was changed.

### Additions since version 4

- Section 20, "The horizon as an absorber: Kirchhoff's law, greybody factors, and echoes within the model": the
  absorption identity, its mean and ripple; emission by Kirchhoff's law as a definition (no natural
  temperature); greybody factors recomputed (Hawking powers within 0.2 per cent of the published values);
  echoes at the delays log n (an identity within the model for c − b > 1/2; SPECULATION as a statement about
  gravitational waves: no unit of time, no derivation, published searches null); the membrane; the corrected
  verdict; the Klein surface of the Observatory and its puncture (one identity, two analogies, two statements
  without counterpart).
- Section 21, "Motion: the heat flow of the zeros, thickness as heat time, and what does not resemble infall or
  spin": the first-order law of the zeros under the de Bruijn–Newman flow; the next pairs to leave the line
  (Table 38); the collision time of correction 1.3; the thickness as a heat time t = 2a², with the exact formula
  H_t(2T) = (4√(πt))^−1 ∫_0^∞ A_a(T) e^(−a²/t) da (Proposition 21.1); the time delay is not a dwell time; the
  Rindler test of correction 1.2; chirality for complex characters; no superradiance; tracers.

Table of tests 99 to 113 rows; dictionary 84 to 94 rows; 21 bibliography entries; seven figures (21 to 27), two
tables (38, 39), ten numbered equations (86 to 95); the former Sections 20, 21, 22 are now 22, 23, 24. Details:
`nucleus-horizon/README.md`.

## 3. Checks made for the release, and the PDFs

### Scripts run again (11 December 2026)

The scripts of Sections 20 and 21 had been copied into the working copy with a syntax check only. Eleven were
run from the copies (in a scratch copy of the directory tree; python 3.14 with python-flint 0.9.0; 8 GB cap, at
most four processes). Every number compared reproduces to the digits printed in the paper; no number of the
paper was changed.

| script | quantity | paper | run |
|---|---|---|---|
| `abs_identities.py` | absorption identity: modulus form (four points); exponential form | 10^−40; 5 × 10^−41 | at most 3.4 × 10^−41; 4.9 × 10^−41 |
| | A_{a,a}(0) at a = 1/4, 1/2, 1; M(1/4, 1); G_0(1/4), g_1(1/4) | 0.0115, 0.0451, 0.168; 1.04393; 0.23125, 3.2477 | 0.011484, 0.045123, 0.168273; 1.04393104; 0.23125221, 3.24768722 |
| `mellin_check.py` | Mellin identities | 30 digits | residuals 4.6 × 10^−41, 1.1 × 10^−39 |
| `echo_fft.py 10000 3000` | echo amplitudes at n = 2 to 6, measured | 0.1228, 0.1069, 0.0515, 0.0739, 0.0131 | 0.12275, 0.10685, 0.05146, 0.07389, 0.01307 |
| | the same, predicted | 0.1232, 0.1071, 0.0518, 0.0739, 0.0132 | 0.12315, 0.10705, 0.05178, 0.07393, 0.01318 |
| `klein_puncture.py` | seam identity | 6 × 10^−42 | 5.7 × 10^−42 |
| `t01_validate.py` | 649 zeros of H_0 against 2g_n | 4 × 10^−11 | 3.7 × 10^−11 |
| `t02_flow.py fwd` | mean displacement of zeros 101 to 640 at t = 0.5, 1, 2, 5 (−πt/4 = −0.3927, −0.7854, −1.5708, −3.9270) | −0.3905, −0.7809, −1.5611, −3.8964 | −0.39052, −0.78090, −1.56111, −3.89637 |
| | variance of the normalised gaps at t = 0, 0.5, 1, 2, 5 | 0.1415, 0.0506, 0.0213, 0.0047, 0.00013 | 0.14153, 0.05058, 0.02129, 0.00466, 0.000127 |
| `t03_collisions.py` | Table 38, first eight rows (five numbers each); pairs with the bound defined | as printed; 29 | all 40 entries agree; 29 |
| `t09_spin.py` | character mod 5 with χ(2) = i: first zeros for t > 0 and t < 0 | 6.18358, 8.45723, 12.67495; −4.13290, −9.44293, −11.28290 | 6.183578, 8.457229, 12.674946; −4.132904, −9.442931, −11.282896 |
| `t15_check_zeros_9_10.py` | collision time of zeros 9 and 10; bisection; extrapolation from the conjugate pair | −1.877909072972535; −1.87790907297253527; −1.87790920 | −1.87790907297253526; −1.87790907297253527; −1.877909196 |
| `t15b_local_approximations.py`, `t15c_csv_criterion.py` | nine local approximations; criterion value | as printed; 1.31 | all agree; 1.3059 |

The mean displacement is not an output of `t02_flow.py`; it was computed from its file of zeros as the paper
defines it. Not run again: `abs_stats.py`, `abs_emission.py`, `greybody.py`, both `make_figs.py`,
`t01b_velocity.py`, `t02_flow.py bwd`, `t04_tracks.py`, `t06_lehmer.py` (lower block of Table 38),
`t07_delay.py`, `t08_thickness.py`, `t10` to `t14`; their numbers are those of the studies of 8 December 2026.
Four sentences of the paper and a paragraph of `scripts/README.md` now say which numbers were recomputed.

### The standalone Section 14

In the working copy `From_Nucleus_To_Horizon.pdf` still carried the cross-references of 7 December: it cited the
limiting temperature, the fluid and the strings as Sections 20, 21, 22, which are 22, 23, 24 from version 5 on.
It was rebuilt with the labels of the full paper; preface "Sections 1 to 13 and 15 to 24". The text of the
section did not change.

### PDFs built from the released sources

| PDF | reason | pages in the working copy, pages released | engine |
|---|---|---|---|
| `nucleus-horizon/nucleus-horizon-twin-ladder.pdf` | the three corrections and Sections 20, 21; date line and PDF title field said "Draft ... not released"; Section 1.6 received the paragraph "Changes since version 4" | 184, 186 | pdfLaTeX (latexmk) |
| `nucleus-horizon/From_Nucleus_To_Horizon.pdf` | cross-references into the paper (above); version line and preface | 30, 30 | pdfLaTeX (latexmk), with the labels of the full paper |

No undefined reference or citation and no multiply defined label in the two builds; widest overfull box 8.8 pt
(as in version 4). Builds were made in a temporary directory and only the PDF was copied; no by-product is in
the folder. Author "Jude Gomila" on each title page and in the PDF field Author; title fields end in
"Version 5"; no e-mail address.

Size. Built with the files of `figs/` as they are, the paper is 5,775,378 bytes, above the limit of 5 MB for
one file. Of these, 3.4 MB are the PNG images in use, 1.2 MB page content, 0.8 MB fonts. Tried and not used:
a rewrite with Ghostscript without downsampling (6.7 MB, larger); regeneration of object streams (5.9 MB,
larger); a reduction of the pixel dimensions (many of the line plots became larger as files). Used: both PDFs
were built with copies of the 42 PNG figures written by `nucleus-horizon/scripts/common/small_figs_for_pdf.py`:
a palette of at most 256 colours per figure (maximum-coverage quantisation, no dithering), then lossless
recompression (zopfli). Pixel dimensions unchanged; the largest change of a colour channel in any pixel of any
figure is 19 on the scale 0 to 255; the figures of `figs/` are not changed and stay at full colour depth. This
is a reduction of colour depth, not of pixel resolution, and it is not lossless; no content was dropped, and
text and formulas are untouched and selectable. Result: 3,730,383 bytes (paper), 861,136 bytes (standalone).
One page with a figure was compared by eye. SHA-256 of the paper:
`ea84e58b07bce8187aa87e06f56a1ff9dd3a2bec729bf8ac71c7be829baaba49` (3,730,383 bytes).

## 4. Edits to the released copies

The public sources were not overwritten with the working files. The working copy's changes since the text from
which version 4 was made were merged, file by file, into the released sources (three-way merge), so that the
release edits of versions 1 to 4 stand (citation keys, paths, reworded references, version lines,
`v2_*.tex`). Thirteen files were merged: `main.tex`, `refs.tex`, `sec_a.tex`, `sec_b.tex`, `sec_c.tex`,
`sec_d.tex`, `sec_h_fluid.tex`, `sec_i_strings.tex`, `sec_n_hawking.tex`, `sec_p_real_data.tex`,
`From_Nucleus_To_Horizon.tex`, `REVISION_NOTES.md`, `scripts/README.md`. Five conflicts, all in text that an
earlier release had edited, were resolved by hand (two date lines with their title fields, the end of
`REVISION_NOTES.md`, two paragraphs of `scripts/README.md`). `v2_related.tex` and `v2_verification.tex` are
unchanged. New files copied: the two section files, seven figures, 28 scripts.

Release edits made after the merge (36 replacements in 9 files). Kinds:

- 16: reference to an unreleased document reworded
- 4: scripts README brought into line with the released file set
- 4: wording that named a draft replaced by the version numbers
- 4: version line and PDF title field
- 3: name of the working repository or local working path removed
- 2: release head note
- 2: source comment at the head of the new section
- 1: paragraph "Changes since version 4" added to Section 1.6

No formula, number, statement or proof of the working copy was changed by these edits.

Every release edit, by file: number of replacements, kind, and the new text (cut at 160 characters).

### `nucleus-horizon/main.tex`

| n | kind | new text |
|---:|---|---|
| 1 | wording that named a draft replaced by the version numbers | `(item 13; versions 3 and 4 said here that the model does not absorb)` |
| 1 | wording that named a draft replaced by the version numbers | `(13) The horizon as an absorber. Versions 3 and 4 said that the model is lossless where a horizon absorbs.` |
| 1 | version line and PDF title field | `coupled system. Version 5}` |
| 1 | version line and PDF title field | `\date{Version 5, 11 December 2026. It corrects version~4 in three places (changes since version~4: Section~\ref{sec:v2-record}): the verdict that the model is l` |

### `nucleus-horizon/v2_record.tex`

| n | kind | new text |
|---:|---|---|
| 1 | paragraph "Changes since version 4" added to Section 1.6 | `% paragraph on version 4 added 7 December 2026; paragraph on version 5 added 11 December 2026. \subsection{Versions 2 to 5: changes, verification record, relate` |

### `nucleus-horizon/From_Nucleus_To_Horizon.tex`

| n | kind | new text |
|---:|---|---|
| 1 | version line and PDF title field | `twin ladder". Version 5}` |
| 1 | version line and PDF title field | `\date{Version 5, 11 December 2026 (issued with version~5 of the full paper, which corrects version~4; the text of this section is unchanged; changes since versi` |

### `nucleus-horizon/sec_q_absorber.tex`

| n | kind | new text |
|---:|---|---|
| 1 | wording that named a draft replaced by the version numbers | `concluded in versions 3 and 4 of this paper that` |
| 1 | source comment at the head of the new section | `% The horizon as an absorber (added 11 December 2026 from the study of 8 December 2026, % a working note of the author, not published). Corrects` |

### `nucleus-horizon/sec_r_motion.tex`

| n | kind | new text |
|---:|---|---|
| 1 | source comment at the head of the new section | `% Motion (added 11 December 2026 from the study of 8 December 2026, a working note of the author, not published).` |
| 1 | reference to an unreleased document reworded | `and \texttt{t15b\_local\_approximations.py}; the record of the check is a working note of the author, not published. The pair` |

### `nucleus-horizon/sec_n_hawking.tex`

| n | kind | new text |
|---:|---|---|
| 1 | wording that named a draft replaced by the version numbers | `(Versions 3 and 4 of this paper said here` |

### `nucleus-horizon/sec_d.tex`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `From two studies of 8 December 2026 (working notes of the author, not published).` |

### `nucleus-horizon/scripts/README.md`

| n | kind | new text |
|---:|---|---|
| 1 | release head note | `Public copy of version 4 (7 December 2026). 'sec_p_real_data' holds 51 scripts and 'data/sec_p_real_data' two result files. No third-party data set of Section 1` |
| 1 | scripts README brought into line with the released file set | `### Sections 20 and 21 of version 5 (the draft of 11 December 2026): 'sec_q_absorber', 'sec_r_motion'` |
| 1 | reference to an unreleased document reworded | `The scripts are copies of those of the two studies of 8 December 2026 (working notes of the author, not published; the notes, the answers and six further figure` |
| 1 | name of the working repository or local working path removed | `instead of a local path.` |
| 1 | reference to an unreleased document reworded | `'abs_fig2', 'abs_fig3b', 'abs_fig4' are not used in the paper and not released` |
| 1 | reference to an unreleased document reworded | `'mot_fig2', 'mot_fig3', 'mot_fig4' are not used in the paper and not released` |
| 1 | scripts README brought into line with the released file set | `The copies named above as run on 11 December 2026 run from these directories; the copies not rerun pass a syntax check only. The name 'NOTE.md' in comments of t` |
| 1 | release head note | `The scripts named in the entry of 11 December 2026 below were run again on that day and reproduce the numbers quoted from them. 'common/small_figs_for_pdf.py' (` |
| 1 | scripts README brought into line with the released file set | `In the draft of 11 December 2026 two more sections were inserted after them, 'sec_q_absorber' and 'sec_r_motion'; its text is version 5 of the paper (11 Decembe` |
| 1 | scripts README brought into line with the released file set | `Added for version 5 (11 December 2026): 28 scripts (0.11 MB; 25 copies of the scripts of the two studies of 8 December 2026 and 3 written for the check of one c` |

### `nucleus-horizon/REVISION_NOTES.md`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `This entry was written for the working draft of that date; the draft was released, with the addendum below, as version 5 (last entry of this file). Made by an A` |
| 1 | name of the working repository or local working path removed | `The public copy (version 4) was not touched by this revision.` |
| 1 | reference to an unreleased document reworded | `from the section draft of the study. Harmonised:` |
| 1 | reference to an unreleased document reworded | `statements taken over from the note of the study where the draft was shorter` |
| 1 | reference to an unreleased document reworded | `(ten subsections), from the section draft of the study. Harmonised:` |
| 1 | reference to an unreleased document reworded | `(copies; the other six figures of the studies are not released).` |
| 1 | reference to an unreleased document reworded | `- For the check of the stored number: a record of the check (a working note of the author, not published), the three scripts 't15_check_zeros_9_10.py', 't15b_` |
| 1 | reference to an unreleased document reworded | `(list of the note of the absorber study):` |
| 1 | reference to an unreleased document reworded | `### 3. One stored number checked (Section 21.3)` |
| 1 | reference to an unreleased document reworded | `The files of the site that carry -1.8837 are listed in the record of the check (a working note of the author, not published); they were not edited in this revis` |
| 1 | reference to an unreleased document reworded | `- The site records -1.8837 in several files (listed in the record of the check); they were not edited, as instructed.` |
| 1 | reference to an unreleased document reworded | `- The files of the two studies were not edited; the record of the check, three scripts and two small output files were added to them.` |
| 1 | name of the working repository or local working path removed | `(three scripts loaded them from a local path)` |

New files written for the release: this file and `nucleus-horizon/scripts/common/small_figs_for_pdf.py`.
`nucleus-horizon/README.md` was revised for version 5 (status line; a section "Version 5" that begins with
"CORRECTIONS to version 4"; counts and sizes; the build note on figure size); `nucleus-horizon/REVISION_NOTES.md`
received an entry "Release as version 5".

The 28 scripts of Sections 20 and 21 are released as written; a pattern search found no absolute path, machine
name, user name or address in them, and no edit was needed.

Two changes were made in the working copy before the release and reached the public copy through the merge:
the rebuilt standalone section, and the sentences that say which numbers were recomputed (section 3).

## 5. Not released, and why

- The working notes of the two studies of 8 December 2026 (notes, answers to the author's questions, section
  drafts) and the record of the check of the collision time: only what was taken into Sections 20 and 21 is
  released.
- The outputs of the scripts of the two studies and of the runs of 11 December 2026: data dumps; the numbers
  taken from them are in the paper.
- Six further figures of the two studies (seven are used in the paper and released).
- Third-party and regenerable input: the two files of zeros that five scripts read (A. M. Odlyzko's table of
  the first 10^6 zeros; the zeros up to height 10^6): `nucleus-horizon/scripts/README.md`, "Input that is not
  stored", gives the source or the command for each. The zeros of Dirichlet L-functions quoted from a public
  database are computed again by `t09_spin.py` and are not stored.
- The palette copies of the figures used for the build (regenerated by the script named in section 3).
- As before: the two subfolders with standalone copies of earlier sections; run logs.

## 6. Left as it is, after review

- The name `NOTE.md` in comments of two scripts of Section 21, and a relative path to an interpreter in the
  first lines of `sec_r_motion/make_figs.py`: the note and the environment are not released;
  `scripts/README.md` says so.
- "The author's site" and "the author's Observatory" in Sections 20 and 21: both are in this repository.
- The words "the study" for the working steps behind Sections 20 and 21, and their date (8 December 2026).
- The flags "from memory" on several statements of the literature (the RP³ geon, 't Hooft's map, the Euclidean
  period, the Kerr statements, the theorems of Csordas, Smith and Varga and of Ki, Kim and Lee): the paper
  marks each; they were not looked up for the release.
- The date line of the standalone section says that it is issued with version 5; its text has no correction.

## 7. Scan

Scanned after the last edit: every changed or new text file (51 files) with a pattern search, new files
in full and changed files on their added lines; the two PDFs by their extracted text (`pdftotext`), their
metadata (`pdfinfo` and `pdfinfo -meta`) and their raw strings; the seven new figures by their strings (they
carry the name and version of the plotting library only). `exiftool` was not installed. Patterns: absolute home
and system paths and home-relative paths; names of the working repositories, of the local clone directories and
of the machines; user-and-host strings; IPv4 addresses; e-mail addresses; key and token prefixes; names of
unreleased folders and documents. Result: no match other than the items of section 6 (`NOTE.md` twice, the
relative interpreter path once) and the sentences of the release documents that name them. The repository
checks (`scripts/check-commit-hygiene.sh`, `scripts/engine-guard.mjs staged`, `gitleaks protect --staged`) were
run on the staged changes and passed, as did `npm run build`, `scripts/smoke-tests.mjs` (32 passed, 0 failed)
and `scripts/verify-key-results.mjs` (40 items). The only personal name in the released files other than names
of cited authors is the author's.

## 8. Points for the reviewer and the author

1. Corrections 1.1 and 1.2 concern statements that were public for eight days (since version 3) and stayed in
   version 4. The README of the paper, the top-level README, the manifest entry and Section 1.6 of the paper
   each say "corrects version 4".
2. Correction 1.1 replaces a verdict by an identity and an analogy with four stated differences. No second AI
   pass and no person has checked Sections 20 and 21; their numbers are those of the studies except where
   section 3 lists a rerun.
3. Correction 1.3: the value −1.8837 still stands in site files outside this release (`src/data/` modules and
   one page; another pull request is changing files of that group). They should be brought to −1.877909.
4. The figures in the released PDFs have palettes of 256 colours (section 3). This is a third method beside the
   two that were asked for (lower pixel resolution; lossless compression); those two did not bring the file
   under 5 MB without visible loss. If full colour depth is wanted in the PDF, the alternative is a file of
   5.8 MB.
5. The page `src/pages/KeyResultsPage.jsx` dates its summary "2 December 2026" and the later items "24 November
   to 2 December 2026"; it was not changed (outside the files of this release). One item now dates from
   11 December.
6. The Observatory (`observatory/`, not touched) is cited in Sections 20 and 21 for its Klein surface and its
   tracer flows; nothing in it was compared again with the paper for this release.

## 9. Site

`src/data/papers-release-manifest.js`: entry of the nucleus paper (summary with "corrects version 4" and the
three corrections, size, pages 186, date, SHA-256). `README.md` (top level): the line of the paper in the papers
list. `src/data/key-results.js`:

- `nucleus-r-function`: counts of version 5 (186 pages, 292 scripts); the evidence names the reruns of
  11 December; the note states the verdict on absorption in one sentence (every one-channel reading absorbs, by
  a law that differs from a horizon's; the thickness is not a distance to a horizon). Scores unchanged.
- Added, `thickness-heat-time` ("Bridge thickness as a heat time: t = 2a², with an exact formula joining the
  two-rail model to the de Bruijn-Newman flow"): importance 1, tier "holds, mainly internal", rank 23. Reason,
  by the page's written criteria: the formula is the classical Gaussian representation of H_t written with the
  rail of the model, "a restatement of known mathematics in the project's vocabulary" (score 1); it is a
  proved, checkable statement.
- Not added, "echoes at the delays log n; speculation for gravitational waves": the verified part is a
  Dirichlet series read as delays (the prime comb of Section 19 in another observable), and the part that
  would make it an item is labelled SPECULATION in the paper; the page lists what holds.
- Ranks 23 to 39 became 24 to 40. Labels of links give the page counts of version 5 (186 and 30).

Record: `research-checkpoints/key-results-assessment-2026-12-02/README.md`, section "11 December 2026".
No other file under `src/` was changed. The Observatory was not changed.

## 10. What was not done

- No person has checked version 5, the corrections or this release.
- Fifteen of the 28 scripts of Sections 20 and 21 were not run again (section 3; two more are modules used by
  the runs); the figures were not regenerated.
- The verification record and the list of related expositions are those of 1 and 2 December 2026.
- Literature marked "from memory" was not looked up; no web search was made for the release.
- The site files that carry −1.8837, the key-results page and the Observatory were not changed.
- No release or tag was made; version 4 is available through the history of the repository only.
