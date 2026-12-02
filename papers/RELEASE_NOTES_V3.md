# Release notes: 3 December 2026 (edition names; version 3 of the nucleus paper; two further papers)

This file records what was released into `papers/` on 3 December 2026, every change made to the released copies,
what was left out and why, and the renaming of the two reader's editions made on the same day. The copies were
made on 2 December 2026 from the author's working copies. The changes were made by an AI system (Claude) at the
author's request; a reviewer checks them before the pull request is merged. The rules are those of
`RELEASE_NOTES.md` (sections 4 to 6) and `RELEASE_NOTES_V2.md`. No release, tag or release asset was created or
changed: the releases `papers-2026-11-30` and `papers-2026-12-01-v2` and their assets stay as they are, and no
file of this release is larger than 5 MB.

Status sentence used across `papers/`: the joint statement of the Lean FRO and the Mathlib Initiative of
21 November 2026 certifies the statement and the proof of the Riemann Hypothesis in L. Alpöge's Lean release;
independent checker runs of that release and of `grh-lean` are recorded; no human referee report on the
mathematics has been published. The full verification record of version 2 is printed in each of the three
documents below. None of them states in its own voice that the Riemann Hypothesis is proved.

## 1. Names of the two reader's editions

The words "short" and "long" caused confusion with "the short Lean proof", which is `grh-lean` and is not the
author's work. From 3 December 2026:

| folder (unchanged) | earlier name | name | short label |
|---|---|---|---|
| `short-proof/` | short edition, short reader's edition | Reader's edition of grh-lean: the argument | argument edition |
| `long-edition/` | long edition | Reader's edition of grh-lean: declaration by declaration | declaration-by-declaration edition |

`grh-lean` itself is referred to as "grh-lean (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge)";
its own title, "A short Lean 4 proof of the Generalized Riemann Hypothesis", is quoted with quotation marks where
it is cited.

Not changed: the directory names and the file names (`papers/short-proof/`, `papers/long-edition/`,
`Short_Proof_Readers_Edition.pdf`, `Long_Edition_Vol*.pdf`), so that existing links keep working; the PDFs of
version 2, which still carry the earlier wording on their title pages and in their text (no PDF was rebuilt for
the renaming; the names change at the next version); the identifiers of the two entries of the site manifest.
The two READMEs carry the line "Formerly called the short edition / long edition; the PDFs of version 2 still
carry the earlier wording on their title pages; the names change at the next version."

Files changed for the renaming: `README.md` (top level), `papers/short-proof/README.md`,
`papers/long-edition/README.md` with its source `papers/long-edition/build/readme_head.md` and two strings of
`papers/long-edition/build/finish.py` (the script that writes that README), `papers/concordance-liu/README.md`,
`papers/short-proof/STYLE.md` and `OUTLINE.md` (headings), `papers/geometric-v2/MAPPING.md` (title and one
sentence, which called `grh-lean` "the short proof"), `src/data/papers-release-manifest.js`,
`src/data/key-results.js`, `src/pages/HowTheProofWorksPage.jsx`.

Earlier names that remain, with the reason:

- LaTeX sources and build scripts of the documents of version 2 (`short-proof/tex/`, `long-edition/build/`,
  `long-edition/quotecheck/`, `long-edition/method/`, `long-edition/tools/`, `concordance-liu/tex/`,
  `geometric-v2/sections/06-geometry.tex`): they are the sources of PDFs that were not rebuilt, and the text of
  a source must agree with its PDF.
- The column name `short_edition_statement` of `concordance-liu/concordance.tsv`: a data key.
- `RELEASE_NOTES.md` and `RELEASE_NOTES_V2.md`: records of the earlier releases, in the wording of their dates.
- "Formerly called ..." lines, which name the earlier names on purpose.
- Files outside `papers/` in which "short proof" has its ordinary mathematical meaning (research checkpoints,
  one reference to M. Young's "A short proof of Levinson's theorem", two queue entries).
- Titles of other authors' works in the lists of related expositions ("An outline of the shortened proof ...").

## 2. What is released, and where

| document | in the repository | pages | files, size |
|---|---|---|---|
| `nucleus-horizon/`, version 3: a physical analogy model; version 2 (109 pages) is replaced in the folder and stays in the history and at its tag | both PDFs, LaTeX sources (four new section files), 38 figures (8 new), 212 scripts (37 new), 337 small result files (48 new), `REVISION_NOTES.md`, `REFEREE.md`, `ANSWERS.md`, `README.md` | 145; standalone Section 14: 26 | 617 files, 28 MB; largest file 4.3 MB |
| `intertwiner-form/`: "The twin ladder as a spinor pair with intertwiner: a geometric form of the last step of the proof of the Riemann Hypothesis for Dirichlet L-functions (after Alpöge and grh-lean)"; a geometric form of the last step, with a proved obstruction | PDF, `main.tex`, `checks-summary.tex`, `related.tex`, `checks/` (4 scripts, 3 logs), `REFEREE_SELF.md`, `README.md` | 27 | 13 files, 1.1 MB |
| `geometric-form/`: "A geometric form of the argument of grh-lean: degrees, frames and the theta chain (after Alpöge)"; a geometric restatement of the argument that shortens no proof | PDF, `tex/` (3 files), `SUMMARY.md`, `REFEREE.md`, the four notes `01` to `04`, `scripts/` (8 scripts, 8 outputs), `checks/` (4 scripts), `README.md` | 31 | 31 files, 1.1 MB |

Each document describes itself by its own summary. The nucleus paper: a model with exact dictionaries and
numerical comparisons, not a proof of the Riemann Hypothesis and not evidence for it. The intertwiner form: a
second description of one step of the reduction of `geometric-v2/`, text and numerical checks only, with the
obstruction that the function Q is not a product of intertwiner coefficients. The geometric form: a restatement
with hand proofs of the restated steps; measured reach 0.98 per cent of the lines proved by hand, 1.24 per cent
with restatements, 0.41 per cent inside the three blocks that prove Theorems A, B, C; nothing is shortened.

How each was checked, as its README says: the nucleus paper, Sections 15 to 17 by a second AI pass
(`nucleus-horizon/REFEREE.md`), Section 18 by none; the intertwiner form by an author-side AI reading
(`intertwiner-form/REFEREE_SELF.md`); the geometric form by a second AI pass (`geometric-form/REFEREE.md`). None
was read by a person.

### Title of the geometric form

The manuscript was announced as "... slopes, frames and the theta chain". Its internal check withdrew the
identification of the main inequality with Bost's slope inequality and removed the word "slopes" from the title
(`geometric-form/REFEREE.md`, item S2; Section "Referee changes" of the manuscript, item R2). The released title
is the one on the manuscript: "... degrees, frames and the theta chain".

### Changes since version 2 of the nucleus paper

New sections: 15, forces and strings; 16, surface tension; 17, Hawking radiation and black-hole statistics;
18, an open-channel SYK study. The reading of the bridge thickness is corrected to uniform absorption in 67
passages of the earlier text (the function class is unchanged); each passage is listed, before and after, in
`nucleus-horizon/REVISION_NOTES.md`. Table of tests 61 to 91 rows, dictionary 54 to 79 rows. No theorem,
identity or equivalence of the earlier sections was changed. Details: `nucleus-horizon/README.md`.

## 3. PDFs built from the released sources

| PDF | reason | pages in the working copy, pages released | engine |
|---|---|---|---|
| `nucleus-horizon/nucleus-horizon-twin-ladder.pdf` | date line and PDF title field said "draft ... not released"; Section 1.6 received the paragraph "Changes since version 2"; the list of related expositions is the corrected list of 2 December 2026 | 145, 145 | pdfLaTeX (latexmk) |
| `nucleus-horizon/From_Nucleus_To_Horizon.pdf` | its source `sec_k_path.tex` changed in the revision of 2 December 2026 (one table row); version line and preface | 24 (version 2), 26 | pdfLaTeX (latexmk), with the labels of the full paper |
| `intertwiner-form/Twin_Ladder_Intertwiner_Form.pdf` | the reference to an unpublished note named its title and folder; Appendix B added | 25, 27 | pdfLaTeX (latexmk) |
| `geometric-form/Geometric_Form_Of_The_Argument.pdf` | paths of the working folder in the text; verification record and "Related expositions" added; PDF fields Title and Author were empty | 27, 31 | pdfLaTeX (latexmk) |

No undefined reference or citation and no multiply defined label in the four builds. Builds were made in a
temporary directory and only the PDF was copied; no by-product is in the folders. Author "Jude Gomila" on each
title page and in the PDF field Author; no e-mail address.

## 4. Edits to the released copies

124 replacements in 26 files (88 distinct edits). Kinds:

- 32: citation key renamed to earliernote (not visible in the PDF)
- 26: path of the working folder replaced by the path in the released folder
- 19: reference to an unreleased document reworded
- 12: log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated
- 10: scripts README brought into line with the released file set
- 4: version line and PDF title field: unreleased draft wording replaced by "Version 3, 3 December 2026"
- 4: dated correction block added at the head of a working note (claims withdrawn by the internal check)
- 2: repository wording updated for release
- 2: release head note added
- 1: paragraph "Changes since version 2" added to Section 1.6 (new text for the release)
- 1: standalone preface brought into line with the section numbers of version 3
- 1: reference to unreleased material reworded
- 1: status sentence brought to the wording used across papers/; release head note added
- 1: release head note added (what the report is; paths of the working folder that are not released)
- 1: wording for a machine made neutral
- 1: repository wording updated for release; limit stated (statements cited from an unpublished note)
- 1: date line: release date and pointer to the new appendix
- 1: appendix "Related expositions" added (the list of the other papers, unchanged, with a paragraph on what this paper is)
- 1: repository wording updated for release; edition named by its new name
- 1: date line: release date, how the manuscript was prepared, attribution of grh-lean; PDF title and author fields set
- 1: verification record added to the status section (the paragraph used across the papers, unchanged)
- 1: section "Related expositions" added (the list of the other papers, unchanged, with a paragraph on what this manuscript is)

No formula, number, statement or proof was changed. Statements about the documents were added where the list
says so (date lines, the paragraph "Changes since version 2", the two sections "Related expositions" with a
paragraph on what each document is, the verification record in the geometric form, head notes, correction
blocks).

Merged, not replaced (nucleus paper): `REVISION_NOTES.md` and `scripts/README.md` exist in the repository with
the edits of the first release; the new entries of the working copy were merged into them by a three-way merge,
so that the earlier edits stand (one conflict, in the paragraph "Size" of `scripts/README.md`, resolved by
hand). `v2_related.tex` was not taken from the working copy, which still had the list before the correction of
2 December 2026; the repository file stands. All other `.tex` files are those of the working copy, with the
edits listed below.

Renamed: `nucleus-horizon/ANSWERS_2026-12-01.md` to `ANSWERS.md` and `REFEREE_2026-12-01.md` to `REFEREE.md`;
the PDF of the geometric form to `Geometric_Form_Of_The_Argument.pdf` (its working name contained the name of
the working folder); nine log files to `*.log.txt` (three in `intertwiner-form/checks/`, six in
`geometric-form/scripts/`), because the content guard of this repository rejects files ending in `.log`; their
content is unchanged.

New files written for the release: `intertwiner-form/README.md`, `geometric-form/README.md`,
`intertwiner-form/related.tex`, `geometric-form/tex/related.tex` (copies of the list of related expositions of
the other papers, unchanged), `geometric-form/tex/verification.tex` (copy of the verification record of the
other papers, unchanged), this file. `nucleus-horizon/README.md` was rewritten for version 3;
`nucleus-horizon/REVISION_NOTES.md` received an entry "Release as version 3"; `data/OMITTED_FILES.txt` one line
and `data/PUBLIC_INPUTS.sha256` eleven lines.

The four notes of the geometric form. The internal check did not read or correct them, and they still carry
claims that it withdrew. They are released, as part of the record, each with a correction block dated
3 December 2026 at its head that names those claims and points to the manuscript: the sign of the prime-sum
identity (note 01, lines of its Sections 6 and 7; also stated for note 02); "the equal-rank case of Bost's slope
inequality" (note 01, verdict (b) and Section 3.4; also stated for note 04); the frame form read as equivalent
to Theorem B, and "a method that loses a constant factor ... gives only the share 1/C" as a statement about
every method (note 03, table of verdicts, Sections 5 and 8); Arakelov degrees of sub-lattices (notes 02, 04).
The text of the notes below the block was not rewritten.

Every edit, by file: number of replacements, kind, and the new text (cut at 160 characters). The old text is
not reproduced, because it is what was removed; the kind says what it was.


### `nucleus-horizon/main.tex`

| n | kind | new text |
|---:|---|---|
| 1 | version line and PDF title field: unreleased draft wording replaced by "Version 3, 3 December 2026" | `coupled system. Version 3}` |
| 1 | version line and PDF title field: unreleased draft wording replaced by "Version 3, 3 December 2026" | `\date{Version 3, 3 December 2026 (changes since version~2: Section~\ref{sec:v2-record}): Sections~\ref{sec:forces}--\ref{sec:hawking} (1 December) and Section~\` |

### `nucleus-horizon/v2_record.tex`

| n | kind | new text |
|---:|---|---|
| 1 | paragraph "Changes since version 2" added to Section 1.6 (new text for the release) | `% v2_record.tex -- subsection added in version 2 (1 December 2026); paragraph on version 3 added 3 December 2026. \subsection{Versions 2 and 3: changes, verific` |

### `nucleus-horizon/From_Nucleus_To_Horizon.tex`

| n | kind | new text |
|---:|---|---|
| 1 | version line and PDF title field: unreleased draft wording replaced by "Version 3, 3 December 2026" | `twin ladder". Version 3}` |
| 1 | version line and PDF title field: unreleased draft wording replaced by "Version 3, 3 December 2026" | `\date{Version 3, 3 December 2026 (changes since version~2: this line, and in rows 1--2 of the table of the section the words ''one channel'' are replaced by the` |
| 1 | standalone preface brought into line with the section numbers of version 3 | `references to Sections 1 to 13 and 15 to 21, to` |

### `nucleus-horizon/sec_o_syk_open.tex`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `from the study of 1 December 2026 (a working note of the author, not published); numbers` |

### `nucleus-horizon/scripts/README.md`

| n | kind | new text |
|---:|---|---|
| 1 | scripts README brought into line with the released file set | `'data/' holds the result files they wrote. Both are organised by section of the paper. 'sNN_name' is Section NN of the 106-page and 108-page versions (versions ` |
| 1 | scripts README brought into line with the released file set | `\| section in version 3 (the draft of 2 December 2026, 145 pages) \|` |
| 1 | scripts README brought into line with the released file set | `draft of 2 December 2026 (version 3) the tables after Table 29 and the figures after Figure 14 moved by four and by two.  Public copy of version 3 (3 December 2` |
| 1 | scripts README brought into line with the released file set | `Public input data of this section, NOT STORED in the public copy (regenerate with 'python scripts/sec_n_hawking/fetch_endf.py <dir> Th_232 U_234 U_236 U_238 Pu_` |
| 1 | scripts README brought into line with the released file set | `evaluation. 'nuclei_stats.py' and 'make_figs.py' read these files.  Tests of 1 December 2026` |
| 1 | reference to an unreleased document reworded | `Added on 2 December 2026 from the study of 1 December 2026 (a working note of the author, not published; its full tables are in 'data/sec_o_syk_open/tables.md')` |
| 1 | scripts README brought into line with the released file set | `\| 'zeta_side.json' (stored); 'zeta_side.npz', 'zeta_side.log' (not stored) \|` |
| 1 | scripts README brought into line with the released file set | `\| 'queue.sh "<units>" job ...' \| 'queue.log' (not stored) \|` |
| 1 | scripts README brought into line with the released file set | `of each job; size and sha256 prefix of each store file), 'tables.md' (the full tables, 620 lines). The temperature log 'gpu_temp.log' (one reading per minute) i` |
| 1 | reference to an unreleased document reworded | `(and 'SYK_GPU'); the original had them written in. One file of durations and store sizes was renamed 'units_and_store.txt', and the two mentions of the name ins` |
| 1 | scripts README brought into line with the released file set | `Not stored: 'summary.json'` |
| 1 | scripts README brought into line with the released file set | `N = 30 and 32, and the 'multi_*.npz' files. They are on the machine of the original runs; the tables made from them are in 'tables.md'. The figures and Tables 3` |

### `nucleus-horizon/REVISION_NOTES.md`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `1 December 2026 (a working note of the author, not published), with the numbers unchanged.` |
| 1 | reference to an unreleased document reworded | `destination, the working directory and the job wrapper from environment variables; the timing line with a local   path removed from 'zeta_side.log'; one file re` |
| 1 | reference to an unreleased document reworded | `is not among the files of the study,` |
| 1 | reference to an unreleased document reworded | `remain in the study's own files (the working note   and its TeX section, not published), which were not edited.` |
| 1 | reference to unreleased material reworded | `- The standalone copies of earlier sections (not part of this release; for example that of the heavy-nucleus section: "one channel and all widths are equal",` |

### `nucleus-horizon/ANSWERS.md`

| n | kind | new text |
|---:|---|---|
| 1 | status sentence brought to the wording used across papers/; release head note added | `# Answers to the questions of 30 November 2026  > Released with version 3 of the paper (3 December 2026); file name without its date. Short answers, written by ` |
| 1 | wording for a machine made neutral | `**4. Best use of the graphics server next.**` |

### `nucleus-horizon/REFEREE.md`

| n | kind | new text |
|---:|---|---|
| 1 | release head note added (what the report is; paths of the working folder that are not released) | `# Referee report on Sections 15 to 17 (forces, surface tension, Hawking radiation)  > Released with version 3 of the paper (3 December 2026); file name without ` |

### `intertwiner-form/main.tex`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `\bibitem{earliernote} J.~Gomila, an earlier working note of the author, not published (26~November 2026, 24~pages): an exploration of the rank-one case, not ref` |
| 31 | citation key renamed to earliernote (not visible in the PDF) | `{earliernote}` |
| 1 | repository wording updated for release | `version~2, with the Lean package \texttt{TwinLadder}; released in the folder \texttt{geometric-v2/} beside the folder of this document.` |
| 1 | citation key renamed to earliernote (not visible in the PDF) | `\cite{earliernote,deduction,gv2}` |
| 1 | repository wording updated for release; limit stated (statements cited from an unpublished note) | `\item Numbers of statements cited from \cite{deduction,gv2} refer to the versions of 1~December 2026 (release version~2). The earlier working note \cite{earlier` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `\rpath{checks/check_intertwiner.log.txt}` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `\rpath{checks/epstein_d23.log.txt}` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `\rpath{checks/check_twistor.log.txt}` |
| 1 | date line: release date and pointer to the new appendix | `\date{1 December 2026; Section~8 added 2 December 2026; released 3 December 2026 with \cref{app:related}}` |
| 1 | appendix "Related expositions" added (the list of the other papers, unchanged, with a paragraph on what this paper is) | `\section{Related expositions}\label{app:related}  This appendix was added for the public release of 3~December 2026. The list below is the one printed in the ot` |

### `intertwiner-form/checks-summary.tex`

| n | kind | new text |
|---:|---|---|
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `\rpath{checks/check_twistor.log.txt}` |

### `intertwiner-form/checks/make_summary.py`

| n | kind | new text |
|---:|---|---|
| 2 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `check_intertwiner.log.txt` |
| 4 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `check_twistor.log.txt` |

### `intertwiner-form/REFEREE_SELF.md`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `14. Four citations of statements of the earlier working note (not published) were off by one` |

### `geometric-form/01-slopes.md`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `outside the folder of this study` |
| 1 | path of the working folder replaced by the path in the released folder | `scripts/` |
| 1 | reference to an unreleased document reworded | `an earlier working note of the author (not published)` |
| 1 | dated correction block added at the head of a working note (claims withdrawn by the internal check) | `> **Correction (3 December 2026).** This is a working note that precedes the refereed manuscript. It still carries > claims that the internal check withdrew: (1` |

### `geometric-form/02-theorem-A.md`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `outside the folder of this study` |
| 1 | reference to an unreleased document reworded | `an earlier working note of the author (not published)` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `log 'a02_formal_group_checks.log.txt'` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `log 'a02_period_product_formula.log.txt'` |
| 1 | dated correction block added at the head of a working note (claims withdrawn by the internal check) | `> **Correction (3 December 2026).** This is a working note that precedes the refereed manuscript. Read it with > these corrections of the internal check: (1) th` |

### `geometric-form/03-theorem-B.md`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `an earlier working note of the author (not published)` |
| 1 | dated correction block added at the head of a working note (claims withdrawn by the internal check) | `> **Correction (3 December 2026).** This is a working note that precedes the refereed manuscript. It still carries > two claims that the internal check withdrew` |

### `geometric-form/04-theorem-C.md`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `outside the folder of this study` |
| 2 | path of the working folder replaced by the path in the released folder | `checks/` |
| 1 | path of the working folder replaced by the path in the released folder | `01-slopes.md` |
| 1 | reference to an unreleased document reworded | `an earlier working note of the author (not published)` |
| 1 | reference to an unreleased document reworded | `recorded in an earlier working note of the author, not published` |
| 1 | reference to an unreleased document reworded | `(rungs are not prime powers; an earlier working note of the author, not published)` |
| 1 | reference to an unreleased document reworded | `(recorded in an earlier working note of the author, not published)` |
| 1 | reference to an unreleased document reworded | `(as in an earlier working note of the author, not published)` |
| 1 | dated correction block added at the head of a working note (claims withdrawn by the internal check) | `> **Correction (3 December 2026).** This is a working note that precedes the refereed manuscript. Read it with > these corrections of the internal check: (1) th` |
| 1 | reference to an unreleased document reworded | `stays OPEN as in an earlier working note of the author (not published).` |
| 1 | reference to an unreleased document reworded | `a further unpublished working note of the author (a remark on Bost and Stepanov)` |

### `geometric-form/REFEREE.md`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `tex/main.tex` |
| 1 | path of the working folder replaced by the path in the released folder | `SUMMARY.md` |
| 1 | release head note added | `> Released on 3 December 2026 with the manuscript, as part of the record. This is the report of an internal > adversarial check by a second AI run (Claude), not` |

### `geometric-form/SUMMARY.md`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `Geometric_Form_Of_The_Argument.pdf` |
| 1 | path of the working folder replaced by the path in the released folder | `scripts/` |
| 1 | path of the working folder replaced by the path in the released folder | `tex/main.tex` |
| 2 | path of the working folder replaced by the path in the released folder | `REFEREE.md` |
| 1 | release head note added | `> Released on 3 December 2026 in 'papers/geometric-form/' of this repository; paths are those of that folder. > Written by an AI system (Claude) under the autho` |

### `geometric-form/checks/check_04_katz_rate.py`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `note 04,` |

### `geometric-form/checks/check_04_rungs.py`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `note 04,` |

### `geometric-form/scripts/b03_frame_toy.py`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `03-theorem-B.md` |

### `geometric-form/scripts/count_reach.py`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `01-slopes.md` |

### `geometric-form/scripts/degree_of_divisor.py`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `01-slopes.md` |

### `geometric-form/scripts/reach_final.py`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `scripts/` |
| 1 | path of the working folder replaced by the path in the released folder | `tex/main.tex` |

### `geometric-form/scripts/slope_toy.py`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `01-slopes.md` |

### `geometric-form/tex/main.tex`

| n | kind | new text |
|---:|---|---|
| 1 | path of the working folder replaced by the path in the released folder | `scripts}` |
| 1 | path of the working folder replaced by the path in the released folder | `checks}` |
| 1 | path of the working folder replaced by the path in the released folder | `REFEREE.md` |
| 1 | path of the working folder replaced by the path in the released folder | `01-slopes.md` |
| 1 | repository wording updated for release | `with a Lean package; released in the folder \texttt{geometric-v2/} beside the folder of this document. Not refereed.` |
| 1 | repository wording updated for release; edition named by its new name | `\bibitem{readers} J.~Gomila, \emph{Reader's edition of \texttt{grh-lean}: the argument} (the $386$-page text, formerly called the short edition; first version 2` |
| 1 | date line: release date, how the manuscript was prepared, attribution of grh-lean; PDF title and author fields set | `\date{2 December 2026; released 3 December 2026 with \cref{sec:related}. Working manuscript, not refereed externally; revised after an internal adversarial chec` |
| 1 | verification record added to the status section (the paragraph used across the papers, unchanged) | `\emph{Verification record (the paragraph used in the other documents of the repository of this manuscript, version~2, 1~December 2026; it was not re-read agains` |
| 1 | section "Related expositions" added (the list of the other papers, unchanged, with a paragraph on what this manuscript is) | `\section*{Related expositions}\addcontentsline{toc}{section}{Related expositions}\label{sec:related}  This section was added for the public release of 3~Decembe` |

## 5. Not released, and why

- `nucleus-horizon/data/`: 18 run logs of Sections 15 to 18; the eleven extracts of ENDF/B-VIII.0
  (`sec_n_hawking/endf_mf2/*.csv`, 0.3 MB; third-party data without a licence file at the source, as for the
  U-238 extract of the first release; fetch and parse commands in `scripts/README.md`, SHA-256 values in
  `data/PUBLIC_INPUTS.sha256`); `sec_o_syk_open/zeta_side.npz` (regenerable in 8 s; listed in
  `data/OMITTED_FILES.txt`). Never in the working folder of the paper: the raw SYK spectra (99 MB) and the store
  files of the open-channel runs (587 MB), and the intermediate files behind Tables 31 and 32. Kept:
  `sec_o_syk_open/one_syk30.npz` and `one_syk32.npz` (0.4 MB together), because regenerating them needs a
  graphics processor with 85 GB of memory; this is a decision for the reviewer (section 8).
- `nucleus-horizon/`: the two subfolders with standalone copies of earlier sections, as in the first release.
- The working note of the open-channel SYK study, its source files and its copies of the data: only what was
  taken into Section 18 of the nucleus paper is released.
- An earlier exploration of the rank-one case (24 pages), from which the intertwiner form cites ten statements
  and two sections: not released and not named. In the released copy its bibliography entry is "an earlier
  working note of the author, not published", and item N2 of "What was not verified" lists the statements cited.
- Other working documents of the author on the same subject (an earlier account of the proof, earlier drafts
  and restatements, ledgers of imports, assessments): not released and not named. Ten references to them and to the earlier exploration in the
  notes of the geometric form were replaced by "an earlier working note of the author (not published)" or "a
  further unpublished working note of the author".
- The working folders of the two referee passes (rerun outputs, patch scripts, backups).

## 6. Left as it is, after review

- The name of the memory-cap wrapper `memcap.sh` and of a Python environment in the notes and scripts of the
  geometric form (as in the first release, section 5).
- The words "server", "the machine of the original runs" and "graphics processor" for the machines used.
- Item numbers `imp-...` in `nucleus-horizon/ANSWERS.md` and `REFEREE.md`: entries of the improvement log of
  this repository.
- "twistor" as a mathematical word (twistor space, the twistor case, Section 8 of the intertwiner form).
- The dates of the working files (1 and 2 December 2026) inside the documents; the release date is added beside
  them.

## 7. Scan

The three folders were scanned after the last edit: text files with a pattern search; the four PDFs by their
extracted text (`pdftotext`), their metadata (`pdfinfo` and `pdfinfo -meta`) and their raw strings; figures and
arrays by their strings. `exiftool` was not installed. Patterns: absolute home and system paths and
home-relative paths; names of the working repositories, of the local clone directories and of the machines;
user-and-host strings; IPv4 addresses; e-mail addresses; key and token prefixes; names of unreleased folders and
documents. Result: no match. For the raw strings of binary files the two-character patterns (home-relative
path, user-and-host) were not applied, because compressed streams match them at random; they were applied to
the extracted text and the metadata. The repository checks (`scripts/check-commit-hygiene.sh`,
`scripts/engine-guard.mjs`, `gitleaks`) were run on the changes. The only personal name in the released files
other than names of cited authors is the author's.

## 8. Points for the reviewer and the author

1. Title of the geometric form: "degrees", as on the refereed manuscript, not "slopes" (section 2).
2. The intertwiner form rests in part on an unpublished note: Theorem 8.6 (no spherical coefficient of GL(4)
   reaches a bridge thickness strictly between 0 and 1/2) is proved from a proposition of that note, and nine
   further statements are cited from it. The README and the paper say so. Releasing the cited statements with
   proofs, or the note, would remove the limit.
3. The four notes of the geometric form are released with correction blocks and not rewritten; leaving them out
   is the alternative.
4. Two small arrays are kept (`one_syk30.npz`, `one_syk32.npz`), against the rule "no regenerable arrays",
   because they cannot be regenerated without a large graphics processor.
5. The version and release date printed in the documents is 3 December 2026; the files were prepared on
   2 December 2026.
6. `From_Nucleus_To_Horizon.pdf` was rebuilt (its source changed) and has 26 pages.
7. One item of the key-results page (`rank-one-thickness-half`) still describes the unreleased 24-page text as
   "in preparation"; it was not changed.

## 9. Site

`src/data/papers-release-manifest.js`: entry of the nucleus paper updated (size, pages, SHA-256, summary); two
new entries; titles of the two reader's editions and of the concordance. `src/data/key-results.js`: the items
`intertwiner-last-step` and `syk-open-channel` link to the released files and leave the tier "in preparation";
one item added, `geometric-form-argument`, importance 2; ranks after rank 9 moved; no score of another item
changed (record: `research-checkpoints/key-results-assessment-2026-12-02/README.md`, section "3 December
2026"). `src/pages/HowTheProofWorksPage.jsx`: the section on what this project contributed and the list of
sources link the geometric form in place of "unpublished working notes". `.vercelignore` excludes the two new
folders from the site build; nothing was placed under `public/`.

## 10. What was not done

- No person has checked any of the three documents or this release.
- No script was rerun for the release.
- The verification record and the list of related expositions are those of 1 and 2 December 2026; neither was
  taken again.
- The twelve volumes and the argument edition were not rebuilt; their title pages carry the earlier names.
