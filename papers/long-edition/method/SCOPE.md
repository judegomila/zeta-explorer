# SCOPE: a human-readable reading of the readable edition of grh-lean

Date: 2026-11-25. Source: repository lsernau/grh-lean, commit 72fead10, cloned read-only. Two Lake projects: `grh/` (readable edition) and `grh-compact/`. Nothing of the repository was built or run. All counts below come from text parsers in `tools/` (run with `python3 -I` under `scripts/memcap.sh 8`). Status of the source, in its own words (`README.md`): "The proof has passed machine checks only, listed in each folder's README. No mathematician has read it through, and no paper comes with it." This document does not state that the Riemann Hypothesis is proved and does not state that the development is wrong.

Marks: READ (file) = the sentence was taken from that file by this pass. INFERRED = deduced from names, head notes or counts, not from the Lean statement.

Files of this scoping pass: `SCOPE.md`, `units.json`, `tools/` (`measure.py`, `analyse.py`, `make_units.py`, `unit_stats.py`, `unit_manifest.py`, `find.py`, `check_cover.py`, `prose_sample.py`, `text_refs.py`, and the two measurement files), `pilot/` (instructions, three manifests, three unit readings with digest and coverage file).

---

## Part 1. Measurements

### 1.1 Sizes of the two editions

| | readable `grh/src` | compact `grh-compact/src` |
|---|---:|---:|
| files | 803 (Lib 495, New 306, `Main`, `Statements`) | 794 (Lib 573, New 219, `Main`, `Statements`) |
| lines, all | 477,124 | 112,827 |
| code lines | 299,902 (Lib 177,492; New 122,391; Main 7; Statements 12) | 76,149 (Lib 51,280; New 24,850) |
| docstring and head-note lines | 105,188 (22.0%) | 18,613 (16.5%) |
| other comment lines (mostly inside proofs) | 27,437 (5.8%) | 268 (0.2%) |
| blank lines | 44,597 | 17,797 |
| bytes | 30.05 MB | 7.42 MB |
| declarations found by the parser | 23,841 | 10,951 |
| theorem / lemma | 1,543 / 16,684 | 14 / 7,074 |
| def / abbrev | 3,329 / 1,045 | 2,127 / 778 |
| instance | 749 | 699 |
| structure / class / inductive | 395 / 85 / 9 | 162 / 86 / 3 |
| declarations with a docstring | 21,550 (90%); lemmas 14,777 of 16,684; defs 3,324 of 3,329 | 6,168 (56%); lemmas 2,964 of 7,074 |
| largest file | 1,491 lines (`New/OneLift/FalseLifts/BottomOfTower`) | 619 lines |
| file size, median / 90th percentile | 565 / 979 lines | 121 / 263 lines |
| longest proof | 155 lines (`Lib/GaloisRep/BaseChange/PrimeDegreeTransfer`, `exists_eigenvector_of_isTransferLevel`) | 144 lines |
| proof length (theorem, lemma): median / mean / 90% / 99% | 6 / 12.4 / 32 / 72 lines | 2 / 6.5 / 17 / 70 lines |
| proofs over 50 lines / over 100 lines | 727 (47,978 lines in all) / 26 | 157 / 15 |
| proofs over 25 lines with no comment line inside | 54 of 2,656 | 408 of 471 |
| comment lines per 100 lines of proof | 11.5 | 0.4 |
| proofs opened with `:= by` | 80% | 49% |

Checks of the parser: the total line counts equal the READMEs' figures (477,124 and 112,827); the code-line total equals the figure of `grh/INDEX.md` (Lib 177,492; New, Main and Statements 122,410); the code-line count of every one of the 801 files listed in `grh/CONTENTS.md` equals the number printed there (0 mismatches). The declaration count is a text count: it includes instances and structures, does not include fields, generated declarations or declarations made by attributes, and does not resolve namespaces. The README says "more than 20,000 declarations".

No file exceeds our unit limit of 4,500 lines; no proof exceeds 155 lines. In the original release 38 units exceeded 4,498 lines and single files reached 17,981 lines.

No line of either edition contains the word `sorry`, `native_decide` or `implemented_by` outside prose, and there is no `axiom` declaration (text search; not a substitute for `#print axioms`).

### 1.2 Per top-level folder (readable edition)

| folder | files | lines | code | doc | comment | declarations | theorem | lemma | def+abbrev | instance | structure+class |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| New/Reduction | 17 | 6,153 | 3,527 | 1,691 | 195 | 449 | 13 | 272 | 87 | 64 | 13 |
| New/Derivatives | 23 | 12,391 | 7,669 | 3,047 | 407 | 700 | 14 | 563 | 104 | 9 | 10 |
| New/UpperBound | 55 | 35,318 | 21,744 | 8,929 | 1,366 | 1,865 | 59 | 1,305 | 441 | 28 | 32 |
| New/Spanning | 91 | 59,251 | 39,368 | 12,930 | 2,258 | 2,800 | 360 | 1,921 | 451 | 27 | 41 |
| New/Determinant | 33 | 21,707 | 13,759 | 5,258 | 1,008 | 941 | 56 | 653 | 204 | 6 | 22 |
| New/OneLift | 24 | 17,323 | 10,681 | 4,353 | 922 | 725 | 41 | 505 | 158 | 10 | 11 |
| New/Congruences | 53 | 34,811 | 22,283 | 8,497 | 1,423 | 1,435 | 45 | 1,111 | 230 | 7 | 42 |
| New/Appendix | 9 | 4,979 | 3,328 | 1,106 | 117 | 264 | 10 | 219 | 28 | 0 | 7 |
| New/Main, Main, Statements | 3 | 103 | 51 | 26 | 7 | 11 | 5 | 2 | 4 | 0 | 0 |
| **New and top, total** | 308 | 192,036 | 122,410 | 45,837 | 7,703 | 9,190 | | | | | |
| Lib/Adelic | 54 | 27,345 | 16,465 | 6,255 | 1,216 | 1,756 | 103 | 1,219 | 289 | 118 | 27 |
| Lib/Analytic | 10 | 3,545 | 2,555 | 569 | 151 | 149 | 9 | 129 | 10 | 0 | 1 |
| Lib/CM | 16 | 8,818 | 5,566 | 1,900 | 377 | 581 | 1 | 513 | 56 | 6 | 5 |
| Lib/ClassField | 42 | 23,657 | 14,573 | 4,846 | 1,928 | 1,100 | 34 | 794 | 189 | 57 | 26 |
| Lib/Cohomology | 30 | 20,590 | 12,780 | 4,058 | 1,867 | 1,005 | 3 | 636 | 301 | 34 | 29 |
| Lib/Cyclotomic | 5 | 3,760 | 2,522 | 702 | 304 | 136 | 4 | 123 | 6 | 0 | 3 |
| Lib/DiscreteSeries | 40 | 24,620 | 15,726 | 5,262 | 1,271 | 1,302 | 561 | 470 | 216 | 32 | 23 |
| Lib/GLn | 13 | 8,353 | 5,063 | 1,868 | 590 | 418 | 2 | 312 | 97 | 3 | 4 |
| Lib/GaloisRep | 31 | 19,133 | 12,446 | 3,761 | 1,494 | 681 | 4 | 513 | 129 | 8 | 27 |
| Lib/General | 68 | 28,299 | 16,983 | 6,038 | 1,608 | 1,794 | 70 | 1,338 | 258 | 87 | 41 |
| Lib/LocalGL | 13 | 9,565 | 6,025 | 1,816 | 885 | 413 | 6 | 316 | 75 | 13 | 3 |
| Lib/PadicComparison | 18 | 11,766 | 7,164 | 2,316 | 1,206 | 519 | 1 | 278 | 184 | 44 | 12 |
| Lib/PadicHodge | 24 | 17,003 | 10,326 | 3,426 | 1,494 | 979 | 12 | 691 | 166 | 93 | 17 |
| Lib/Shimura | 43 | 29,422 | 18,884 | 5,537 | 2,547 | 1,230 | 6 | 887 | 230 | 53 | 54 |
| Lib/SiegelWeil | 27 | 14,943 | 9,707 | 3,234 | 733 | 669 | 66 | 477 | 111 | 7 | 8 |
| Lib/Weil | 59 | 34,175 | 20,644 | 7,748 | 2,057 | 1,916 | 58 | 1,435 | 349 | 43 | 31 |
| Lib/Base, Lib/Speed | 2 | 94 | 63 | 15 | 6 | 3 | 0 | 2 | 1 | 0 | 0 |
| **Lib, total** | 495 | 285,088 | 177,492 | 59,351 | 19,734 | 14,651 | | | | | |

The keyword `theorem` is used unevenly (561 in Lib/DiscreteSeries, 360 in New/Spanning, 1 in Lib/CM); it does not mark the main results. The main results are those named in `GUIDE.md` and in the tables of `INDEX.md`.

### 1.3 Import graph (from `import` lines)

| | readable | compact |
|---|---|---|
| files reached from `Main` | 803 of 803 | 794 of 794 |
| files not reached | none | none |
| layers (longest path, in files) | 54 | 55 |
| mean imports per file | 2.16 | 1.76 |
| imports from Lib into New | 0 | 0 |
| direct imports of Mathlib modules | `Mathlib` (2 files) and 6 single modules | `Mathlib` (2 files) |

Readable edition, longest chain (54 files): `Main` ← `New.Main` ← `New.Reduction.OneSidedBound` ← `New.Reduction.MainInequality` ← `New.Determinant.Twist.LongForms` ← `New.Congruences.FitTwistsExist` ← … ← `Lib.Adelic.QuotientMeasure.Basic` ← `Lib.General.Measure.IdempotentKernel` ← `Lib.Base` ← `Lib.Speed`. By folder the chain has: Reduction 6, Determinant 3, Congruences 6, OneLift 2, Spanning 1, UpperBound 3, Derivatives 3, then Lib/Adelic 10, Lib/Weil 9, Lib/GaloisRep 3, Lib/General 3, Lib/GLn 1, base 2. Files per ten layers from the bottom: 171, 214, 219, 129, 66, 4.

The folders of `New` are not layers (`GUIDE.md` says so; READ). Cross-folder import edges inside `New` run in both directions: for example UpperBound→Reduction 6 and Reduction→UpperBound 3; Determinant→OneLift 11 and OneLift→Determinant 7; Spanning→UpperBound 8 and UpperBound→Spanning 3. A reader of a unit therefore meets definitions from later folders; the unit order below follows the order of the argument, not the import order.

Every file is in the import cone of `Main`. At the level of files nothing is unused. The README says that several hundred of the more than 20,000 declarations are not used by the five theorems. A text count (`tools/text_refs.py`) finds 456 theorems, lemmas and definitions whose name occurs nowhere in code except at its own declaration (450 theorems and lemmas, 6 definitions); 216 of them carry a `simp`, `grind`, `fun_prop` or `ext` tag nearby. This agrees in order of magnitude with the README; it is not a dependency cone (Part 5).

### 1.4 The prose inside the files

All 801 files below `Lib` and `New` except two begin with a head note (mean 364 words). 702 head notes have a list "Notions from other files", which glosses the external definitions used by the file; 644 have a section "Relation to the literature". 90% of the declarations have a docstring (mean 55 words). In proofs there are 11.5 comment lines per 100 lines, and only 54 of the 2,656 proofs longer than 25 lines have no comment.

Sample of 20 files (10 from Lib, 10 from New, seed 20261125; `tools/prose_sample.py`):

| file | lines | head note (words) | literature section | external notions list | declarations | with docstring | comment lines per 100 proof lines | proofs over 25 lines / of them uncommented |
|---|---:|---:|---|---|---:|---:|---:|---|
| Lib/SiegelWeil/UnramifiedSeries/RallisSeries | 670 | 727 | yes | yes | 29 | 97% | 4.4 | 5 / 0 |
| Lib/Weil/MixedModel/IsotropicSplitting | 1,193 | 410 | yes | yes | 102 | 73% | 12.6 | 4 / 0 |
| Lib/Adelic/Adeles/SemilocalProducts | 437 | 286 | yes | yes | 34 | 65% | 9.7 | 0 / 0 |
| Lib/DiscreteSeries/Bruhat/BigCell | 405 | 335 | yes | yes | 16 | 100% | 10.6 | 2 / 0 |
| Lib/GaloisRep/Main/OddRank | 517 | 492 | yes | yes | 15 | 87% | 15.3 | 4 / 0 |
| Lib/General/LinearAlgebra/MinorProducts | 471 | 192 | no | no | 28 | 68% | 16.2 | 2 / 0 |
| Lib/Cohomology/Etale/EllAdicCohomology | 203 | 148 | yes | yes | 11 | 100% | 23.9 | 0 / 0 |
| Lib/Weil/Periods/Grading | 940 | 515 | yes | yes | 78 | 82% | 11.6 | 1 / 1 |
| Lib/Adelic/QuotientMeasure/Basic | 873 | 340 | yes | no | 65 | 77% | 11.5 | 3 / 0 |
| Lib/General/Geometry/GeometricPoints | 498 | 375 | yes | yes | 21 | 100% | 21.5 | 2 / 0 |
| New/Spanning/Multiplicities/EqualMultiplicities | 412 | 298 | yes | yes | 17 | 94% | 10.0 | 2 / 0 |
| New/Determinant/AuxiliaryForms/PathData | 820 | 332 | no | yes | 85 | 79% | 4.8 | 0 / 0 |
| New/Spanning/Unfolding/SeriesPeriod | 755 | 461 | yes | yes | 36 | 100% | 7.8 | 7 / 0 |
| New/Derivatives/Divisibility/NormalForm | 419 | 256 | no | no | 30 | 100% | 1.7 | 0 / 0 |
| New/Reduction/MainInequality | 158 | 590 | yes | yes | 1 | 100% | 14.7 | 1 / 0 |
| New/Spanning/Unfolding/AmplitudeSums | 953 | 466 | yes | yes | 37 | 100% | 9.7 | 3 / 0 |
| New/Congruences/GaloisRepresentations/RowsAndColumnsFromLabels | 762 | 398 | yes | yes | 21 | 100% | 10.9 | 6 / 0 |
| New/Spanning/Bessel/Average | 161 | 115 | yes | no | 17 | 65% | 0.0 | 0 / 0 |
| New/Congruences/FirstOrder/TraceRelations | 982 | 545 | yes | yes | 32 | 94% | 7.7 | 7 / 0 |
| New/Congruences/FirstOrder/FittingBlock | 763 | 309 | no | yes | 26 | 100% | 8.6 | 5 / 0 |

What the prose is like, from the files read in full in Part 2 (11 files of New/Reduction and New/Determinant/Twist) and from excerpts of four sampled files (READ):

- A docstring of a main statement restates the Lean statement in mathematical notation with the letters of the guide, names every quantity ("Here `main = D.mainAmount` is ..."), and for existence statements labels the clauses. In the eleven files read in full this pass noticed no difference between a docstring and its Lean statement; no count was kept. The pilot in Part 4 gives measured rates.
- Proofs are written as `have` steps with names, `calc` chains and one-line comments that say what the step is ("The terms `m a (w + G)` cancel", "The constant `c₁` cancels"). The mathematical step is usually visible without knowing the tactics.
- Head notes of the files that hold a theorem of a background theory give an outline of the whole theory (`Lib/Cyclotomic/OddSha`: five numbered steps with the lemma name of each; `Lib/Analytic/QuadraticTwist`: five steps).
- The section "Relation to the literature" says what is known and in what form the file proves it ("No equality of characteristic ideals ... is proved"; "the orders of the even classes, where Vandiver's conjecture lives, do not enter"). These sentences are claims of the repository's authors (the documents were written by an AI model, per the README); `REFERENCES.md` says which citations were compared with sources (Part 3.3).
- What the prose does not do: undocumented lemmas (1,907 lemmas, 10%) are mostly short algebraic or coercion lemmas; statements depend on `variable` lines many lines above the declaration; data that are type classes (`ThePrime p`, `PadicIso ℓ`, `CMType E`, `WeilData E`) do not appear in the statement. A reader has to collect these.
- Lean does not check the prose. The reading must still take every statement from the Lean text; the prose shortens the work of finding out what a definition means and what a proof does. In the original release that work was the larger part of a reader's effort (names were machine-chosen; 5.0 predicates per unit were left without content in the second pilot).

The compact edition has short head notes (mean 67 words), no literature sections, docstrings on 42% of the lemmas, and almost no comments in proofs (408 of its 471 proofs over 25 lines have none). Its README says: "The proofs are written to be short, not to be easy to read."

### 1.5 How the two editions correspond

- Same five theorems, the same `Statements.lean` (16 lines; the two files are identical, checked with `diff`), same toolchain and Mathlib commit, same licence. READ (both READMEs).
- Not the same file tree. Only 74 relative paths coincide (72 of them in `Lib`, plus `Main`, `Statements` and `New/Main`). `Lib` has the same 16 subject folders in both, with 495 files (readable) against 573 (compact), cut differently.
- `New` is organised differently. Readable: eight folders in the order of the argument (Reduction, Derivatives, UpperBound, Spanning, Determinant, OneLift, Congruences, Appendix). Compact: 21 folders by object (Endgame, Data, Curve, Columns, TwistedHecke, Core, Seesaw, Filling, RealPlace, DiscreteSeries, Heights, Rows, Exchange, Trace, GaloisRep, Forms, SiegelWeil, Weil, Selmer, Patching, Lift), and the main inequality sits in `New/Main.lean`. The compact guide assigns them: Theorem A: Curve, Columns, TwistedHecke, Core, Seesaw; Theorem B: Filling, RealPlace, DiscreteSeries; Theorem C: Heights, Rows, Exchange, Trace, GaloisRep, Forms, SiegelWeil, Weil, and for the twists Selmer, Patching, Lift. READ (`grh-compact/GUIDE.md`).
- Different names and letters: `q₀` / `N₀`; `primeRemainder` / `primeError`; a-places and b-places / "tops" and "thick" places; source and target forms / columns and rows; `mainAmount`, `totalRemainder`, `errorUnit` / `mainHeight`, `remainder`, `budget`; `M = p₀p₁` / `g = g₀g₁`; regular family / fit family. READ (both guides).
- Which steps use other arguments. Both READMEs say only "some of its steps use other arguments"; neither guide lists them. Differences found by this pass:
  1. The second cut-off. Readable: the prime number theorem in progressions with a saving of every power of the logarithm bounds the remainders at `x₁` (`New/Reduction/Zeros/PrimeNumberTheorem`, proved in `Lib/Analytic/PrimeNumberTheorem/*`; READ). Compact: no prime number theorem files exist in `Lib/Analytic` (5 files against 10); instead `IsPolar.exists_window_sub_mul_le` chooses `log x₁` in a window `[t, t²]` where `R_{N₀} − c·R₁ ≤ e^(−t)`, and the head of `New/Main.lean` states the resulting exponent as `8ε − 1/2` (readable: `−1/2 + 6ε` with the constant `64φ(q₀)+3`). READ (head comment of `grh-compact/src/New/Main.lean`; the lemma itself not opened).
  2. The order `a` of the derivative: readable `a = x·b`; compact "least multiple of N₁ that is at least xb". READ (guides).
  3. Theorem A is one statement in the compact edition (`Data.short_forms`, existence of a rational `q > 0` and a map) and two theorems in the readable one, where the factor `c_B` is a definition. READ (statements).
  4. Folder-level differences that suggest other arguments, not verified at the level of statements (INFERRED): compact has `New/Patching` (2 files) and `New/Trace`; readable has `New/Appendix/DiscreteSeries` (Laplace's method, 9 files) and `New/Spanning/Frames` (22 files). `Lib/Cyclotomic` has the same four topics in both (Voronoi, Stickelberger, Kolyvagin, OddSha).
- Consequence: the compact edition cannot serve as a line-by-line cross-check of a reading of the readable edition. It can serve as a check of the top statements (Theorems A, B, C, the main inequality, the criterion, the data), which exist in both under different names.

---

## Part 2. Outline of the argument

Files read in full by this pass: `GUIDE.md`, `README.md` (three), `REFERENCES.md` (head and structure), `INDEX.md` (first two tables and structure), `CONTENTS.md` (structure and the sections New/Congruences, Lib/Analytic, Lib/Cyclotomic), `src/Statements.lean`, `src/Main.lean`, `src/New/Main.lean`, `src/New/Reduction/MainInequality.lean`, `OneSidedBound.lean`, `ShortAndEnough.lean`, `PrimeSums.lean`, `IntegralTargetForms.lean`, `Zeros/Criterion.lean`, `src/New/Determinant/Twist/LongForms.lean`; `Lattices/Heights.lean` to line 140; head notes and main statements of twelve further files named below.

### 2.1 The statements

`Statements.lean` (READ) imports only Mathlib and defines four propositions:

- `RiemannZetaZerosOnLine`: for all $s\in\mathbb C$ with $\zeta(s)=0$, $s\ne -2(n+1)$ for every $n\in\mathbb N$, and $s\neq 1$: $\operatorname{Re}s=\tfrac12$.
- `DirichletLNonvanishingRightOfHalf`: for all $N\ge1$, all Dirichlet characters $\chi$ modulo $N$ with values in $\mathbb C$, and all $s$ with $\operatorname{Re}s>\tfrac12$ and ($\chi\ne1$ or $s\ne1$): $L(s,\chi)\neq0$. Here `LFunction` is Mathlib's continuation, for all characters, primitive or not.
- `DirichletLZerosOnLine`: for all $N\ge1$, $\chi$ modulo $N$, $s$ with $0<\operatorname{Re}s<1$ and $L(s,\chi)=0$: $\operatorname{Re}s=\tfrac12$.
- `PrimitiveDirichletLZerosOnLine`: the same for primitive $\chi$.

`Main.lean` (READ) has five theorems: `riemannHypothesis : RiemannHypothesis` (Mathlib's proposition) `:= New.zeta_zeros_on_line New.grh`; `riemannZeta_eq_zero_re`; `LFunction_ne_zero_of_half_lt_re := New.grh`; `LFunction_eq_zero_re := New.zeros_on_line New.grh`; `LFunction_eq_zero_re_of_isPrimitive` (special case). So everything rests on one statement, `New.grh : DirichletLNonvanishingRightOfHalf`. There is no separate argument for $\zeta$ (READ, `Main.lean`, `New/Main.lean`).

### 2.2 From the half-plane to the line (READ, `New/Main.lean`)

Assume `DirichletLNonvanishingRightOfHalf`. For a zero $s$ of $L(\cdot,\chi)$ with $0<\operatorname{Re}s<1$: the gamma factor does not vanish at $s$, so Mathlib's functional equation lemma gives $L(1-s,\chi^{-1})=0$; neither $s$ nor $1-s$ has real part $>\tfrac12$; hence $\operatorname{Re}s=\tfrac12$. For $\zeta$: a zero $s\notin\{1,-2,-4,\dots\}$ has $s\ne0$, is a zero of the completed zeta function, so $\zeta(1-s)=0$; apply the hypothesis with $N=1$ to $s$ and $1-s$.

### 2.3 The prime sum and the criterion

Definitions (READ, docstrings and head notes of `PrimeSums.lean`, `OneSidedBound.lean`, `Criterion.lean`; the definition of `primeRemainder` itself is in `New/Reduction/Zeros/PrimeError`, opened only through these descriptions):

- For a prime $d$ and $q\ge1$: $\lambda_{d,q}(n)=\Lambda(n)\bigl(1-(\tfrac nd)\bigr)$ if $n\equiv1 \pmod q$, and $0$ otherwise (`lambdaKResidueClass`).
- $R_q(x)=\sum_{n\le x}\lambda_{d,q}(n)\bigl(\tfrac1n-\tfrac1x\bigr)-\dfrac{\log x}{\varphi(q)}-c_q$ (`primeRemainder d q x`), with $c_q=\operatorname{Re}$ `logDerivMean d q 1`, where `logDerivMean d q` $=\bigl(\sum_{\psi \bmod q}(L'/L(\psi(\tfrac\cdot d))-L'/L(\psi))-1\bigr)/\varphi(q)$ with the L-functions made entire. For odd $d$ prime to $q$, $R_q(x)\to0$.

**One-sided criterion** (`New.LFunction_ne_zero_of_primeRemainder_le`; READ, statement and proof). Let $q_0>0$ with $8\mid q_0$, let $d_0\equiv7\pmod 8$ be prime to $q_0$, and let $\beta>\tfrac12$. Suppose that for every prime $d\equiv d_0\pmod{q_0}$ there is $X$ with $R_{q_0}(x)\le x^{\beta-1}$ for all $x\ge X$ (with $R$ formed with this $d$). Then $L(\rho,\psi)\ne0$ for every character $\psi$ modulo $q_0$ and every $\rho\ne1$ with $\operatorname{Re}\rho>\beta$.

Proof as written (READ): choose a prime $d$ in the class such that no $L(s,\chi(\tfrac\cdot d))$, $\chi$ mod $q_0$, vanishes in the box $\operatorname{Re}s\ge\beta$, $|\operatorname{Im}s|\le|\operatorname{Im}\rho|$ (`exists_entireL_quadTwist_ne_zero`, `Lib/Analytic/QuadraticTwist`). The function $v\mapsto R_{q_0}(e^v)$ is "polar" (`IsPolar`: its transform $\int_0^\infty E(v)e^{(1-s)v}dv$ is meromorphic in $\operatorname{Re}s>0$ with at most simple poles), with residue at $s$ in the box equal to $n(s)/(\varphi(q_0)\,s(1-s))$, $n(s)$ the sum over $\chi$ mod $q_0$ of the orders of vanishing at $s$. This residue is $\ge0$ at real $s>\beta$. Landau's lemma for polar functions (`IsPolar.landau`, `Lib/Analytic/Landau`) with the one-sided bound gives residue $0$ at $\rho$, so $n(\rho)=0$. There is no window of scales: the hypothesis is an eventual bound.

### 2.4 The data (READ: `GUIDE.md` sections 2 and 3, docstrings in `OneSidedBound.lean`, `PrimeSums.lean`, docstring of `eventually_exists_data`; the structure `Data` in `New/Reduction/Data/AdmissibleData` was not opened field by field)

- Parameters $P$: a multiple $q_0$ of $18480=16\cdot3\cdot5\cdot7\cdot11$ and a prime $d\equiv q_0/2-1 \pmod{q_0}$ (so $q_0\mid 2(d+1)$, $q_0\nmid d+1$, $d\equiv7\bmod 8$).
- Fields: $K=\mathbb Q(\sqrt{-d})$, $E=K(\zeta)$ with $\zeta$ of order $q_1=q_0T$; $f=T\varphi(q_0)$ infinite places of $E$, indexed by a group $\Phi$. The a-places $\Phi_a$ are those $\equiv1 \bmod q_0$ ($\#\Phi_a=T$); the b-places $\Phi_b$ are a sparse set (Behrend-type) of places $\equiv-1\bmod q_0$, with $\#\Phi_a\le\#\Phi_b\log b$.
- Scales: integers $x$, $x_1$, $b$ with $(\log b)^{100}\le x$, $x^{10^6}\le x_1$, $x_1^{10^6}\le b$, $(\log x_1)^6\le\log b$, $\log\log b\ge10^{12}\cdot$`constantBound`. $a=xb$. Weight $\kappa(\tau)=b=a/x$ on $\Phi_b$ and $a/x_1$ elsewhere.
- Ranks: $m$ (number of lifts, a power of 2 in $[\sqrt x,2\sqrt x]$), $r$ (a power of 3 in $[x^5,3x^5]$), $k=r+1-m$, $t=5r$; $T\in[x^{11},x^{11}(\log b)^{1/5}]$.
- Levels: $M=p_0p_1\in[b^{20},b^{22}]$; a prime $N$ with $\log N$ within $\sqrt{\log b}$ above $\log N_-$, $N_-=\bar\kappa^{\,m}(M\,\mathrm{rd}_E/2\pi)^{m-1}b^{-15/2}$.
- Spaces: definite hermitian spaces $X_0,\dots,X_m$ over $E$ of ranks $n_j=k+j(t+1)$; $Y_j$ of rank $r+jt$, $Y_m\subset X_m$; $Y_0$ is $X_0$ plus $\varrho$ hyperbolic planes and a line of norm $-N$, $m=2\varrho+2$.
- Source forms: algebraic modular forms on $U(X_0)$ of weight $(a,0,\dots,0)$ at the a-places; "ramified" ones are a subspace of codimension at most $f/(N-1)$ of the whole. Target forms: "good" forms on $U(Y_0)$, the image of an idempotent $e_0$ of the group algebra of $\bar G=\prod_w \mathrm{GL}_r(\mathbb F_w)$ (`D.chosenGL`); dimension $d_T$ (`D.targetDim`).
- Twists: automorphic characters of $U(1)$ of weight 0, tamely ramified on a set $Q$ of places prime to $MN$; $m$-fold if the first $m$ powers still ramify at every place of $Q$. $\Theta_\vartheta$: the chain of $m$ theta lifts $Y_0\to Y_m$ on target forms with twist $\vartheta$ (`D.Θ`).
- **Existence** (`eventually_exists_data`; READ, statement docstring): for $0<\varepsilon<\tfrac1{100}$, data $D$ with `D.x = x` exist for every large integer $x$, with $x_1=\lfloor\exp(x^{\varepsilon/6})\rfloor$ and $x^\varepsilon\le\log b\le x^\varepsilon+1$.

Quantities compared (READ, `PrimeSums.lean`, definitions and lemmas):

- $s_\infty(j)=\log j!+j\log(M/\Omega)$ (`jetSize`), $\Omega=\exp(\gamma-\operatorname{Re}L'/L(1,\chi_K))\cdot2\pi/\mathrm{rd}_E$.
- $s_{\rm fin}(y,\tau)=\sum_{1\le n\le a}\Lambda_K(n)\,(y/n-\kappa(-n\tau))_+$ (`primeSum`), $\Lambda_K(n)=\Lambda(n)(1-\chi_K(n))$.
- Direction amount $h_{\rm dir}=\sum_{\tau\in\Phi}\bigl(s_\infty(\kappa(\tau))-s_{\rm fin}(\kappa(\tau),\tau)\bigr)$; main amount $h_{\rm main}=m\,k\,h_{\rm dir}$ (`mainAmount`), with $x^4fa\le h_{\rm main}$ (`le_mainAmount`).
- $s_{\rm main}=a\bigl(\log a-\tfrac1f\sum_\tau\log\kappa(\tau)+c_1\bigr)$ (`mainPrimeSum`); total remainder $\mathrm{rem}=\sum_{\tau\in\Phi_a}\bigl(s_{\rm fin}(a,\tau)-s_{\rm main}\bigr)$.
- **Identity** (`totalRemainder_eq`; READ): $\mathrm{rem}=a\bigl(\#\Phi_b\,(R_{q_0}(x)-R_{q_0}(x_1))+\#\Phi_a\,R_1(x_1)\bigr)$. The main terms $\log x$, $\log x_1$, $c_1$ cancel exactly against $s_{\rm main}$.
- Error unit: $f\,a\,\log^3 b$ (`errorUnit`).

Heights and twisted lattices (READ, `Heights.lean` lines 1 to 140, head note and one statement of `TwistedLattice.lean`, `IntegralTargetForms.lean`):

- $\iota$ runs over pairs (prime $\ell$, isomorphism $\mathbb C\simeq\overline{\mathbb Q}_\ell$). A family $(y_\iota)$ of complex numbers has height $\le c$ (`HeightLe`) if there are $H\ne0$, $\alpha$, $h_\ell\ge0$ with $|\sigma H|\le e^\alpha$ for all automorphisms $\sigma$ of $\mathbb C$, $\|\iota(Hy_\iota)\|\le\ell^{h_\ell}$ for all $\iota$, and $\alpha+\sum_{\ell\in T}h_\ell\log\ell\le c$ for every finite set $T$ of primes. The multiplier $H$ is the same for all $\iota$; $y_\iota$ may depend on $\iota$.
- The target forms are a "twisted lattice": a target form is integral at $\iota\mid\ell$ if $\Theta_\vartheta y$ is integral at $\iota$ for every $m$-fold twist $\vartheta$ with $\operatorname{Nm}Q(\vartheta)$ prime to $\ell$ (`mem_integralVectors_targetLattice`). A family $y_1,\dots,y_n$ has index $\le\delta$ (`IndexLe`) if there are $\delta_\ell\ge0$, $\sum\delta_\ell\log\ell\le\delta$, and at each $\iota$ one $\iota$-integral matrix with determinant of valuation $\le\delta_\ell$ taking $y$ to integral forms. It has covolume $\le c$ (`CovolumeLe`) if the Gram determinant of every conjugate of the untwisted lifts $\Theta_1y$ is at most $e^c$ in absolute value. $Z(\vartheta)=\det(\Theta_\vartheta^*\Theta_\vartheta)$ (`chainDeterminant`).

### 2.5 Theorems A, B, C (READ: statements and proofs in `ShortAndEnough.lean`, `LongForms.lean`)

Let $\mathfrak p_s$ (`D.normalizedPoincare s`, $s\in\bar G$) be the linear map from ramified source forms to target forms
$$\mathfrak p_s=c_B\cdot c_{ss}^{-1}\cdot\#\bar G\cdot e_0\,s\,\mathcal P ,$$
where $\mathcal P$ is the Poincaré map (`D.poincare`), $c_{ss}\ne0$ the constant of the seesaw identity, and $c_B=\prod_\ell \ell^{-g_\ell}\in\mathbb Q_{>0}$ over the non-split primes below $x_1$ and $\ell=N$, with $g_\ell=\lfloor \mathrm{gain}_\ell-\mathrm{err}_\ell\rfloor$.

**Theorem A (a)** (`span_short_integralRamified_eq_top`). The space of ramified source forms is spanned over $\mathbb C$ by the forms $\varphi$ that are integral at every $\iota$ and satisfy, for all $s\in\bar G$ and all automorphisms $\sigma$ of $\mathbb C$,
$$\|\Theta_1\,\mathfrak p_s\varphi\|_\sigma^2\ \le\ \exp\bigl(h_{\rm main}-m\cdot\mathrm{rem}+f\,a\,\log^4 b\bigr).$$

**Theorem A (b)** (`indexLe_normalizedPoincare`). For a finite set $t\subset\bar G$ and a finite family $y_i=\mathfrak p_{s_i}\varphi_i$ with $s_i\in t$ and $\varphi_i$ ramified and integral at every $\iota$: the family has index at most $\#t\cdot\dim(\text{ramified source forms})\cdot 2fa\log^3b$ in the target lattice.

**Theorem B** (`enough_forms`). $d_T\ge1$, and there is a finite $t\subset\bar G$ with $\#t\cdot\dim(\text{ramified source forms})\le 5\,d_T\log(1+2b^2)$ and $\dim\sum_{s\in t}\operatorname{range}\mathfrak p_s\ \ge\ (1-4/b^2)\,d_T$.

**Theorem C** (`integral_forms_long`). Let $y_1,\dots,y_n$ be linearly independent target forms with $n\ge(1-4/b^2)d_T$, of index $\le\delta$ and covolume $\le c$. Then
$$d_T\bigl(h_{\rm main}-3fa\log^4b\bigr)\ \le\ c+2\delta .$$

How A is obtained (READ, proof text in `ShortAndEnough.lean`; the cited theorems opened at statement level only):

- Seesaw identity (`D.seesaw_identity`, `New/UpperBound/Seesaw/SeesawIdentity`): for every twist $\vartheta$ there is a chain datum $\Psi$ with (lower chain of lifts of $c_{ss}^{-1}\mathcal P\varphi$) $=$ `compositeLift ϑ Ψ φ` for all ramified $\varphi$; the composite lift is a finite combination of chains of $m$ lifts between the definite spaces $X_0,\dots,X_m$, restricted to $Y_m$. The guide notes that the theorem "does not say that it is nonzero".
- Size (`weylNormSq_compositeLift_le`, `New/UpperBound/Size/ArchimedeanSize`; READ statement): if the values of $\sigma\varphi$ have squared norm $\le e^B$, the values of the conjugate of the composite lift (trivial twist) have squared norm $\le\exp\bigl(B+h_{\rm main}-m\,\mathrm{rem}+2\sum_{p}\mathrm{gain}_p\log p+fa\log^3b\bigr)$, the sum over non-split $p<x_1$.
- Divisibility (`exists_err_gaugeLe_compositeLift`, `New/UpperBound/Divisibility/LocalDivisibility`; READ statement): there are $\mathrm{err}_p\ge0$, zero unless $p=N$ or $p$ is non-split and below $x_1$, with $\sum_{p\in U}\mathrm{err}_p\log p\le fa\log^3b$ for every finite $U$, and for every prime $p$ and place a submodule $S$ of the integral ramified source forms of colength dividing $p^l$, $l\le\mathrm{err}_p\cdot\dim(\text{source forms})$, on which every composite lift (any twist of modulus prime to $p$, any chain datum) has valuation $\ge\mathrm{gain}_p-\mathrm{err}_p$.
- In the proof of A(a) the gains cancel: $2\log c_B\le-2\sum\mathrm{gain}_\ell\log\ell+2fa\log^3b+2b$ (`log_invGainFactor_le`); the projection to good forms costs $x^{99}$; and $x^{99}+4fa\log^3b+2b\le fa\log^4b$.

How B is obtained (READ, proof text): `D.isSpread_goodPoincare` (a second-moment statement, `New/Spanning`) with $\varepsilon=(8b^2)^{-1}$ gives few translates of the image of all source forms spanning all but a share $2/b^2$ of the target; passing to ramified forms loses at most $\#t\cdot(f/(N-1))\dim$, which is $\le(2/b^2)d_T$.

How C is obtained (READ, proof text in `LongForms.lean` and statement of `TwistedLattice.covolume_add_index_nonneg`):

- "A twist for each prime" (`covolume_add_index_nonneg`): for a twisted lattice with all $\Theta_\xi$ injective, a basis $y_1..y_n,z_1..z_{n'}$, twists $\xi_\iota$ allowed at the prime of $\iota$, and numbers $\gamma(\xi)\neq0$ with $\gamma(\xi)\Theta_\xi z_i$ integral: $c+2\delta+n'(b_{\rm short}+b_{\rm denom})+b_{\rm volume}\ge0$, where $b_{\rm volume}$ bounds the height of $Z(1)/Z(\xi_\iota)$. This is the product formula for a Gram determinant, with sizes read at the trivial twist and valuations at $\iota$ read at the twist $\xi_\iota$.
- Injectivity of $\Theta_\vartheta$ (`lowerChainAtLevel_injective`, `New/Determinant/Chain/ChainNorms`).
- Auxiliary forms complete $y$ to a basis (`exists_span_isAuxiliaryForm_eq_top`): at most $4d_T/b^2$ forms, each costing $2x_1^2b^2+b$, in total $\le d_Tb$.
- Regular families of twists exist (`exists_isRegularFamily`, `New/Congruences/FitTwistsExist`), and for them the height of $Z_j(1)/Z_j(\xi_\iota^j)$ for each single lift $j$ is at most $d_T\,(fa\log^4b/m-k\,h_{\rm dir})$ (`heightLe_liftDeterminant_ratio`, `New/OneLift/LiftVolumeHeight`).
- $Z(1)/Z(\vartheta)$ is the product over $j$ of $Z_j(1)/Z_j(\vartheta)$ times the $d_T$-th power of the inverse of ($\operatorname{Nm}Q^{e/2}$ times at most $m^2t$ ratios of Hecke L-values), each ratio of height $\le x_1$; so the height of $Z(1)/Z(\xi_\iota)$ is at most $d_T(b+fa\log^4b-h_{\rm main})$.

### 2.6 The main inequality (READ: `MainInequality.lean`, head note and proof)

**`star_inequality`.** For all parameters $P$ and data $D$: $\ m\cdot\mathrm{rem}\ \le\ f\,a\,\log^5 b$.

Proof as written:

1. Theorem B gives $t$. Let $L=fa\log^4b$, $\Lambda=h_{\rm main}-m\,\mathrm{rem}+L$, and let "short" mean integral with $\|\Theta_1\mathfrak p_s\varphi\|^2_\sigma\le e^\Lambda$ for all $s,\sigma$. By A(a) the short forms span the source.
2. Among the forms $\mathfrak p_s\varphi$, $s\in t$, $\varphi$ short, choose a basis $y_1,\dots,y_n$ of their span; $(1-4/b^2)d_T\le n\le d_T$.
3. Covolume: by Hadamard's bound (`covolumeLe_of_normSqAt_le`), $c=n\Lambda$.
4. Index: by A(b) and the count of B, $\delta=d_T\cdot10\log(1+2b^2)\cdot fa\log^3b$.
5. Theorem C: $d_T(h_{\rm main}-3L)\le n\Lambda+2\delta$.
6. Since $h_{\rm main}+L\ge0$ and $n\le d_T$: $n(h_{\rm main}+L)\le d_T(h_{\rm main}+L)$. Subtracting, **the main amount cancels**: $n\,m\,\mathrm{rem}\le d_T\,(4L+2\cdot10\log(1+2b^2)\,fa\log^3b)$.
7. $d_T\le2n$, and twice the error is at most $fa\log^5b$.

What cancels, and where (READ, head note; the first and the fourth item also verified in the Lean text):

| what | against what | where |
|---|---|---|
| the main amount $h_{\rm main}$ | itself, between upper and lower bound | step 6 above |
| the gains $\sum\mathrm{gain}_\ell\log\ell$ in the size of the chain | $\log c_B$ | `span_short_integralRamified_eq_top` |
| the constant $c_1$ | between the period $\Omega$ and the expected value $a(\log(a/\bar\kappa)+c_1)$ | `jetSize_sub_mainPrimeSum_le` |
| the excesses $a\log(\bar\kappa M\,\mathrm{rd}_E/2\pi)$ of the $m$ lifts | $a\log N$, up to $32\,a\log b$ | `mul_jetSize_sub_mainPrimeSum_sub_le` |
| main terms $\log x$, $\log x_1$, $c_1$ of the prime sums | their expected value | `totalRemainder_eq` |
| a constant depending on $q_0$ | between the two cut-offs | `sum_aPlaces_primeSum` |

Errors per dimension of the target (READ, head note): size (Theorem A(a)) $fa\log^4b$; index (A(b) and B), counted twice, $20\log(1+2b^2)\cdot fa\log^3b$; covolume (Theorem C) $3fa\log^4b$. None of the three carries a factor $m$.

### 2.7 From the main inequality to `grh` (READ: `OneSidedBound.lean`, in full)

1. `Data.primeRemainder_le`: divide `star_inequality` by $m\,a\,\#\Phi_b$ and use `totalRemainder_eq`, $f=\varphi(q_0)\#\Phi_a$, $\#\Phi_a\le\#\Phi_b\log b$:
$$R_{q_0}(x)\ \le\ \frac{\varphi(q_0)\log^6 b}{m}+|R_{q_0}(x_1)|+\log b\cdot|R_1(x_1)| .$$
2. With the data at $x$ ($\log b\le2x^\varepsilon$, $m\ge\sqrt x$, $\log x_1\ge x^{\varepsilon/12}$) and the prime number theorem at $x_1$ (`eventually_abs_primeRemainder_le`: $|R_q(y)|\le(\log y)^{-B}$ for every $B$ and large $y$, giving $\le x^{-2}$): $R_{q_0}(x)\le(64\varphi(q_0)+3)\,x^{-1/2+6\varepsilon}$ for all large integers $x$ (`eventually_primeRemainder_natCast_le`). **The exponent $-\tfrac12$ is $\log^6b/m$ with $m\ge\sqrt x$.**
3. From integers to reals: $R_q(y)-R_q(\lfloor y\rfloor)\le26/y$. Result (`eventually_primeRemainder_le_rpow`): for $18480\mid q_0$, a prime $d\equiv q_0/2-1\bmod q_0$ and $\varepsilon>0$: $R_{q_0}(y)\le y^{-1/2+\varepsilon}$ for all large real $y$.
4. `grh`: given $\chi$ mod $q$ and $\rho$ with $\operatorname{Re}\rho>\tfrac12$: the case $\rho=1$ is Mathlib's non-vanishing on $\operatorname{Re}s\ge1$. Otherwise take $\tfrac12<\beta<\operatorname{Re}\rho$, $q_0=18480q$, $d_0=9240q-1$; every prime $d\equiv d_0\bmod q_0$ satisfies step 3; the criterion gives $L(\rho,\chi')\ne0$ for the character $\chi'$ mod $q_0$ induced by $\chi$; `LFunction_changeLevel` writes $L(\rho,\chi')$ as $L(\rho,\chi)$ times finitely many Euler factors, so $L(\rho,\chi)\ne0$.

### 2.8 The outline in ten lines

1. Target: $L(s,\chi)\neq0$ for $\operatorname{Re}s>\tfrac12$, all $\chi$ (one statement, `New.grh`); the line follows by the functional equation.
2. Criterion: a one-sided bound $R_{q_0}(x)\le x^{\beta-1}$ for a weighted sum over prime powers $\equiv1\bmod q_0$ that are non-split in $\mathbb Q(\sqrt{-d})$, for all primes $d$ in a class, excludes zeros with $\operatorname{Re}>\beta$ (Landau's lemma; a prime $d$ whose quadratic twists have no zero in a box).
3. Data at every large $x$: a CM field $E=\mathbb Q(\sqrt{-d},\zeta_{q_1})$, scales $x\ll x_1\ll b$, a chain of $m\approx\sqrt x$ theta lifts between unitary groups of rank $\approx x^5$.
4. Source forms on a definite $U(X_0)$, target forms on $U(Y_0)$, a normalised Poincaré map $\mathfrak p$ between them, the chain $\Theta_\vartheta$ from target forms to forms on $U(Y_m)$.
5. Theorem A: integral source forms $\varphi$ with $\|\Theta_1\mathfrak p\varphi\|^2\le\exp(h_{\rm main}-m\,\mathrm{rem}+\text{error})$ span, and their images have small index (seesaw identity; sizes and $p$-divisibility of derivatives of CM theta functions).
6. Theorem B: few translates of $\mathfrak p$ span almost all target forms (second moment of Poincaré series).
7. Theorem C: independent target forms spanning almost everything have covolume $+\,2\cdot$index $\ge d_T(h_{\rm main}-\text{error})$ (product formula for a Gram determinant with one twist per prime; heights of ratios of determinants; twists with small Selmer groups).
8. Main inequality: $h_{\rm main}$ cancels, leaving $m\cdot\mathrm{rem}\le fa\log^5b$.
9. $\mathrm{rem}$ is $a\,\#\Phi_b\,R_{q_0}(x)$ up to terms at $x_1$, which the prime number theorem bounds; dividing gives $R_{q_0}(x)\le Cx^{-1/2+6\varepsilon}$.
10. The criterion with $\beta\downarrow\tfrac12$, then induction of characters to modulus $18480q$, gives line 1.

---

## Part 3. Mapping to the steps of our earlier account of the original release (an unreleased document), the specialist list, and the inputs to trust

### 3.1 Our steps and blocks against this edition

"Same" means the same kind of argument according to head notes and statements read here; no proof below the top files was compared. All rows are INFERRED unless a file is marked READ.

| our block and steps | our content (original release) | here: folders and files | main statement here | same or replaced |
|---|---|---|---|---|
| I, Step 1 | local reciprocity map with twelve laws | no counterpart. `GUIDE.md`: "no Weil–Deligne representation is built"; "local polynomials only kill and need not be characteristic". Labels of depth-zero types remain: `Lib/LocalGL` (13 files; Green's characters, Shintani lifting) | none | removed; replaced by weaker local statements (READ, `GUIDE.md` §1) |
| II, Steps 2–5 | Lefschetz formula, towers over unitary moduli spaces, odd rank | `Lib/Cohomology` (30 files; `WoodsHole`), `Lib/Shimura` (43; `Eigenspace`), `Lib/PadicComparison` (18), `Lib/GaloisRep/Main/SeedRepresentation`, `SplitCase`, `OddRank` | `Variety.ellAdicCohom.woods_hole`; `Variety.Model.exists_galois_rep`; `Variety.ellAdicCohom.isCrystalline_and_linearFrob_rel` | same route, weaker conclusions (Frobenius polynomials "for most Frobenii only, up to each η > 0") |
| II, Step 6 | theta lifts between definite unitary groups | `Lib/GaloisRep/Main/ThetaLift`, `Lib/Weil` (59 files), `Lib/DiscreteSeries/Theta` | in the chain to `GaloisRep.sphericalCompat_std` | same |
| II, Step 7 | main statement on Galois representations; congruence, limit, descent | `Lib/GaloisRep/Main/AllRanks`, `Lib/GaloisRep/BaseChange`, `TaylorWiles`, `Lib/PadicHodge/Limit/TraceLimit` | `GaloisRep.sphericalCompat_std`, `GaloisRep.Attached`, `GaloisRep.local_clauses_of_trace_limit` | same route; statement restricted as above |
| III, Step 8 | base change from unitary groups | `Lib/GaloisRep/BaseChange` (9 files, among them `TwistedTraceIdentity`, `PrimeDegreeTransfer`, `IwahoriEigenforms`, `ShintaniLift`), `Lib/Adelic/TraceFormula` | not named in the guide | same kind (a simple trace formula) |
| III, Step 9 | Selmer vanishing of Kato type for two-dimensional representations | no counterpart found (no file title; the 13 files that mention Kato are in `New/Congruences/Lifting` and `LocalLoss`, on crystalline classes) | none | replaced: see Step 10 |
| III, Step 10 | bound for H² of Tate twists, automorphy in ranks 3 and 4, counts; Selmer lengths by congruences on a rank-3 unitary group | `Lib/Cyclotomic` (5 files, 3,760 lines): `Voronoi`, `Stickelberger`, `Kolyvagin/DerivativeCocycles`, `Kolyvagin/ReciprocityComponentBounds`, `OddSha` | `New.exists_length_shaOdd_le` (READ, statement) | replaced: an Euler system of Gauss sums for abelian fields; no unitary group of rank 3, no automorphy statement in ranks 3 and 4, no K-theory |
| III, Step 11 | window bound: $\sum_{l,e'<x^{401}}\log l\cdot\mathrm{length}\le\exp(x^\varepsilon/2)$ on a window of scales | `Lib/Cyclotomic/OddSha` | for a CM field $E\subset\mathbb Q(\mu_N)$ and $t\ge0$ there is an integer $0<X\le 2^{4(N+t+3)^{27}}h_E$ such that for all primes $l$, all coefficient rings $O$ with enough roots of unity, all $e<t$ and all $n$: $\mathrm{length}_O$ of the module of odd cocycles `shaOdd` with values in $O/l^n(-e)$ is $\le v_O(X)$ (READ) | replaced: one explicit integer for all primes and all scales; no window; only the odd part |
| IV, Step 12 | about 225 propositions named after published theorems | all of `Lib` (495 files, 177,492 code lines) and the 234 rows of the table "Known results" in `INDEX.md`; citations in `REFERENCES.md` | one overview head per theory (eight named in the guide) | same role; now with sources, forms and a comparison record |
| V, Step 13 | theta comparison ("theorem K") | `New/Determinant/Exchange` (12 files; `TheoremForPartners`, `OneSquare`, `ExplicitMatching`), `Lib/SiegelWeil` (27 files) | `Exchange.exchange_identity`; `Exchange.one_square_identity_of_isEdgeFamily` | same statement in kind (agreement up to a constant $c\ne0$ with $\|c\|^2$ a product of residue cardinalities and squared partial L-values) |
| VI, Step 14 | tower of models with an intersection pairing; volume theorem | no counterpart: no file title mentions models with an intersection pairing, compactification or Arakelov theory (text search of `CONTENTS.md` and `src`) | none | replaced by the product formula for a Gram determinant: `New/Reduction/Lattices/Heights`, `TwistedLattice` |
| VI, Step 15 | mean slope bound at deep level | `New/Determinant/Chain` (`ChainNorms`, `NormOfChain`), `New/Determinant/AuxiliaryForms` (deep level), `New/OneLift` (24 files) | `heightLe_liftDeterminant_ratio`; `heightLe_chainDeterminant_one_div` (READ) | replaced: heights of ratios $Z(1)/Z(\xi_\iota)$ of Gram determinants |
| VI, Step 16 | covolume bound `lcv/D ≤ l3m j + C·l3u` | `New/Determinant/Twist/LongForms` | Theorem C, `integral_forms_long` (READ in full) | counterpart; a lower bound for covolume plus twice the index, with explicit error $3fa\log^4b$ |
| VII, Step 17 | inequalities on the lift data | `New/Reduction/Data/*` (6 files), `New/UpperBound/Size/Estimates` | `D.scale_inequalities`, the class `HasLogBound` and `D.le_of_hasLogBound` | replaced by a structure `Data` and one mechanism for size inequalities |
| VII, Step 18 | membership and existence of linked bundles | `New/Reduction/Data/Existence` | `eventually_exists_data` (READ, docstring) | counterpart: data at every large $x$ |
| VII, Step 19 | open rows and the period identity (`MIstar2`, `ValX`) | `New/UpperBound/Seesaw` (15 files) | `D.seesaw_identity` | same in kind (an iterated seesaw identity up to a constant $\ne0$) |
| VII, Step 20 | the 26 rows; `DIVinN`; off-diagonal bound "theorem S"; `LinkIRR` | `New/Derivatives` (23 files), `New/UpperBound/Divisibility`, `Size`, `ElementaryDivisors`; `New/Spanning` (91 files); `New/Spanning/MainTerm/BadTypes` | `exists_err_gaugeLe_compositeLift`; `weylNormSq_compositeLift_le`; `D.isSpread_goodPoincare`; Theorems A and B | the 26 rows are replaced by two theorems with explicit statements; the second moment has the same role as "theorem S" |
| VII, Step 21 | the norm row (`LinkN`, field `kill`) | `New/Congruences` (53 files, 34,811 lines) | `exists_isRegularFamily`; `Selmer.exists_mFoldTwist_hasDivisibleSelmerLengthLe`; `Selmer.denominatorLe_clearingBound` | counterpart with existence stated as theorems; see 3.2 |
| VII, Step 22 | the record of 46 fields is inhabited | no record. `Data P` holds choices only; the propositions are theorems about every `D : Data P` | Theorems A, B, C | replaced |
| VIII, Step 23 | links; `core_gm`; windowed Landau step | `New/Reduction/MainInequality`, `OneSidedBound`, `Zeros/Criterion`, `Lib/Analytic/Landau`, `Lib/Analytic/QuadraticTwist` | `star_inequality`, `eventually_primeRemainder_le_rpow`, `LFunction_ne_zero_of_primeRemainder_le` (all READ in full) | same idea; no windows of scales; 158, 269 and 91 lines |
| VIII, Step 24 | imprimitive characters, modulus 1, functional equation | `OneSidedBound` (`grh`), `New/Main`, `Main` | `grh`, `zeros_on_line`, `zeta_zeros_on_line` (READ in full) | same |

Counts: of the steps of that account (there are 24), 10 have a counterpart of the same kind (2–8, 13, 19, 24), 7 have a counterpart with a restated or explicit statement (12, 16, 17, 18, 20, 21, 23), and 7 are removed or replaced by another argument (1, 9, 10, 11, 14, 15, 22).

One structural change bears on our earlier assessment. In the original, `core_gm` assumed an upper bound that was equivalent to its conclusion, and the question "why does the upper bound hold" was open (our remark on the exponent 1/2). Here the main inequality has no hypothesis beyond `D : Data P`; the upper bound is Theorem A with a stated proof path, and the exponent 1/2 is visibly $\log^6b/m$ with $m\ge\sqrt x$ in `OneSidedBound.lean`. The question becomes: are Theorems A and C, as stated, proved by arguments a specialist accepts. That is a question about about 190,000 lines of `New` and the parts of `Lib` they use.

### 3.2 The specialist list

| our point | where it lives here | did the statement change | easier to check here |
|---|---|---|---|
| 1. The upper bound consumed by the core inequality; why its error does not grow with the chain length | Theorem A in `New/Reduction/ShortAndEnough`; size: `weylNormSq_compositeLift_le` and `weylNormSq_restrictedChain_le` (`New/UpperBound/Size/ArchimedeanSize`); divisibility: `exists_err_gaugeLe_compositeLift` (`New/UpperBound/Divisibility/LocalDivisibility`); cancellation of the $m$ excesses: `mul_jetSize_sub_mainPrimeSum_sub_le`; per-prime losses: `allowedLoss`, `sum_allowedLoss_mul_log_le` | Yes. It is no longer a hypothesis. The error is $fa\log^3b$ in the size and in the sum of losses, with no factor $m$. Two stated reasons (READ, statements and head notes): the level $N$ is chosen in a window so that $m\,(s_\infty(a)-s_{\rm main})-a\log N\le32\,a\log b$; and at an inert prime pairing two a-places the chain "regains the predicted power of $p$, up to about one lift's loss" on the image of scaled Hecke operators applied once per lift, whose image has small colength. The allowed loss at $p=N$ is $2mfb$ (head note), which matches our earlier "slack of size $f\cdot m\cdot b$". | Yes: the two mechanisms are named lemmas with short statements. The proofs under them are `New/UpperBound` (35,318 lines) and `New/Derivatives` (12,391 lines); not read here. |
| 2. Selmer-length bound via congruences on a rank-3 unitary group, uniform in the prime | Not present in that form: no file or comment mentions a unitary group of rank 3 (text search). Its role is split between `New.exists_length_shaOdd_le` (`Lib/Cyclotomic/OddSha`: uniform in the prime, 2 included, by one integer $X$) and the denominator bound by Ribet's method to first order (`New/Congruences/FirstOrder/DenominatorBound`: `Selmer.denominatorLe_clearingBound`) | Yes. The head note of `DenominatorBound` says: "The bound counts local losses, class number, level, odd classes and congruences between the characters; the orders of the even classes, where Vandiver's conjecture lives, do not enter." The head note of `OddSha` says that for large $l$ a bound of this kind follows from the main conjecture of Mazur and Wiles and that only an upper bound for the length at finite level is proved (READ, head notes). Our earlier concern (a consequence beyond published results towards Vandiver) is addressed by this claim; whether the Lean statements bear it out is for the reading (pilot unit G049 covers `DenominatorBound`; see Part 4). | Yes: `Lib/Cyclotomic` is 3,760 lines with a five-step outline; the denominator bound is one unit. |
| 3. The cohomology window | `New.exists_length_shaOdd_le` | Yes: no window of scales. The bound is $\log X\le 4(N+t+3)^{27}\log2+\log h_E$ for all primes at once. `shaOdd` is a module of cocycles "modelled on the odd part of Ш¹"; "no comparison with Ш¹ is proved" (READ, head note). | Yes: one statement of 8 lines. Open for a reader: that `shaOdd` is the object the congruence argument needs, and the size of $X$ against the budget `D.denominatorBudget`. |
| 4. The norm row's kill claim, and existence of the twists | `New/Congruences/Selmer/TwistingTheorem` (`Selmer.exists_mFoldTwist_hasDivisibleSelmerLengthLe`), `GeneralTheorem`, `Descent`, `Count`; `New/Congruences/FitTwistsExist` (`exists_isRegularFamily`, `Selmer.exists_mFoldTwist_hasDenominatorsLe`) | Yes. Existence is a theorem for all data: "for all data `D` there is a family of `m`-fold twists, one for each prime ℓ and isomorphism ι ..., that is regular". The claim is a bound, not vanishing: Selmer groups of the first $m$ powers are "short", with `twistError` $e'_\ell=(4f+3)\,r\,v(\texttt{D.chosenGroupOrder})+2^{-\ell}$, and ratios of L-values have small valuation (READ, head notes). | Yes: the conclusion is stated in one file (`FitTwistsExist`, 333 code lines); the argument is `New/Congruences/Selmer` (16 files). |
| 5. Auxiliary prime pairs (`PairEx`) | The prime $d$: `Lib/Analytic/QuadraticTwist` (`zero_density_quadTwist`, `exists_entireL_quadTwist_ne_zero`), used in `Criterion`. The primes $p_0,p_1,N\equiv1\bmod q_2^2$ of prescribed size: `Lib/Analytic/Primes`, `New/Reduction/Data/Existence` | Yes. Box $\operatorname{Re}s\ge\beta=\tfrac12+9\delta$, $|\operatorname{Im}s|\le H$ (ours: $\operatorname{Re}s>1-\tfrac1{400}$); the count of bad primes up to $X$ is $O(X^{1-\delta/2})$; the proof "needs only the Pólya–Vinogradov inequality" and theta series, not Gallagher's or Thorner–Zaman's theorems (READ, head note). The head note cites Jutila 1975 and Heath-Brown 1995 for the known result. | Yes: 620 code lines, self-contained, five-step outline. The open comparison in our list (Gallagher 1970, Thm 7; Thorner–Zaman) no longer applies. |
| 6. Euler system with no L-value hypothesis | `Lib/Cyclotomic/Kolyvagin/DerivativeCocycles` (`OddPart.exists_isKolyvaginSystem`), `ReciprocityComponentBounds` (`OddPart.nsmul_component_eq_zero`, `OddPart.exists_detecting_points_component`), `Voronoi` (`OddPart.exists_isStickelbergerBound`) | Yes: the system is built from Gauss sums (Jacobi-type quotients), for characters $\mathrm{cyc}^{e+1}\psi$ of $G_{\mathbb Q}$, not from Kato's elements. In place of an L-value hypothesis there is an explicit nonzero integer $0<X\le2^{(N+e+3)^6}$ with a bounded divisibility of twisted Stickelberger sums (Voronoi's congruence) (READ, head note of `OddSha`). | Yes: classical setting (Stickelberger, Kolyvagin, Rubin); 5 files. |
| 7. Soulé-type bound at small primes; the H² bound (`LemmaK`) | `Lib/Cyclotomic/OddSha`: `OddPart.length_shaOdd_le_of_le_sq` (small $l$) and `length_shaOdd_le_of_sq_lt` (large $l$; the Kolyvagin step needs $l>N+e+3$) | Yes: "small primes are handled by a crude count of generators of the ray class group"; the same integer serves at all primes. No statement on $H^2$ of Tate twists or on K-groups was found (text search: K-theory is mentioned in 2 files, in prose). | Yes for the small-prime case. Whether an analogue of `LemmaK` is still needed somewhere was not determined (INFERRED: not needed, since the route through automorphy in ranks 3 and 4 is gone). |
| 8. "valuation ≥ gain", discharged with a zero map in one variant | `exists_err_gaugeLe_compositeLift`, clause (d) (READ); consumed in `ShortAndEnough.normalizedPoincare_mem_integralVectors` and `indexLe_of_mem_image_normalizedPoincare` (READ in full) | The statement is universal over twists, chain data and forms of a submodule $S$ of bounded colength, so it holds trivially for a lift that is zero; the guide says of the seesaw identity that "the theorem does not say that it is nonzero". No lemma in `New` states that a composite lift or a restricted chain is zero (text search). Non-vanishing enters elsewhere, and is used: injectivity of $\Theta_\vartheta$ on target forms (`lowerChainAtLevel_injective`) and Theorem B (the images of $\mathfrak p_s$ span $(1-4/b^2)d_T$ dimensions); `star_inequality` uses $n\ge d_T/2$ independent images. | Yes: the place where a zero map would make the argument empty is visible in 158 lines, and it is excluded by B and by injectivity, both stated theorems. Their proofs (`New/Spanning`, `New/Determinant/Chain`) are the things to read. |

Our former point 5 (the volume theorem at the boundary of compactified models) has no counterpart: this edition has no such models (3.1, Step 14).

### 3.3 `REFERENCES.md`: which citations were compared with sources (READ)

- "Only some of the citations were compared with their sources." 228 citations were part of the comparison: 66 compared with the place (theorem, section or page) confirmed; 35 with the place confirmed at second hand (table of contents, catalogue, citation in another work); 119 "work found, no place given"; 8 not compared, no place given.
- The citations of 122 other files were not part of the check; 68 of these files give places. They are listed at the end of `REFERENCES.md`.
- "places that were looked for and could not be confirmed were dropped."
- The file records the existence of a work and, for 66 citations, of the cited place. It does not record a comparison of a Lean statement with the cited theorem. `INDEX.md` gives, for each of 234 known results, the source and often a clause "Form here: ..." that says how the Lean statement differs. The column heading for the steps of the argument is "related work", not "source".
- `ATTRIBUTION.md` lists the declarations adapted from Mathlib (126 rows) with the Mathlib declaration and file.

For our edition: a citation may be repeated as "cited by the repository"; its state from `REFERENCES.md` should be carried along (compared / second hand / work found only / not checked). The 66 confirmed places are the only ones we may quote as places without our own check.

### 3.4 Background theories in `Lib` that are weaker forms (READ, `GUIDE.md` §1)

The guide: "`Lib` proves parts of several standard theories, often in a weaker form that suffices here and with its own definitions." These are the inputs a human reader must either check or trust:

| theory | theorem named by the guide | file with the overview | stated weakening or note | lines of the folder |
|---|---|---|---|---:|
| class field theory and duality | `artin_reciprocity` | `Lib/ClassField/Global/ArtinReciprocity` | own definitions | 23,657 |
| ℓ-adic and Hodge cohomology | `Variety.ellAdicCohom.woods_hole` | `Lib/Cohomology/WoodsHole` | a holomorphic Lefschetz formula | 20,590 |
| odd classes over cyclotomic fields | `exists_length_shaOdd_le` | `Lib/Cyclotomic/OddSha` | a model of the odd part of Ш; no comparison with Ш¹; no main conjecture | 3,760 |
| Galois representations of eigenforms | `GaloisRep.sphericalCompat_std` | `Lib/GaloisRep/Main/AllRanks` | "match the Hecke polynomials for most Frobenii only, up to each η > 0 (`GaloisRep.Attached`), local polynomials only kill and need not be characteristic, and no Weil–Deligne representation is built" | 19,133 |
| p-adic comparison | `Variety.ellAdicCohom.isCrystalline_and_linearFrob_rel` | `Lib/PadicComparison/CrystallineFrobenius` | | 11,766 |
| p-adic Hodge theory | `GaloisRep.local_clauses_of_trace_limit` | `Lib/PadicHodge/Limit/TraceLimit` | | 17,003 |
| Kisin modules | `Lift.KummerChart.JumpLattice.frame_theorem` | `Lib/PadicHodge/Kisin/FrameTheorem` | | (in PadicHodge) |
| Shimura varieties | `Variety.Model.exists_galois_rep` | `Lib/Shimura/Eigenspace` | moduli of abelian varieties | 29,422 |
| Siegel–Weil and Rallis formulas | | `Lib/SiegelWeil` | | 14,943 |
| a simple trace formula | | `Lib/Adelic/TraceFormula` | | (in Adelic, 27,345) |
| a Chowla–Selberg formula | | `Lib/CM/ChowlaSelberg` | | (in CM, 8,818) |
| primes in progressions | | `Lib/Analytic/PrimeNumberTheorem` | fixed modulus, smoothed sum | (in Analytic, 3,545) |
| the choice of $d$ | `exists_entireL_quadTwist_ne_zero` | `Lib/Analytic/QuadraticTwist` | "a weak density bound", from Pólya–Vinogradov | (in Analytic) |
| Weil representation and theta lifts | | `Lib/Weil` | | 34,175 |
| discrete series of U(p,q) | | `Lib/DiscreteSeries` | | 24,620 |
| polynomial representations of GL(n); GL(n) over finite and local fields | | `Lib/GLn`, `Lib/LocalGL` | Green's characters, labels | 17,918 |

Two kinds of risk sit here. (a) Encoding: the theories use the repository's own definitions (its own étale cohomology, Galois representations, automorphic forms as functions on adelic points), so "is this the standard object" has to be answered definition by definition, as in the original. (b) Sufficiency: a weakened statement is only useful if the place in `New` that consumes it needs no more; the consumption is checked by Lean, so a reader needs to check only that the weak statement is true as mathematics, which is less than the published theorem.

The guide also lists global settings that can change which instance a statement inside the development picks up (`Lib/Speed`: changed `simp` set, instance priorities, a synonym `IsVoid`), and says they cannot affect the five theorems, whose types are constants of Mathlib and of `Statements.lean`. For a reading this matters in one way: statements inside the development are read with those instances.

---

## Part 4. Reading plan, estimates and pilot

### 4.1 Units

`tools/make_units.py` forms units in the order of `CONTENTS.md` (New in the order of the argument, Lib by subject, inside a folder a file after the files it imports). Rules: at most 4,500 lines and at most 250 declarations per unit; a file is never split (no file exceeds 1,491 lines); a unit stays inside one section of `CONTENTS.md`; at a subfolder heading a new unit starts if the current one has 2,500 lines or more. `Statements`, `Main` and `New/Main` form the first unit.

Result: **143 units** (`units.json`: id, folder, role, section, files, lines, code lines, prose lines, declarations, theorems, number of spine files, titles). 57 units for New and the top files (192,036 lines), 86 for Lib (285,088 lines). Median 3,690 lines; largest 4,452; 11 units under 1,500 lines (ends of sections). Mean 3,337 lines and 167 declarations per unit.

| section | units | lines |
|---|---:|---:|
| Statements and final theorems | 1 | 103 |
| The theorem and its reduction (New/Reduction) | 3 | 6,153 |
| Derivatives of theta functions | 4 | 12,391 |
| Upper bound: a composite lift | 10 | 35,318 |
| Spanning: a second moment | 16 | 59,251 |
| Lower bound: the determinant | 6 | 21,707 |
| Lower bound: one lift | 5 | 17,323 |
| Lower bound: congruences | 10 | 34,811 |
| Supplement (New/Appendix) | 2 | 4,979 |
| Lib: Adelic 9, Analytic 2, CM 3, ClassField 7, Cohomology 6, Cyclotomic 1, DiscreteSeries 7, GLn 2, GaloisRep 5, General 9, LocalGL 3, PadicComparison 3, PadicHodge 6, Shimura 8, SiegelWeil 4, Weil 10, base 1 | 86 | 285,088 |

"Spine files" are the files named in section 1 of `GUIDE.md` and in the file column of the first two tables of `INDEX.md` ("The last step", "Steps of the argument"): 121 files, 72,285 lines, spread over 65 units.

### 4.2 Estimates before the pilot, from our earlier rates

Earlier rates (second pilot on the original release): about 0.3 million tokens per unit, for units of 2,911 lines and 171 declarations on average; 4.64 pages per 1,000 lines (500 words per page), or 6.81 + 0.002305·lines pages per unit; 0.85 pages per digest.

| quantity | scaling | value |
|---|---|---:|
| tokens, readers | by lines (103 per line) | 49 million |
| | by declarations (1,754 each) | 42 million |
| | per unit (0.3 million) | 43 million |
| long edition, pages | 4.64 per 1,000 lines | 2,210 |
| | regression per unit | 2,070 |

### 4.3 The pilot

Three units, each read by one reader under `pilot/READER_INSTRUCTIONS_GRH.md` (our reader instructions with the tools replaced by text tools: a manifest from the text parser, a name lookup, a coverage gate). Each reader read every file of its unit in full, wrote the section, digest and coverage file, rechecked 15 of its statements against the Lean text, and kept a log. The readers were separate agents started by this pass; their outputs are `pilot/G003.md`, `G138.md`, `G049.md` with `.digest.md` and `.cover.json`. All three pass the gate (every manifest declaration filed exactly once).

| | G003 (easy) | G138 (typical) | G049 (hardest-looking) | total |
|---|---:|---:|---:|---:|
| folder | New/Reduction: sizes, prime sums, Theorems A and B, main inequality | Lib/Weil/DualPair | New/Congruences/FirstOrder: `TraceRelations`, `RibetElement`, `DenominatorBound` | |
| files / lines / declarations | 8 / 3,207 / 247 | 8 / 4,189 / 191 | 3 / 2,735 / 80 | 19 / 10,131 / 518 |
| mean proof length (lines) | 7.0 | 11.9 | 19.5 | |
| numbered results / definitions | 66 / 16 | 108 / 30 | 44 / 12 | 218 / 58 |
| routine / not understood | 14 / 1 | 21 / 0 | 5 / 0 | 40 / 1 |
| section words without the log | 7,905 | 11,126 | 9,066 | 28,097 |
| pages (500 words) | 15.8 | 22.3 | 18.1 | 56.2 |
| **pages per 1,000 lines** | 4.9 | 5.3 | 6.6 | **5.55** |
| lines in the section file (long lines, one paragraph each) | 785 | 1200 | 600 | |
| digest words | 444 | 443 | 449 | |
| second check, faithful of 15 | 14 (1 "possibly stronger", undecidable from text) | 15 | 15 | 44 of 45 |
| docstring or head note differing from the Lean statement | 6 | 5 | 6 | 17 |
| external definitions opened | 58 | about 95 | not counted; about 12 predicates glossed from docstrings only | |
| tokens used by the reader | 333,016 | 411,965 | 351,496 | 1,096,477 |
| time | 15 min | 20 min | 17 min | |

One statement of G049 (`denominatorLe_clearingBound`, result G049.44) was compared with the Lean text a third time by this pass: faithful.

Compression: **5.55 pages per 1,000 source lines** (2,773 words per 1,000 lines), against 4.64 in the earlier pilot. All three sections are above the guide of 2,500 words per 1,000 lines. Reason given by the readers: glosses of external notions (about 2,200 of 9,066 words in G049; 58 and 95 external definitions opened in the other two). The source is denser in content per line than the original release: no wrappers, 1.9 declarations per numbered item overall (3.0 in G003, 1.4 in G049; 3.1 in the earlier pilot).

Cost: 108 tokens per source line; 365,000 per unit of the pilot's mean size (3,377 lines).

Difficulties recorded by the readers:

1. Automation hides steps. In `New`, size inequalities between the parameters are closed by `D.le_of_hasLogBound` with a default `grind` argument on exponents found by instance search (about 40 call sites in G003 alone); the exponents are not in the text. A reader can state the inequality and cannot reproduce its derivation without recomputing the exponents by hand. In G138 structure fields and matrix identities are closed by `simp`, `grind`, `aesop`.
2. Many external definitions per statement: Theorems A and B need about 12 each; `ribet_columns` has 12 hypotheses over external predicates.
3. Objects defined by choice (`divisibilityError`, the seesaw constant, characters and base points).
4. Coercions and conventions: a twist read as its tame character, a finite adelic point read as `(1, g)`, natural-number subtraction and truncated division in the definitions of the ranks, one letter with two meanings in one file (`O`).
5. Section variables: one statement of G003 may carry an instance hypothesis from a `variable` line that the text does not show at the declaration; the reader could not decide it without Lean. This is the one "possibly stronger" verdict.
6. No long unstructured tactic proof was met: the longest proofs in the three units (62 to about 110 lines) are commented step by step. No proof was left without a sketch.
7. Docstrings are close to the Lean statements and not equal to them: 17 differences in 218 results, mostly an omitted hypothesis (`0 < q`, finite moments, `C ≥ 0`) or a rounded constant ("between √x and 2√x" where the Lean exponent gives e²√x). None changes a main statement. So the prose cannot stand in for the Lean text; it does remove most of the work of finding out what a statement means (in G003 the docstring alone was an exact statement for about 52 of 67 results).

Faults of the pilot instructions, to repair before a full run:

- The rule "a statement that looks stronger than the literature goes under Not understood" made the reader of G003 file `star_inequality` there, although it stated it exactly with a proof sketch. For this source the main line is by nature not in the literature. New rule: such a statement is a result with a mark "no published counterpart known to the reader".
- External theorems used in proofs were opened as statements only (G003, G049) or cited from call sites and comments (G138). Rule needed: every external statement cited in a proof sketch is opened and its file given.
- The second check was done by the reader of the section. Our earlier pilots used a separate checker; the rate 44 of 45 is a self-check and should be read as an upper estimate.
- Counts in the logs for "docstring was exact" and "sketch rests on comments" are the readers' estimates. The proof-kind labels in the coverage file of G138 were assigned by a text heuristic.
- The length guide was exceeded in all three. A shared glossary of external notions (built once from `GUIDE.md` and the 702 lists "Notions from other files", then checked against definitions as units are read) would remove most repeated glosses.
- The manifest keys distinguish two declarations of one written name only by line (two cases in G003); namespaces are not resolved.

Findings of the pilot on the specialist list (from `pilot/G049.md`, Reader's log; the reader's statements, not rechecked here except G049.44):

- `DenominatorLe ι O e₀ Z β`: there is an operator Λ on Z with ‖ι det Λ‖ ≥ exp(−dim Z · #r · β) such that for every y integral at ι and orthogonal to the false lifts, Λ(pr_Z y) is integral at ι and pairs integrally with forms integral above ℓ.
- `denominatorLe_clearingBound` holds for every prime ℓ, with no L-value hypothesis, no class-group hypothesis and no hypothesis on even classes. Its hypotheses are: the twist is an auxiliary twist with ramification at most `twistError`, and Z is spanned by lift generators whose Selmer lengths are at most `twistError`. The class number and the bound for odd classes (the integer X of `exists_length_shaOdd_le`, with N = q₁d) enter inside `clearingBound`. Even classes occur in the predicate `IsPrimeTriangle` (`RibetElement`, line 298) and are discharged inside the unit (`DenominatorBound`, lines 587 to 597).
- Small primes ℓ ≤ r¹⁶ are treated by a separate term v_ℓ(N_*) in the error; ℓ ∈ {p₀, p₁} by tame-type local classes.

### 4.4 Estimates after the pilot

| quantity | basis | low | central | high |
|---|---|---:|---:|---:|
| readers, tokens | 108 per line; pilot spread 98 to 128 per line; smaller units cost more per line | 46 million | 52 million | 62 million |
| independent checker, 15 statements and all main results per unit | 0.08 to 0.12 million per unit | 11 million | 14 million | 17 million |
| glossary, assembly of both editions, short-edition writing, cross-check of top statements with the compact edition | | 8 million | 12 million | 16 million |
| **total tokens** | | **65 million** | **78 million** | **95 million** |
| long edition, pages | 5.55 per 1,000 lines; low = with a shared glossary and the 2,500-word guide enforced (4.4 to 4.6); high = density of G049 for all of New | 2,100 | 2,650 | 3,000 |
| numbered results / definitions | 21.5 and 5.7 per 1,000 lines | 8,500 / 2,300 | 10,300 / 2,700 | 12,000 / 3,200 |
| short edition, pages | see below | 180 | 250 | 350 |

The pilot raises the earlier estimates: tokens by about 5 to 20 percent (52 million against 42 to 49 million for the readers), long-edition pages by about 20 to 28 percent (2,650 against 2,070 to 2,210).

Short edition (the spine). Content: the statements, Theorems A, B, C and the main inequality with full proofs (Part 2 of this document is the skeleton); the steps of the argument (the 80 rows of the table "Steps of the argument" of `INDEX.md`, in the 121 spine files) each with its exact statement and a proof sketch; the background results stated and cited (the 234 rows of "Known results", each with the form proved here and the state of its citation). Estimate: spine files are 72,285 lines; at 40 percent of the long density, 160 pages; background statements at about 120 words each, 56 pages; setting, glossary and outline, 30 pages; total about 250 pages (range 180 to 350). A digest-only short edition (143 digests of 450 words) would be about 130 pages and is a by-product of the long edition.

For comparison: the earlier plan for the original release was 67,000 pages (long) and 4,150 pages (short) from 4,755 units.

---

## Part 5. Risks and recommendation

### 5.1 What cannot be learned without compiling

- The true dependency cone of the five theorems at the level of declarations, and so the list of unused declarations (README: "Several hundred of the more than 20,000 declarations are not used"). The text count of 456 names without a textual reference is a rough indication only: it misses declarations used through `simp` sets, instance search and generated names, and it counts as used a declaration cited only by another unused one. Consequence: a reading without the cone spends about 2 percent of its effort on unused declarations and cannot mark them. At file level everything is in the import cone of `Main`.
- Full names. The parser gives names as written; namespaces come from `namespace` lines and are not resolved; two declarations may share a written name.
- The elaborated statement: hypotheses included from `variable` lines, the instances chosen (the guide says the global settings of `Lib/Speed` can influence which instance a statement inside the development picks up), implicit arguments, coercions, default arguments proved by a tactic. One pilot verdict was undecidable for this reason.
- What automation proves: the content of a `grind`, `simp` or instance-search step is not in the text.
- Whether the files compile, and the axioms. The READMEs report a build without errors or `sorry`, the three standard axioms, acceptance by nanoda, con-leche and con-ron, and a Comparator run. This pass verified none of it and ran nothing.

If the owner later permits a build on an isolated machine, an export of the dependency graph would settle the first three points. The reading does not depend on it: the pilot reached 44 of 45 on text alone, and the one open case can be listed for a later mechanical check. The instruction stays: nothing from the repository is run.

Other risks:

- Encodings. `Lib` uses its own definitions of the standard objects (Part 3.4). A faithful reading states what the Lean text says; whether `shaOdd`, the Galois representations or the automorphic forms are the standard objects is a separate question, to be listed per theory.
- The prose of the source is written by an AI model and is not checked by Lean. 17 differences in 218 results were found. A reader who leans on a docstring will copy its omissions; the hypothesis check of the instructions is the control.
- Literature claims. Only 66 of the citations have a confirmed place; the sentences "known in the literature" are the repository's. Our edition should repeat them as attributed claims.
- The upper bound of the original (`core_gm`'s hypothesis) is now Theorem A with a proof path. A reading will show what the proof path says; it will not by itself decide whether the mathematics is right. The points of Part 3.2 remain the places for a specialist.
- The source may change or be withdrawn ("Research artifact. Not maintained"). Pin the commit (72fead10) in every section.

### 5.2 Which edition to read

Read `grh/` (the readable edition). Reasons, all measured: 90 percent of declarations have docstrings against 56; 11.5 comment lines per 100 proof lines against 0.4; head notes with glosses of external notions in 702 files; `INDEX.md`, `CONTENTS.md` and a glossary exist only for it; its `New` follows the order of the argument. The compact edition is four times shorter in lines and would cost perhaps a third in tokens, and its proofs would mostly yield no sketch (408 of 471 long proofs have no comment).

Use `grh-compact/` as a cross-check for the top level only: the data, Theorems A, B, C, the main inequality, the criterion, `grh` (its `New/Main.lean`, `New/Endgame/*`, `New/Data/*`; about 2,000 lines). Compare statement by statement, record the differences (Part 1.5 lists three), and report where the two editions prove different statements under the same letter. A line-by-line cross-check is not possible, since the file trees differ (74 common paths of about 800) and some steps use other arguments.

### 5.3 Licence and attribution

`LICENSE` is the Apache License 2.0; `NOTICE` (in each folder): "Copyright 2026 Anthropic, PBC", "This product is a rewriting of Levent Alpöge's Lean proof", `src/Statements.lean` and the names and types of the five theorems taken from that proof unchanged, some declarations adapted from Mathlib (`ATTRIBUTION.md`). This paragraph is a reading of the licence text, not legal advice.

A prose edition that restates the statements and proofs and quotes Lean statements should be treated as a derivative work. Under section 4 of the licence a distributed derivative must: (a) give recipients a copy of the licence; (b) state that the material was changed (here: that it is a prose account written from the Lean source, with the date); (c) keep the copyright and attribution notices of the source; (d) include a readable copy of the attribution notices of the `NOTICE` file. Section 6 gives no right to use the licensor's names except to describe the origin. What our edition should carry, on its title page or in a NOTICE of its own:

- "Derived from github.com/lsernau/grh-lean, folder grh/, commit 72fead10 (published 2026-11-25), Copyright 2026 Anthropic, PBC, licensed under the Apache License, Version 2.0", with the licence text or its URL and the text of the source's `NOTICE`.
- The credits as the source gives them: "The proof is Levent Alpöge's, with Claude"; the repository is a shorter rewriting produced by its author with colleagues at Anthropic and Claude; some declarations are adapted from Mathlib (Apache 2.0).
- A statement that the account is ours, written by AI readers under our instructions, is not endorsed by the authors of the source or by Anthropic, and what was changed (Lean text rendered as prose; short Lean statements quoted with file names).
- The status sentence of the source: machine checks only; no mathematician has read it through.

Internal use needs none of this; it applies when the edition is given to anyone else. Our own rule (copy nothing beyond short quoted statements with file names) is stricter than the licence and should stay, since it keeps the edition a reading and not a redistribution.

### 5.4 Recommended order of work

Concurrency: 16 agents, as 13 readers, 2 checkers and 1 coordinator; about 2 GB each, well inside the memory cap; every python call through `scripts/memcap.sh 8`. A reader takes 15 to 20 minutes per unit.

| stage | work | units | tokens | wall time at 13 readers |
|---|---|---:|---:|---|
| 0 | Repair the instructions (4.3); build the shared glossary from `GUIDE.md` and the "Notions from other files" lists; add to each manifest the import lines and the docstring-free declarations; fix the gate (elementary-facts table) | | 2 million | 1 hour |
| 1 | Top and reduction: units G001 to G004, with an independent check of every statement; compare with the compact edition's top level | 4 | 2.5 million | 1 hour |
| 2 | The rest of `New` in the order of the argument: Derivatives, UpperBound, Spanning, Determinant, OneLift, Congruences, Appendix | 53 | 20 million | 1.5 hours |
| 3 | Checker pass on stage 2 (15 statements and every main result per unit; all statements named in `GUIDE.md` and in the first two tables of `INDEX.md`) | 53 | 6 million | with stage 2 |
| 4 | Short edition, first draft: Part 2 of this document extended with the 80 steps, and the specialist list of Part 3.2 rewritten against what stages 1 to 3 found | | 5 million | half a day of editing |
| 5 | `Lib`, the theories with stated weakenings first: Cyclotomic, Analytic, GaloisRep, PadicHodge, PadicComparison, Cohomology, Shimura, ClassField; then SiegelWeil, Weil, Adelic, DiscreteSeries, CM, GLn, LocalGL, General | 86 | 31 million | 2.5 hours |
| 6 | Checker pass on stage 5; for each of the 234 known results, the statement proved here set beside the cited form and the state of the citation | 86 | 9 million | with stage 5 |
| 7 | Assembly of the long edition (glossary, index of Lean names, register of items not understood and of prose-versus-Lean differences); final short edition | | 5 million | |
| | **total** | **143** | **about 80 million (65 to 95)** | two to three working days including review between stages |

Stop points: after stage 1 (are the statements of the top level agreed between the two editions and our reading), and after stage 3 (rates from the checkers; if statements faithful fall below 97 percent, repair the instructions before `Lib`). Stages 1 to 4 alone (about 36 million tokens) give the short edition with `Lib` cited from `INDEX.md` instead of read; this is the smallest deliverable that answers the owner's question about the argument.

Recommendation: go, on the readable edition, in the staged order above, with the compact edition as a cross-check of the top level only, and with the earlier account of the original release kept as a separate, unreleased document (seven of its steps have no counterpart here).
