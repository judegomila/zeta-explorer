# A heavy nucleus, a horizon, and the twin ladder

> **Status (3 December 2026, version 3).** Draft. A physical analogy model with exact dictionaries and numerical
> comparisons. It is not a proof of the Riemann Hypothesis, not evidence for it and not a physical derivation
> of it; the equivalences with the Riemann Hypothesis that it uses are classical. Prepared by an AI system
> (Claude) under the author's direction. No person has checked it. Refereed in part by a second AI pass
> (`REFEREE.md`), not by a person.

Author: Jude Gomila.

## What is here

| path | what |
|---|---|
| `nucleus-horizon-twin-ladder.pdf` | the paper, 145 pages, version 3 of 3 December 2026 |
| `From_Nucleus_To_Horizon.pdf` | standalone copy of Section 14 ("From one nucleus to a horizon"), 26 pages, version 3 |
| `main.tex`, `sec_*.tex`, `v2_*.tex`, `refs.tex`, `From_Nucleus_To_Horizon.tex`, `figs/` | LaTeX sources and figures |
| `scripts/` | 212 scripts, one subdirectory per section of the paper; `scripts/README.md` maps each script to its output and to the figure, table or number it produces |
| `data/` | 337 small result files written by the scripts (JSON, CSV, text, a few arrays below 2 MB) and two lists (`OMITTED_FILES.txt`, `PUBLIC_INPUTS.sha256`) |
| `REVISION_NOTES.md` | what was changed in each revision and what was not done; for the revision of 2 December 2026 it lists every changed passage, before and after |
| `REFEREE.md` | report of the internal referee pass of 1 December 2026 on Sections 15 to 17 (a second AI pass, not a person): no fatal error, nine serious and fifteen minor points, all applied |
| `ANSWERS.md` | short answers to the questions that led to Sections 15 to 18, with a correction of 2 December 2026 |

Size: 28 MB (data 16 MB, figures 4.4 MB, PDFs 5.4 MB, scripts 1.3 MB). No file is larger than 5 MB.

## What the paper is

A model in which the two-rail (twin-ladder) system built from the Riemann xi function is compared, statement
by statement, with a heavy nucleus (U-238 resonances), with a horizon, and with related systems. Every
connection carries a label: THEOREM (with reference or proof), IDENTITY (checked numerically, digits stated),
EQUIVALENT TO RH (a classical equivalence), NUMERICAL OBSERVATION, ANALOGY (with the place where it stops) or
SPECULATION. All zeta computations are at heights where the zeros are verified to be on the line, except two
blocks of A. M. Odlyzko's zeros near the 10^21-st and 10^22-nd zero, used for spacing statistics only; nothing
here tests the Riemann Hypothesis. The paper does not state in its own voice that the Riemann Hypothesis is
proved.

Section 1.5 of the paper reports the status of the Lean proof as of 24 November 2026 from the sources it cites;
Section 1.6, added in version 2, gives the record as of 1 December 2026 (not re-read against its sources for
version 3):

**Verification record (version 2, 1 December 2026).** Two Lean artefacts are to be kept apart. *(i) Alpöge's release* (L. Alpöge, with Claude; 20 November 2026; 175,187 files). The joint statement of the Lean FRO and the Mathlib Initiative of 21 November 2026 says of this release: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; the statement meant is Mathlib's `RiemannHypothesis`, and the criteria named are reproduced compilation, comparison of the statement by Comparator and by `con-leche --compare`, and acceptance of the exported proof by Lean's kernel, `con-leche`, `con-ron` and third-party checkers. The joint statement names the Riemann Hypothesis only; it was issued before `grh-lean` existed and says nothing about it. The checks of all five final theorems of that release, the three on Dirichlet L-functions included, are recorded by A. V. Sutherland (MIT; page last updated 27 November 2026) and, for compilation, axioms, kernel replay and `nanoda`, by M. O. Rubinstein (Waterloo; 21 November 2026). *(ii) `grh-lean`* (L. Sernau and colleagues at Anthropic, with Claude; after Alpöge; one commit, `72fead10`, 25 November 2026; a readable and a compact edition), the development that the present documents follow in its readable edition. Its README says: "The proof has passed machine checks only ... No mathematician has read it through, and no paper comes with it"; no maintainer has replied to any of the eight issues opened on the repository up to 30 November 2026. Independent checks of `grh-lean`: Sutherland's second page reports, for both editions and the same five theorems, compilation, the axioms `propext`, `Classical.choice`, `Quot.sound` only, kernel replay of every module, and `lake comparator --paranoid` (Lean v4.35.0) ending with "Your solution is okay!"; for the readable edition that run finished on 26 November 2026 on one machine and includes `lean4lean`, which accepted the readable export on the same day with 332 GB of memory (on a second machine with 128 GB it was stopped without a verdict). Rubinstein's second page (26 November 2026) reports `lake comparator --paranoid` on the compact edition, run without the sandbox. *Our own runs*, beside these: an offline build of commit `72fead10` (readable edition) on 26 November 2026, with the three axioms only; on 30 November 2026 (UTC) the official replay tool `leanchecker` (also in its paranoid, fresh and from-export modes), `nanoda`, `con-leche` and `con-ron` accepted both `grh-lean` (readable edition) and the package `TwinLadder`; our `lean4lean` run gave no verdict (stopped at 60 GiB of memory), and we did not run Comparator, so for `TwinLadder` neither of these two checks has been done. No human referee report on the mathematics has been published, for either artefact. Each sentence above reports what named programs accepted or what named persons state; the present document does not state in its own voice that the Riemann Hypothesis is proved. Sources (read on 30 November 2026): <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>; <https://math.mit.edu/~drew/grh/> and <https://math.mit.edu/~drew/shortgrh/>; <https://mrubinst.github.io/grh-lean-verification/> and <https://mrubinst.github.io/grh-lean-compact-check/>; <https://github.com/lsernau/grh-lean> (README and issues); our record: `papers/geometric-v2/lean/CHECKERS.md`.

## Version 3 (3 December 2026): changes since version 2

Version 2 remains available, unchanged, at the tag `papers-2026-12-01-v2` (with the correction of 2 December 2026
in the history of this repository).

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

Analysis and figure scripts that read an omitted file need it regenerated or fetched first.

## Build

`latexmk -pdf main.tex` and `latexmk -pdf From_Nucleus_To_Horizon.tex` (pdfLaTeX). The standalone file takes
its cross-reference labels from the full paper; build `main.tex` first.

## Licence

As for the rest of this repository (`LICENSES.md` at the root): text, figures and result tables under
CC BY 4.0; scripts (`*.py`, `*.sh`) under MIT. Third-party data is not included.
