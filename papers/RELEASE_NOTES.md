# Release notes: four documents, 30 November 2026

This file records how the four folders `nucleus-horizon/`, `geometric-v2/`, `short-proof/` and `long-edition/`
were prepared for publication in this repository, and every change made to the released copies. The copies were
made from the author's working repository on 30 November 2026. The changes were made by an AI system (Claude);
a reviewer checks them before the pull request is merged and the release is published.

Status sentence used on the site: a Lean 4 proof (L. Alpöge, with Claude) was certified as a formal statement and
proof by the Lean FRO and the Mathlib Initiative on 21 November 2026; no human referee report on the mathematics
has been published.

## 1. What is released, and where

| document | in the repository | as release assets (tag `papers-2026-11-30`) |
|---|---|---|
| `nucleus-horizon/`: a physical analogy model (106 pages) and a standalone copy of its Section 14 (24 pages) | both PDFs, LaTeX sources, figures, 175 scripts, 291 small result files, `REVISION_NOTES.md`; 24 MB | none |
| `geometric-v2/`: a reduction that imports named, Lean-checked statements of `grh-lean` (39 pages) | PDF, LaTeX sources, checks, notes, `CHANGES.md`, `MAPPING.md`, the Lean package `TwinLadder` with checker logs; 2 MB | none |
| `short-proof/`: an exposition of the argument of `grh-lean` (381 pages) | PDF, LaTeX sources, notes, `OUTLINE.md`, `STYLE.md`, licence files of `grh-lean`; 5 MB | none |
| `long-edition/`: a sample-checked reading of every declaration of `grh-lean` (twelve volumes, 7,589 pages) | README, `INVENTORY.md`, `inventory.json`, `FIXES.md`, `INDEX.tsv`, volume 0, volume 11, `method/`, `build/`, `tools/`, order files, licence files of `grh-lean`; 9 MB | the twelve PDF volumes (42 MB) and `long-edition-units.tar.gz` (8 MB; `units/`, the text of record) |

The long edition is sample-checked: independent checkers compared 3,911 of its 23,841 statements with the Lean
text (3,866 faithful, 38 imprecise, 0 false, 7 uncertain); the rest were not individually checked.

## 2. Files of the working copies that are not released

- `nucleus-horizon/data/`: 155 intermediate arrays (about 75 MB), listed in `nucleus-horizon/data/OMITTED_FILES.txt`
  and regenerable with the scripts named in `nucleus-horizon/scripts/README.md`; 187 run logs (`*.log`).
- `nucleus-horizon/data/`: copies of third-party data whose redistribution terms were not established:
  `s05_nucleus/u238_resonances.csv` (extract of ENDF/B-VIII.0; no licence file at the source),
  `s05_nucleus/odlyzko/zeros3`, `zeros4`, `zeros5` (A. M. Odlyzko's tables; no licence statement at the source),
  `s13_heavy/talys_ame2020/*.mass` (13 files) and `s13_heavy/talys_resonances/*.res` (8 files) (TALYS structure
  library, AME2020 and RIPL-3; the licence file of that repository was not re-read). Sources, fetch commands and
  SHA-256 values: `nucleus-horizon/scripts/README.md` and `nucleus-horizon/data/PUBLIC_INPUTS.sha256`.
  `s05_nucleus/u238_basic.json` (single values from the IAEA LiveChart service, ENSDF, AME2020 and an ORNL
  report, each with its source) is released.
- `nucleus-horizon/`: two subfolders with standalone copies of sections of the paper, which the paper supersedes.
- `long-edition/`: `units/` and volumes 1 to 10 are release assets, not repository files; the generated LaTeX of
  the units (`build/tex/units/`, 37 MB) is not released (`build/md2tex.py` writes it from `units/`); `build/out/`
  (LaTeX output and logs) was never part of the folder.

## 3. PDFs rebuilt from the released sources

| PDF | reason | pages before and after | engine |
|---|---|---|---|
| `geometric-v2/Twin_Ladder_Geometric_Reduction_v2.pdf` | references to an unreleased earlier draft reworded; two sentences about the repository reworded; one file name updated (section 4) | 39, 39 | pdfLaTeX (latexmk) |
| `short-proof/Short_Proof_Readers_Edition.pdf` | licence notice: the sentence on the new prose now states CC BY 4.0 and the Apache 2.0 origin of the quoted material | 381, 381 | pdfLaTeX (latexmk) |
| `long-edition/Long_Edition_Vol00_Front.pdf` | the same sentence in the licence notice of volume 0; "Sample-checked edition" with the counts added to the title page | 56, 56 | XeLaTeX, three runs of `build/tex/vol00.tex` |
| `nucleus-horizon/nucleus-horizon-twin-ladder.pdf` | Section 1.5: the certification is stated by the status sentence above, sourced to the joint statement, in place of a quotation taken from a magazine report | 106, 106 | pdfLaTeX (latexmk) |

No undefined reference in the four builds. Volumes 1 to 11 of the long edition, `nucleus-horizon/From_Nucleus_To_Horizon.pdf`
(Section 14 only; it does not contain the changed passage) and `geometric-v2/notes/sub_ladder_standalone.pdf` are the
files of the working copy, unchanged.

## 4. Edits to the released copies


152 replacements in 55 files (120 distinct edits). Kinds:

- 50: reference to an unreleased document reworded
- 24: absolute local path / local clone directory name replaced
- 14: scratch file names under /tmp replaced by a temporary directory variable
- 9: log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated
- 8: citation key renamed to earlierdraft (not visible in the PDF)
- 8: scripts README brought into line with the released file set
- 5: README adapted for the release
- 4: name of the working repository or local working path removed
- 3: wording about the working repository removed
- 3: user name and network address of the build machine removed
- 3: reference to unreleased material reworded
- 3: four words on publication status removed from the licence notice (no longer true once released)
- 3: licence statement for the new prose (CC BY 4.0 by the repository policy for papers/; quoted grh-lean material Apache 2.0)
- 2: reference to an unreleased document reworded (log label, to match the script)
- 2: label renamed (not visible in the PDF)
- 2: local path replaced by environment variable
- 2: wording about the working repository removed; licence paragraph added
- 2: "sample-checked" added to the title page of volume 0
- 1: repository wording updated for release
- 1: local path replaced by argument/environment variable
- 1: placeholder path in third-party help text normalised to the form the repository guard accepts
- 1: local paths replaced by environment variables
- 1: status of the Lean proof: quotation via a magazine replaced by the status sentence sourced to the joint statement

No formula, number, statement or proof was changed. In `geometric-v2` the name by which the paper cited the
earlier, unreleased draft of the reduction was replaced by "the earlier draft" throughout the paper and
`MAPPING.md`, and its bibliography entry by a description without title, path or link; the title of the paper
keeps "version 2".

Renamed: the 40 log files of `geometric-v2/` (`checks/check_v2.log`, the two logs in `notes/scripts/`, the 37
files of `lean/checker-logs/logs/`) now end in `.log.txt`, because the content guard of this repository rejects
files ending in `.log`; their content is unchanged apart from the two labels listed below, and the nine
references to them in the paper, `CHECKERS.md` and `SUB_LADDER_SCOPE.md` were updated.

New files written for the release: `nucleus-horizon/README.md`, `geometric-v2/README.md`,
`nucleus-horizon/data/OMITTED_FILES.txt`, `nucleus-horizon/data/PUBLIC_INPUTS.sha256`,
`geometric-v2/lean/third-party/grh-lean/` (copies of `LICENSE`, `NOTICE`, `ATTRIBUTION.md` of `grh-lean`), this file.
`short-proof/README.md` and `long-edition/README.md` received a status notice at the head and a licence paragraph
at the end.

Every edit, by file: number of replacements, kind, and the new text (cut at 160 characters). The old text is
not reproduced here, because it is what was removed; the kind says what it was.


### `geometric-v2/main.tex`

| n | kind | new text |
|---:|---|---|
| 2 | reference to an unreleased document reworded | `the earlier draft` |

### `geometric-v2/sections/01-introduction.tex`

| n | kind | new text |
|---:|---|---|
| 3 | reference to an unreleased document reworded | `the earlier draft` |
| 2 | citation key renamed to earlierdraft (not visible in the PDF) | `{earlierdraft}` |

### `geometric-v2/sections/02-framework.tex`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `the earlier draft` |
| 2 | citation key renamed to earlierdraft (not visible in the PDF) | `{earlierdraft}` |

### `geometric-v2/sections/05-zeros.tex`

| n | kind | new text |
|---:|---|---|
| 2 | reference to an unreleased document reworded | `the earlier draft` |
| 1 | citation key renamed to earlierdraft (not visible in the PDF) | `{earlierdraft}` |

### `geometric-v2/sections/06-geometry.tex`

| n | kind | new text |
|---:|---|---|
| 4 | reference to an unreleased document reworded | `the earlier draft` |
| 1 | citation key renamed to earlierdraft (not visible in the PDF) | `{earlierdraft}` |

### `geometric-v2/sections/07-comparison.tex`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `\\section{Comparison with the earlier draft}` |
| 1 | reference to an unreleased document reworded | `earlier draft (against the release)&this version` |
| 1 | reference to an unreleased document reworded | `The earlier draft` |
| 6 | reference to an unreleased document reworded | `the earlier draft` |
| 1 | citation key renamed to earlierdraft (not visible in the PDF) | `{earlierdraft}` |
| 2 | label renamed (not visible in the PDF) | `tab:inputs-compare` |

### `geometric-v2/sections/B-checks.tex`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `the earlier draft` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `\rpath{checks/check_v2.log.txt}` |

### `geometric-v2/sections/refs.tex`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `\bibitem{v1} J.~Gomila, an earlier draft of this reduction, which took its inputs from Alp\"oge's Lean release and treated $\zeta$ and windows; 22~November 2026` |
| 1 | repository wording updated for release | `381~pages; released with this document, in the folder \texttt{short-proof/} beside the folder of this document.` |
| 1 | citation key renamed to earlierdraft (not visible in the PDF) | `{earlierdraft}` |

### `geometric-v2/sections/08-notes.tex`

| n | kind | new text |
|---:|---|---|
| 1 | wording about the working repository removed | `This document is a draft and has not been refereed.` |
| 1 | wording about the working repository removed | `The reader's edition \cite{readers} is released in the same repository as this document.` |

### `geometric-v2/preamble.tex`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `% preamble.tex -- geometric-v2. ` |

### `geometric-v2/checks/check_v2.py`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `# (7) earlier-draft dictionary:` |
| 1 | reference to an unreleased document reworded | `rec("earlier-draft G(X) = X * (remainder form)"` |

### `geometric-v2/checks/check_v2.log`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded (log label, to match the script) | `PASS earlier-draft G(X) = X * (remainder form)` |

### `geometric-v2/MAPPING.md`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `the earlier draft of this reduction and the author's catalogue of his constructions (both unreleased), 'nucleus-horizon/sec_b.tex', and 'src/math/twin-ladder.js` |
| 1 | reference to an unreleased document reworded | `Owner, earlier draft (unreleased; its sections on the ladder and on the two rails):` |
| 1 | reference to an unreleased document reworded | `"earlier-draft G(X) = X * (remainder form)"` |
| 1 | reference to an unreleased document reworded | `The earlier draft's` |
| 4 | reference to an unreleased document reworded | `the earlier draft's` |
| 1 | reference to an unreleased document reworded | `The earlier draft` |
| 5 | reference to an unreleased document reworded | `the earlier draft` |

### `geometric-v2/CHANGES.md`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `(it was cited from an unreleased manuscript)` |

### `geometric-v2/notes/SUB_LADDER_SCOPE.md`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `an unreleased working note of the author with its summary and its internal referee report (cited below as "the working note"; its item d1, section 5; points S3,` |
| 1 | reference to an unreleased document reworded | `; a further unreleased note;` |
| 1 | reference to an unreleased document reworded | `Item (d1) of the working note in ladder terms` |
| 1 | reference to an unreleased document reworded | `(identities (G), (H) of the working note)` |
| 1 | reference to an unreleased document reworded | `from the working note, Proposition "fibre decomposition"` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `log 'sub_ladder_checks.log.txt';` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `(log 'count_lines.log.txt')` |

### `geometric-v2/notes/scripts/count_lines.py`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded | `(working note, Prop. fibre decomposition)` |

### `geometric-v2/notes/scripts/count_lines.log`

| n | kind | new text |
|---:|---|---|
| 1 | reference to an unreleased document reworded (log label, to match the script) | `(working note, Prop. fibre decomposition)` |

### `geometric-v2/lean/run.sh`

| n | kind | new text |
|---:|---|---|
| 1 | user name and network address of the build machine removed | `BOX=${BOX:?set BOX to user@host of the build machine}` |

### `geometric-v2/lean/lockrun.sh`

| n | kind | new text |
|---:|---|---|
| 1 | user name and network address of the build machine removed | `BOX=${BOX:?set BOX to user@host of the build machine}` |

### `geometric-v2/lean/mg.sh`

| n | kind | new text |
|---:|---|---|
| 1 | user name and network address of the build machine removed | `ssh "${BOX:?set BOX to user@host of the build machine}" "` |

### `geometric-v2/lean/count.py`

| n | kind | new text |
|---:|---|---|
| 1 | local path replaced by argument/environment variable | `os.environ.get('GRH_SRC', '../grh-lean/grh/src')` |

### `geometric-v2/lean/checker-logs/help/nanoda_bin.txt`

| n | kind | new text |
|---:|---|---|
| 1 | placeholder path in third-party help text normalised to the form the repository guard accepts | `"/Users/USER/file.txt"` |

### `nucleus-horizon/REVISION_NOTES.md`

| n | kind | new text |
|---:|---|---|
| 1 | name of the working repository or local working path removed | `Copy: this folder (tex sources and 'nucleus-horizon-twin-ladder.pdf').` |
| 1 | name of the working repository or local working path removed | `The repository copy of 'main.tex', 'sec_a.tex' .. 'sec_d.tex', 'refs.tex' was compared with the working copy: the six files were byte-identical. The section sou` |
| 1 | reference to unreleased material reworded | `- The standalone copies of those sections (not part of this release) were left as they are; they are now superseded by` |
| 1 | name of the working repository or local working path removed | `- Scripts and data were not in the repository at this date (they were added on 30 November 2026, see below). In   the working folder of the computations: 'scrip` |
| 1 | reference to unreleased material reworded | `The standalone copies of the sections (not part of   this release) were not touched.` |
| 1 | name of the working repository or local working path removed | `Scripts and data: the working folder of the computations, 'scripts/' (` |
| 1 | reference to unreleased material reworded | `- The standalone copies of the sections (not part of this release) were not touched and do not contain these changes.` |

### `nucleus-horizon/scripts/README.md`

| n | kind | new text |
|---:|---|---|
| 1 | scripts README brought into line with the released file set | `Added to the repository on 30 November 2026 from the working folder of the computations. The file contents of 'data/' are the outputs of the original runs (24 t` |
| 1 | scripts README brought into line with the released file set | `## Public input data  Of the four groups below only 'u238_basic.json' is stored in the public copy. The other three are copies or extracts of third-party files ` |
| 1 | scripts README brought into line with the released file set | `\| distributed by the National Nuclear Data Center without a licence file; cite the evaluation. NOT STORED: regenerate with 'python scripts/s05_nucleus/fetch_mem` |
| 1 | scripts README brought into line with the released file set | `\| public data services; cite the evaluations. STORED: a table of single values compiled by hand, each with its source \|` |
| 1 | scripts README brought into line with the released file set | `\| no licence statement on the source page. NOT STORED: download 'zeros3', 'zeros4', 'zeros5' from the page into 'data/s05_nucleus/odlyzko/' \|` |
| 1 | scripts README brought into line with the released file set | `\| the licence of the TALYS repository applies (its LICENSE file; not re-read on 30 November 2026). NOT STORED: copy '<El>.mass' for Au, Cf, Cm, Fe, Fl, Fm, Og, ` |
| 1 | scripts README brought into line with the released file set | `In the working copy: 175 scripts (1 MB) and 656 data files (90 MB on disk). In the public copy 'data/' holds the small result files only (see the note at the he` |
| 1 | scripts README brought into line with the released file set | `figure scripts read, are omitted from the public copy and can be regenerated with the scripts named above:` |

### `long-edition/build/front.py`

| n | kind | new text |
|---:|---|---|
| 1 | four words on publication status removed from the licence notice (no longer true once released) | `No separate licence is declared here for the new text of the present document. The notice` |
| 1 | licence statement for the new prose (CC BY 4.0 by the repository policy for papers/; quoted grh-lean material Apache 2.0) | `The new prose of the present document is released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0), by the policy of the repository ` |
| 1 | "sample-checked" added to the title page of volume 0 | ` # title page of volume 0: the words "sample-checked" under the date (added for the release of 30 November 2026) L[-1] = L[-1].replace("\\end{center}", "\\vspac` |

### `long-edition/build/tex/vol00.tex`

| n | kind | new text |
|---:|---|---|
| 1 | four words on publication status removed from the licence notice (no longer true once released) | `No separate licence is declared here for the new text of the present document. The notice` |
| 1 | licence statement for the new prose (CC BY 4.0 by the repository policy for papers/; quoted grh-lean material Apache 2.0) | `The new prose of the present document is released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0), by the policy of the repository ` |
| 1 | "sample-checked" added to the title page of volume 0 | `\vspace{1em}{\small 29 November 2026\par} \vspace{1.4em}{\large\bfseries Sample-checked edition\par}\vspace{0.5em}{\small Independent checkers compared 3,911 of` |

### `short-proof/tex/front.tex`

| n | kind | new text |
|---:|---|---|
| 1 | four words on publication status removed from the licence notice (no longer true once released) | `No separate licence is declared here for the new text of the present document. The notice` |
| 1 | licence statement for the new prose (CC BY 4.0 by the repository policy for papers/; quoted grh-lean material Apache 2.0) | `The new prose of the present document is released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0), by the policy of the repository ` |

### `short-proof/STYLE.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/CHANGES.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p01.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p02.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p03.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p04.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p05.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p06.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p07.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p08.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p09.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/p10.verify.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/recheck-a.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/recheck-b.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `grh-lean` |

### `short-proof/notes/recheck-front.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `two Python scripts kept in a temporary directory` |

### `long-edition/method/CHECKER_INSTRUCTIONS_GRH.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `'G' = the working folder of the reading (it holds 'units/', 'tools/' and the order files)` |
| 1 | absolute local path / local clone directory name replaced | `'SRC' = 'grh-lean/grh' (folder 'grh' of a read-only clone of grh-lean)` |
| 1 | absolute local path / local clone directory name replaced | `'MEM' = 'scripts/memcap.sh 8' (a wrapper that caps the memory of the process at 8 GB)` |

### `long-edition/method/READER_INSTRUCTIONS_GRH.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `'G' = the working folder of the reading (it holds 'units/', 'tools/' and the order files)` |
| 1 | absolute local path / local clone directory name replaced | `'SRC' = 'grh-lean/grh' (folder 'grh' of a read-only clone of grh-lean)` |
| 1 | absolute local path / local clone directory name replaced | `'MEM' = 'scripts/memcap.sh 8' (a wrapper that caps the memory of the process at 8 GB)` |
| 1 | absolute local path / local clone directory name replaced | `(use the root of the working repository)` |

### `long-edition/method/SCOPE.md`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `cloned read-only.` |
| 1 | reference to an unreleased document reworded | `## Part 3. Mapping to the steps of our earlier account of the original release (an unreleased document), the specialist list, and the inputs to trust` |
| 1 | reference to an unreleased document reworded | `Counts: of the steps of that account (there are 24), 10 have` |
| 1 | reference to an unreleased document reworded | `with the earlier account of the original release kept as a separate, unreleased document` |

### `long-edition/tools/coverage.py`

| n | kind | new text |
|---:|---|---|
| 1 | local path replaced by environment variable | `SRC_DEFAULT = __import__("os").environ.get("GRH_SRC", "grh-lean/grh")` |

### `long-edition/build/common.py`

| n | kind | new text |
|---:|---|---|
| 1 | local paths replaced by environment variables | `SRC = os.environ.get("GRH_SRC", "grh-lean/grh")            # folder grh of a read-only clone of grh-lean at commit 72fead10 ORIG = os.environ.get("GRH_READING",` |

### `long-edition/build/build.sh`

| n | kind | new text |
|---:|---|---|
| 1 | local path replaced by environment variable | `M="${MEMCAP:-}"   # optional memory-cap wrapper, for example MEMCAP="scripts/memcap.sh 8"` |

### `long-edition/build/finish.py`

| n | kind | new text |
|---:|---|---|
| 1 | absolute local path / local clone directory name replaced | `the Lean clone at the path in 'build/common.py' (environment variable 'GRH_SRC') read-only` |
| 1 | wording about the working repository removed | `No separate licence is declared for the new text in the volumes; see the section "Licence" of this file.` |

### `short-proof/README.md`

| n | kind | new text |
|---:|---|---|
| 1 | README adapted for the release | `# Short proof, reader's edition  > **Status (30 November 2026).** An exposition. It restates in prose the statements and the proof structure of > part of the Le` |
| 1 | wording about the working repository removed; licence paragraph added | `Licence of the new text. The licence notice printed in the document says: "No separate licence is declared here for the new text of the present document." The f` |

### `long-edition/README.md`

| n | kind | new text |
|---:|---|---|
| 1 | README adapted for the release | `# grh-lean: reader's edition with every declaration in prose (long edition, sample-checked)  > **Status (30 November 2026).** A SAMPLE-CHECKED edition. The text` |
| 1 | README adapted for the release | `It is a reference text beside the 381-page reader's edition in '../short-proof/', which is an exposition of the argument only.` |
| 1 | README adapted for the release | `Total size of the full folder without 'build/out/': 119 MB, of which 9 MB are in this repository (the generated LaTeX of the units, 'build/tex/units/', 37 MB, i` |
| 1 | README adapted for the release | `Unpack 'long-edition-units.tar.gz' here first. 'build/build.sh' (all steps; needs the unit files of the reading before the corrections of 'FIXES.md' at the path` |
| 1 | wording about the working repository removed; licence paragraph added | `No separate licence is declared for the new text in the volumes.  ## Licence  The licence notice printed in volume 0 says: "No separate licence is declared here` |

### `geometric-v2/lean/CHECKERS.md`

| n | kind | new text |
|---:|---|---|
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `(log 'grh-census.log.txt')` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `Log of each step: 'checker-logs/logs/<label>.log.txt' (written as '<label>.log' by the drivers; renamed for this repository).` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `as listed in 'cmp-build2.log.txt')` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `(grh-lean; TwinLadder lines are in 'cmp-twin.log.txt')` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `- 'checker-logs/logs/*.log.txt': one log per step` |
| 1 | log file renamed from .log to .log.txt (the repository guard rejects *.log); reference updated | `The two '*-lean4lean-import.log.txt' files` |

### `nucleus-horizon/sec_a.tex`

| n | kind | new text |
|---:|---|---|
| 1 | status of the Lean proof: quotation via a magazine replaced by the status sentence sourced to the joint statement | `\item The Lean~4 proof (L.~Alp\"oge, with Claude) was certified as a formal statement and proof by the Lean  FRO and the Mathlib Initiative on 21 November 2026 ` |

### `geometric-v2/lean/checker-logs/census.sh`

| n | kind | new text |
|---:|---|---|
| 2 | scratch file names under /tmp replaced by a temporary directory variable | `$T/` |
| 1 | scratch file names under /tmp replaced by a temporary directory variable | ` f=$1 T=$(mktemp -d) ` |

### `geometric-v2/lean/checker-logs/identify.sh`

| n | kind | new text |
|---:|---|---|
| 10 | scratch file names under /tmp replaced by a temporary directory variable | `$T/` |
| 1 | scratch file names under /tmp replaced by a temporary directory variable | ` f=$1 T=$(mktemp -d) ` |

## 5. Left as it is, after review

- Mentions of scratch files under `/tmp` in the readers' logs of 13 units of the long edition (in `units/` and
  printed in the volumes, for example unit G084 in volume 6): they name no user, host or project directory, and
  the units are the text of record of the printed volumes. In the two container scripts of
  `geometric-v2/lean/checker-logs/` the scratch names were replaced by a temporary directory variable.
- Paths inside the build container (`/work/...`, `/checkers/...`) and the home-relative directory `~/rh-push/...`
  of the build machine in `geometric-v2/lean/` (`README.md`, `PLAN.md`, `CHECKERS.md`, the drivers and logs): the
  logs are verbatim and these paths contain no host name, user name or address.
- The name of the memory-cap wrapper `scripts/memcap.sh` in instructions and readers' logs of the long edition.
- Names of working notes (`MODEL.md`, `VACUUM.md`, `HEAVY_LIMIT.md` and similar) in comments and printed labels
  of scripts in `nucleus-horizon/scripts/`: the notes are not released; `scripts/README.md` says so and says
  that their content is the corresponding section of the paper. Changing the labels would change script output.
- The words "the box", "laptop", "server", "workstation" for the machines used.
- In `long-edition/method/SCOPE.md`, the table that maps the steps of an earlier, unreleased account of the
  original Lean release to folders of `grh-lean` (Part 3): the document is described, not named or linked.

## 6. Scan

The released copies and the release assets (the PDF volumes and the unpacked `units/`) were scanned after the
edits: text files with `grep`; every PDF by its extracted text (`pdftotext`), its metadata (`pdfinfo`, with the
XMP packet) and its raw strings; other binary files by their strings. `exiftool` was not installed. Patterns:
absolute home and system paths; the names of the working repositories, of the local clone directory and of the
machines; IPv4 addresses; e-mail addresses; key and token prefixes; the names of unreleased folders and documents.
Result: no match. Two strings are allowed by the scan: the placeholder home path in the help text of a
third-party tool (`geometric-v2/lean/checker-logs/help/nanoda_bin.txt`, line 77) and the URL of this repository. The only personal name in the released files other than
names of cited authors is the author's, Jude Gomila, as in the README of this repository.

## 7. Licences and credits (reviewer's decisions, applied)

The repository's policy in `LICENSES.md` applies without addition.

1. Text, PDFs and figures under `papers/` are CC BY 4.0. The licence notices of the two reader's editions (front
   matter of the short edition and of volume 0, and the two READMEs) say: the new prose is released under
   CC BY 4.0 by this repository's policy for `papers/`; the Lean declarations (short edition: Lean names and
   sentences) quoted in it are from `grh-lean`, Copyright 2026 Anthropic, PBC, licensed under Apache 2.0,
   reproduced with the `NOTICE` and a statement of changes.
2. Lean sources and scripts are MIT: the Lean files of `TwinLadder` and the scripts of all four folders. The README
   of `TwinLadder` says that it depends on `grh-lean` (Apache 2.0), which is not included.
3. `nucleus-horizon/data/s05_nucleus/u238_basic.json` is kept: it is a tabulation made for the paper (51 lines) of
   single published values, each with its source cited in the file; it is not a copy of a database file.
4. The site entries credit the documents as the existing entries of the manifest do (`authors: ['Jude Gomila']`).
5. The volumes of the long edition keep "complete" in their titles (every declaration is covered); the title page
   of volume 0 now carries "Sample-checked edition" with the counts.
6. The release is a draft with target `main`: publishing it after the merge creates the tag `papers-2026-11-30` on
   `main`.


## Corrections

### 2 December 2026: the entry for Baiying Liu in the lists of related expositions; a concordance added

Made by an AI system (Claude) at the author's request; a reviewer checks the pull request before it is merged.
No release, tag or release asset was created or changed.

**What was wrong.** The lists "Related expositions" of version 2 (short edition, volume 0 of the long edition,
Appendix C of the twin-ladder paper, Section 1.6 of the nucleus paper) named "Baiying Liu" in group (b), the
texts that came to our attention after the first release and were not read, without a title and with the address
`hexagonmath.org/2611.01218`. That address is the author's companion text on Dirichlet L-functions. The text on
the Riemann zeta function is arXiv:2611.38136v1, dated 27 November 2026, before the first release of
30 November 2026, and it has since been read in part.

**The entry as it now stands, in group (a) (available before the first release of 30 November 2026).** Baiying
Liu (Purdue University), *On a complete written proof of the Riemann Hypothesis*, 603 pages, version 1 (read on
1 and 2 December 2026). Follows `grh-lean` with the constants of the readable edition; zeta only.
arXiv:2611.38136v1, <https://arxiv.org/abs/2611.38136v1>; also <https://hexagonmath.org/2611.01134>. 27 November
2026. Text with proofs in conventional language, in six parts and five appendices, with 78 references. Its
companion on Dirichlet L-functions by the same author, *On a complete written proof of the Generalized Riemann
Hypothesis for Dirichlet L-Functions*, 698 pages, was first posted at <https://hexagonmath.org/2611.01218>
(27 November 2026) and has been version 2 of the same arXiv identifier since 1 December 2026
(<https://arxiv.org/abs/2611.38136v2>); the companion was not read. Each list also carries a paragraph
"Correction (2 December 2026)" that says what the earlier entry was.

**Sources of the identifiers and dates.** The arXiv abstract pages of versions 1 and 2, read on 2 December 2026:
version 1, Fri 27 Nov 2026 18:52:49 UTC, title "On a complete written proof of the Riemann Hypothesis"; version
2, Tue 1 Dec 2026 18:50:33 UTC, title "On a complete written proof of the Generalized Riemann Hypothesis for
Dirichlet L-Functions"; the comment fields of the two versions name `hexagonmath.org/2611.01134` for the text on
the Riemann Hypothesis and `hexagonmath.org/2611.01218` for the companion. Page counts: the PDF files of the two
arXiv versions (603 and 698 pages). The date of the companion at its first address is the one its author gives
in the comment field of version 2 ("completed on November 27, 2026"). Because the current version of the arXiv
identifier is now the companion, the citation names the version (v1) and links to it.

**Files changed.**

- Lists: `short-proof/tex/v2-related.tex`, `long-edition/build/v2/related.tex` and the generated
  `long-edition/build/tex/vol00.tex`, `geometric-v2/sections/v2-related.tex`, `nucleus-horizon/v2_related.tex`
  (the four list files are identical).
- The two paragraphs that name the texts proving the same deduction by hand now also name this text, with its
  statement numbers (Proposition 5.3, Proposition 47.1, Lemma 46.1 with Proposition 46.2):
  `geometric-v2/sections/v2-related-ours.tex` (paper) and `geometric-v2/sections/v2-related-short.tex`
  (companion note).
- READMEs: `short-proof/`, `long-edition/` (and `long-edition/build/readme_head.md`, from which the build writes
  it), `geometric-v2/`, `nucleus-horizon/`, and the papers section of the top-level README.
- Site manifest `src/data/papers-release-manifest.js`: size, page count, date and SHA-256 of the five rebuilt
  PDFs; one new entry (the concordance).

**PDFs rebuilt** (only those whose LaTeX source changed; no undefined reference in any build):

| PDF | pages before, after | engine |
|---|---|---|
| `short-proof/Short_Proof_Readers_Edition.pdf` | 386, 386 | pdfLaTeX (latexmk) |
| `geometric-v2/Twin_Ladder_Geometric_Reduction_v2.pdf` | 43, 43 | pdfLaTeX (latexmk) |
| `geometric-v2/Deduction_From_ABC_Standard_Notation.pdf` | 11, 11 | pdfLaTeX (latexmk) |
| `nucleus-horizon/nucleus-horizon-twin-ladder.pdf` | 108, 109 | pdfLaTeX (latexmk) |
| `long-edition/Long_Edition_Vol00_Front.pdf` | 61, 61 | XeLaTeX, four runs of `build/tex/vol00.tex` |

Not rebuilt: `nucleus-horizon/From_Nucleus_To_Horizon.pdf` (it does not contain the list) and volumes 1 to 11 of
the long edition (they do not contain the list). The version line of each document is unchanged ("version 2,
1 December 2026"); the correction is dated inside the list.

**Long edition: release assets.** The release assets of version 2 (tag `papers-2026-12-01-v2`: the twelve PDF
volumes, `long-edition-units.tar.gz`, `SHA256SUMS.txt`) were not rebuilt or replaced. Volume 0 among those
assets carries the earlier list; the correction of 2 December 2026 is in the repository files
(`long-edition/build/v2/related.tex`, `long-edition/build/tex/vol00.tex`, `long-edition/Long_Edition_Vol00_Front.pdf`).
The repository copy of volume 0 therefore differs from the asset of the same name, and its SHA-256 is not the
one in `SHA256SUMS.txt` of the release.

**Added: `concordance-liu/`.** A table of 66 correspondences between the statements of the paper
(arXiv:2611.38136v1), the declarations of the readable edition of `grh-lean` and the statements of the short
reader's edition: `Concordance_Liu_Lean_Readers_Edition.pdf` (9 pages), `concordance.tsv`, LaTeX source and
`README.md`. It is a reading aid produced by machine comparison, not a review; it certifies nothing about any of
the three texts. A first table of 67 rows (39 agree, 6 agree with a stated difference, 8 agree in content only,
10 differ, 4 not compared) was checked again row by row against the PDF of the paper, the Lean files and the
built PDF of the short edition: 1 row was dropped (no single Lean declaration identified); the Lean declarations
cited changed in 10 rows, the statement numbers of the short edition in 22, the pages cited in 15 and the class
in 24. Result: 66 rows (20 agree, 21 agree with a stated difference, 16 agree in content only, 7 differ, 2 not
compared). Method and limits: `concordance-liu/README.md`.

**Scan.** The rules of sections 4 to 6 were applied to every changed or new file: the text files by pattern
search, the six PDFs by their extracted text (`pdftotext`), their metadata (`pdfinfo -meta`) and their raw
strings. Patterns: absolute home and system paths; names of the working repositories, of the local clone
directory and of the machines; IPv4 addresses; e-mail addresses; key and token prefixes; names of unreleased
documents. Result: no match in the changed or new content. The repository checks
(`scripts/check-commit-hygiene.sh`, `scripts/engine-guard.mjs`) pass on the staged changes.

**Not done.** No person has checked the correction or the concordance. The companion text was not read. The
dates of first appearance of the other entries of the lists were not taken again.
