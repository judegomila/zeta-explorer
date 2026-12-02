# STYLE: conventions for the writers of the argument edition (at the time of writing called the short edition)

Read with `OUTLINE.md` (what each part must state, takes and exports) and `tex/preamble.tex` (macros). A writer produces one file `tex/pNN.tex` (or `front.tex`, `inputs.tex`) and nothing else. No `\usepackage`, no `\newcommand`, no `\documentclass` in a part; a missing macro is requested from the editor of the preamble.

## 1. What the paper is, and sentences that are not written

1. The paper is an exposition of the folder `src/New` of a Lean 4 development (lsernau/grh-lean @72fead10, readable edition). Its authors state that the proof "has passed machine checks only" and that "no mathematician has read it through". The paper reports what the Lean statements say and how the Lean proofs proceed.
2. Never state, in the paper's own voice, that the Riemann Hypothesis, the generalised Riemann Hypothesis or any statement about zeros of L-functions is proved, holds or is true. Write: "the declaration `grh` has the type …", "the Lean kernel accepted the statement …", "the file derives …". The same holds for intermediate results that look stronger than the literature: they are "Theorem (Lean: name)", meaning that the kernel accepted that statement.
3. Do not state that the development is wrong, doubtful or correct. No assessment of plausibility. Where a reader would ask whether an argument can work, state what the Lean statement says and stop.
4. No praise and no marketing words (remarkable, elegant, powerful, deep, striking, breakthrough, novel, surprising, key insight, crucially, of course, clearly). No first person narrative of how the text was produced ("we read", "the reader found", "this pass"); the mathematical "we" is allowed in proofs ("we choose a basis"). No sentence about tools, agents, tokens or checks of the reading process. The unit numbers G0NN and entry numbers do not appear in the paper (they may stand in TeX comments).
5. Literature. A source is given as "cited by the repository" (head notes, `INDEX.md`). Do not write that a Lean statement is, equals or generalises a published theorem unless the reading compared them; `REFERENCES.md` confirms the existence of a cited place for 66 citations and no comparison of statements. Head-note sentences of the kind "this is known" are either left out or quoted inside `\notread{…}`.

## 2. Sources and their order of authority

1. The Lean text (file under `grh-lean/grh/src`, read only; never run `lake`, `lean` or any script of that folder).
2. The unit reading `G0NN.md`, corrected by its checker report `G0NN.check.md`: every item under "To repair" is applied before the entry is used. The corrections known at the time of the outline are listed part by part in `OUTLINE.md`; the writer still reads the checker reports of the units of the part.
3. `GLOSSARY.md` for words and letters; its section 12 lists where `GUIDE.md` differs from the Lean text. The Lean text wins.
4. `GUIDE.md`, `INDEX.md`, head notes and docstrings: for orientation. A sentence taken from them and not from a Lean statement that was read goes inside `\notread{…}`.

Entries marked `[INFERRED]` in a reading, and the points listed in section 14 of `OUTLINE.md`, are reopened in the Lean file before they are stated; what cannot be settled from the text is stated inside `\notread{…}` with the reason in a TeX comment.

## 3. Labels and cross-references

1. Every label of a part PN begins with a type prefix and `pN-`: `sec:pN` (set by `main.tex` for the part itself), `ssec:p3-kernels`, `thm:p3-…`, `lem:p3-…`, `prop:p3-…`, `def:p3-…`, `rem:p3-…`, `eq:p3-…`, `tab:p3-…`. The file `inputs.tex` uses `p0-`, `front.tex` uses `fr-`. A writer refers to labels of this kind only inside the own part.
2. Every numbered statement that states a Lean declaration carries the shared label `lean:<name>`. It is set by the macro `\lean{name}{file}`, placed directly after `\begin{theorem}` (or after the optional title): 

   ```latex
   \begin{theorem}[Theorem C]\lean{Data.integral_forms_long}{New/Determinant/Twist/LongForms}
   ```

   `<name>` is the full Lean name of the line "Full name:" of the unit entry without the leading `New.` (so `Data.integral_forms_long`, `Parameters.q₁`, `HeightLe.nonneg_of_one`, `star_inequality`, `Selmer.DenominatorLe`, `grh`). Unicode subscripts and Greek letters are kept as in Lean; the preamble declares them. `file` is the path under `src/` without `.lean`. A part may add its own label after it (`\label{thm:p7-C}`); both then point to the same statement.
3. A result of another part is cited only through the shared label: `Theorem~\leanref{Data.integral_forms_long}`, or `\leancite{Data.integral_forms_long}` for "name (number)". Never cite another part by `thm:pN-…`, by page or by "the previous part". A reference to a label that does not yet exist compiles to "??"; it must be a name listed under EXPORTS of the other part in `OUTLINE.md`. If a needed result is not listed there, ask the editor; do not restate it as a numbered statement of your own.
4. One Lean declaration has one numbered statement in the whole paper: the part that lists it under MUST. Other parts may recall its content in running text ("by Theorem~\leanref{…}, for every …") and must then repeat it exactly.
5. Several Lean declarations in one numbered statement: `\lean{…}{…}` for the first and `\leanalso{…}{…}` for each further one (each sets its own `lean:` label). Use this for a lemma with its immediate corollary, not to hide hypotheses.
6. Definitions made in Lean by `choose`, `Exists.choose` or `epsilon` are stated in the environment `choice`: "Choice (Lean: name). Fix … with the properties (i)–(iii) of Lemma …". Never give a formula for a chosen object.
7. Statements taken from `src/Lib` are stated once, in `inputs.tex`, in the environment `libinput` with `\lean{name}{file}`; parts cite them by `\leanref`. A part does not restate a library statement as its own lemma. A library definition that a part needs is glossed in running text at its first use ("a descent pair (`DescentPair`): …") with the file in `\leanfile{…}`.
8. Mathlib statements are cited by name in `\leanname{…}`; their content, if stated, is inside `\notread{…}` (the Mathlib source is not in the clone).

## 4. Statements

1. A numbered statement agrees with the Lean statement exactly: every hypothesis (including instance hypotheses that restrict the statement, such as `[NeZero N]`, `[Fact p.Prime]`, `[HasPrimitiveRoot5040 E]`, `[WeilData E]`, and hypotheses carried by `variable` lines), the order of quantifiers, every constant and exponent, and the position of terms relative to sums, products and divisions. Check the precedence in the Lean text: `∑ x, f x - 1` has the −1 inside the sum only if the brackets say so; `a / b * c` is `(a/b)·c`.
2. Order of quantifiers is written out. "There is c such that for every twist ϑ there is Ψ such that for every φ" is not shortened to "for suitable c, Ψ". "For all sufficiently large x" (`∀ᶠ x in atTop`) is kept distinct from "for all x".
3. Conventions of Lean and Mathlib that change the meaning are stated where they occur, once per statement: subtraction and division of natural numbers are truncated; `x / 0 = 0`; `Real.log` of a non-positive number; `Real.rpow`; `tsum` of a non-summable family is 0; `Nat.floor` of a negative number is 0; a real power versus a natural power.
4. Hypotheses are listed as a numbered list when there are more than three; the conclusion follows after "Then". Names of hypotheses in Lean (`hθ`, `h_inj`) are not reproduced.
5. Each statement says which objects are data and which are found: "for the data `D`", "for every m-fold twist ϑ", "there exist a real C > 0 and …".
6. Notation: only the macros of `preamble.tex` for the letters of the glossary (`\hmain`, `\remn`, `\Th{\tw}`, `\nP{\gamma}`, `\Phia`, `\gain[\ell]`, …). One word, one meaning, as fixed in `GLOSSARY.md`: source form, target form, determinant, b-place, regular family, descent pair (not column, row, volume, thick, fit, auxiliary pair). Letters with two uses in the source (Φ, ι, ϱ, ψ, θ, G, κ, s, d, N, Ω, p) are disambiguated as the glossary prescribes: the twist is `\tw` (ϑ); an element of `\Gbar` is γ, not s; the dimension of the target forms is `\dimT`; `D.chosenGroupOrder` has no letter; the algebraic closure of ℚ is `\OmAlg`, not Ω; a pair is 𝔭 or (ν, z) where a prime p occurs.
7. The error terms keep their Lean form: `f·a·(log b)^3`, not "O(fa log³ b)". No O-notation and no "≪" for statements; they may appear in a remark that says what the bound amounts to.
8. Lean code is not quoted in the paper, except: the four propositions of `Statements.lean`; the fields of the structures `Parameters`, `Data`, `TwistedLattice` (as tables of name and meaning); and single names in `\leanname{…}`. A statement is given in mathematical notation.

## 5. Proofs

1. Level: a careful paper for a number theorist. A proof gives the main steps in order, names the lemma used at each step (by `\leanref` or, for a lemma of a table, by `\leanname`), and says where each hypothesis is used. Routine verifications are named and left out: "an exchange of two finite sums", "a computation with block matrices", "positivity of each factor".
2. A proof follows the Lean proof. If the Lean proof is by a different route than the one a reader expects, say which route the file takes. Do not replace the argument by another one, and do not fill a step with an argument that is not in the file; if a step is closed by automation and the reading did not reproduce it, say "the file closes this step by `grind` (not reproduced here)" in a footnote-free parenthesis. Count such steps sparingly: one sentence, no list of tactics.
3. A proof ends where the Lean proof ends. No remark that the proof "shows more".
4. Size inequalities between the numbers of the data. In Lean they are closed by `Data.le_of_hasLogBound` with exponents found by instance search and a default `grind` argument; the exponents are not in the text. Write the inequality itself and the mark `\LOG`: "since $4/b^2\le 1/2$ \LOG". P1 explains the mechanism once (section 1.4); no other part explains it. Where the comparison is easy to see from the scale inequalities, add the one-line reason.
5. Budget: a proof of a MUST statement takes between three lines and one page. A statement whose proof in the file is a one-line application of another statement gets "Proof. By Theorem … applied to …". A statement whose Lean proof exceeds 80 lines gets its steps as a numbered list.
6. What cancels is said explicitly where it happens (the gains against log c_B; the main amount in the main inequality; c₁; the m excesses against a·log N).
7. Non-vanishing. Where a statement holds trivially for a zero object (a composite lift, a period), say so in a remark and name the statement that supplies non-vanishing (`Data.lowerChainAtLevel_injective`, `Data.enough_forms`, `carrierForm_ne_zero`, `twistFactor_ne_zero`, `periodLift_injective`, …). Where a constant is not shown nonzero or not computed (κ of the one-square identity, C of the exchange identity), say so with the statement.

## 6. Long families of auxiliary lemmas

1. A family of lemmas that serve one numbered statement (calculus rules, instances of `HasLogBound`, coordinate lemmas, bookkeeping of indices, equivariance and measurability lemmas) is summarised in a table, not in numbered statements. The table has the columns: Lean name (`\leanname`), statement in one line (exact, with its hypotheses, or "under the hypotheses of Lemma …"), used in. Use `longtable` with `booktabs` rules; label `tab:pN-…`; a caption that names the file(s). The table is introduced by one sentence saying what the family is for.
2. A lemma of a table has no `lean:` label and is cited in the same part by `\leanname{…}` with the table reference. If another part needs it, it is promoted to a numbered statement (tell the editor, who adds it to EXPORTS).
3. Instances and one-line definitions (`abbrev`, coercions, `simp` lemmas, `deriving` clauses) are not listed one by one: one sentence gives their number and kind ("the file has 23 further instances of `HasLogBound`, for the numbers …").
4. Every Lean file of the part is named at least once, with its title from `CONTENTS.md`, at the beginning of the subsection that treats it, in the form "File `\leanfile{New/…}` (n lines)". This is how a reader finds what was summarised.
5. Per subsection, the share of the budget: about 60% statements and definitions, 30% proofs, 10% tables and orientation. A part that cannot state all MUST results within its budget reports this; it does not drop hypotheses to save space.

## 7. Structure of a part file

1. `main.tex` sets `\section{title}\label{sec:pN}`. The file `pNN.tex` starts with one paragraph (at most 150 words) that says what the part contains, which files it covers and what it exports, followed by a paragraph "Taken from other parts" listing by `\leanref` the results of the TAKES list that are used. Then the subsections of `OUTLINE.md`, in that order, with `\subsection{…}\label{ssec:pN-…}`.
2. No `\section`, no `\part`, no `\appendix`, no `\tableofcontents`, no bibliography commands in a part. References to the literature are given in running text as "cited by the repository: Author, short title, year"; the editor collects them.
3. Theorems A, B, C, the main inequality, the criterion and `grh` keep these names in optional titles: `[Theorem A(a)]`, `[Theorem A(b)]`, `[Theorem B]`, `[Theorem C]`, `[Main inequality]`, `[One-sided criterion]`.
4. Displayed formulas that are cited get `\label{eq:pN-…}`; others are unnumbered (`\[ … \]`). No `eqnarray`; use `align` and `aligned`.
5. Each part compiles alone inside `main.tex` with the other parts absent (the placeholders of `main.tex`), without errors and without overfull boxes above 5pt. Compile with `pdflatex` twice, with an output directory outside the repository if build files are not wanted; do not commit or push.
6. Language: British or American spelling, one of them, American by default (as in the source). Plain technical sentences. Present tense. "The file states", "the proof uses", "Lean accepts".

## 8. The mark `\notread`

1. `\notread{text}` prints the text between two small circles. It marks every sentence, clause or formula that is stated from a head note, a docstring, `GUIDE.md`, `INDEX.md` or a reader's recollection of Mathlib, and not from a Lean statement that was read. `front.tex` explains the mark once.
2. Typical uses: the description of what a chosen object "is" beyond its stated properties; the weaker-form sentences of the guide about `Lib`; the content of Mathlib declarations; the roles "used in …" taken from head notes; the expansion of a definition that was located and not opened (GLOSSARY entries marked [PART] or [DOC]); statements of the readings marked INFERRED that could not be settled.
3. A numbered statement that states a Lean declaration is never wholly inside `\notread`: if the Lean statement was not read, it is not stated as a numbered statement; it is cited by name.
4. The mark is not used for the writer's own summaries of statements that were read; those must be exact or be worded as summaries ("in outline", "up to the constants of Theorem …").

## 9. Check list before a part is handed in

- Every MUST name of `OUTLINE.md` has a numbered statement with `\lean{…}{…}`, or the editor was told why not.
- Every statement was compared once more with the Lean text: hypotheses, quantifiers, constants, exponents, precedence.
- Every "To repair" item of the checker reports of the part's units is applied.
- Every reference to another part is `\leanref`/`\leancite` to a name in that part's EXPORTS.
- No sentence states in the paper's voice that a statement about zeros is proved; no praise words; no narrative of the process; no unit numbers in the text.
- Every head-note or docstring sentence is inside `\notread{…}` or removed.
- Page count within two pages of the budget.
