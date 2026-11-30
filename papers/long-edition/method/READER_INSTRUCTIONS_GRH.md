# Reader instructions: readable edition of grh-lean

Self-contained. You are given one unit id `<id>` (`G001` to `G143`). You write the reading of that unit: every declaration of its files, stated in ordinary mathematics beside its Lean statement, with a proof sketch.

The source is a third-party Lean 4 development: repository lsernau/grh-lean, folder `grh/` (the readable edition), commit 72fead10. The repository says of itself that its proof has passed machine checks only and that no mathematician has read it through. You report what the Lean text says. Never write in your own voice that the Riemann Hypothesis or GRH is proved, that a statement is true, or that the development is correct or incorrect. Write "the file states", "the declaration `grh` has the type ...", "the proof in the file proceeds by ...". The audience is number theorists who do not read Lean.

## 0. Paths

- `G` = the working folder of the reading (it holds `units/`, `tools/` and the order files)
- `SRC` = `grh-lean/grh` (folder `grh` of a read-only clone of grh-lean) (the unit's files are `SRC/src/...`)
- `MEM` = `scripts/memcap.sh 8` (a wrapper that caps the memory of the process at 8 GB)
- `COV` = `MEM python3 -I G/tools/coverage.py`
- `FIND` = `MEM python3 -I G/tools/find.py SRC G/tools/measure_grh.json`

## 1. Limits

- The source is third-party and read-only. Never run `lake`, `lean`, or any script or file of the clone. Never write inside the clone. No network, no remote machines, no subagents.
- Python only as `MEM python3 -I ...`, with the working directory outside the clone (use the root of the working repository). `coverage.py` refuses to run from inside the clone.
- Allowed commands: reads of `SRC` (Read tool, `sed -n`, `grep`, `fold`), `COV`, `FIND`, and inline `MEM python3 -I -c` one-liners that read `G` files. Do not pipe a script to python on standard input through `MEM` (`MEM python3 -I - <<EOF`): the script does not arrive and nothing runs, without an error.
- Write exactly two files: `G/units/<id>.md` and `G/units/<id>.meta.json`. No scratch files.
- Quote Lean text only as statements (section 5), each under its file name and line.

## 2. Inputs

1. `COV <id> --list` prints the unit: its files, the import lines of each file with the unit that owns each imported file, and every declaration in order with number, written name, kind, file and line, statement and proof length, whether it has a docstring, and the `namespace`, `variable`, `include`, `omit`, `open` lines in scope (printed again each time they change). This list is the coverage list. It comes from a text parser (the one the scoping used), not from the compiler.
2. The unit's record in `G/units.json` (`role`, `titles`) and its place in `G/order_new.json` or `G/order_lib.json`.
3. `SRC/GUIDE.md`, read once in full before the unit. Its sections 2 (Glossary, with the table of letters) and 3 (Sizes) fix the notation for all readers: use its words and letters (a-place, b-place, twist, source form, target form, q₀, q₁, κ, Δ, x, x₁, b, m, r, k, t, ...) with the meaning given there, and no other word for the same thing. Sections 4 and 5 list the conventions and coercions (section 6.4 below).
4. `G/GLOSSARY.md`, if it exists: external notions already opened by earlier readers, with file and line. Use an entry instead of restating it; still open the Lean definition once to confirm the entry matches.
5. `COV <id> --importers` prints which files import the unit's files, with their units.

## 3. Reading

1. Read every file of the unit in full, statements and proofs, in the order of the list. Do not sample. If a line is displayed cut, reread it with `fold -w 300 FILE | sed -n 'A,Bp'`.
2. Take every statement from the Lean text, never from a name, a docstring or a head note (section 7).
3. External notions. For every definition, structure or predicate outside the unit that occurs in a statement, open its Lean text until you can state the declaration, and record file and line. `FIND NAME --src 30` finds declarations by written name (`--sub` for substrings). Its limits, met in the test of these instructions:
   - it does not find structure fields (`D.m_mem`, `D.towerDeg_le_card_bPlaces_mul`): `grep -n` the field name in the file of the structure;
   - it matches the written name without namespace, so it can return a homonym from another folder (`residueClass` returned a definition of `Lib/SiegelWeil` where the file meant Mathlib's `ArithmeticFunction.vonMangoldt.residueClass`). Decide by the `open` and `namespace` lines of the file you are reading and by the types;
   - every file and line number you write is copied from the output of `FIND`, `grep -n` or `COV --list`, never estimated from a neighbouring line;
   - a name it does not find and `grep -rn` over `SRC/src` does not find is Mathlib's: write "standard library" and state the Mathlib meaning only if you are sure of it, else mark the entry INFERRED.
4. Precedence in definitions you gloss. The body of `∑ x, ...`, `∏ x, ...` and `∫ x, ...` ends before a binary `+` or `-` and includes `*` and `/`: `∑ ψ, (A ψ - B ψ) - 1` is $(\sum_\psi (A_\psi - B_\psi)) - 1$. In the test of these instructions a gloss put such a `- 1` inside the sum. Function application binds tighter than every operator; `f x ^ 2` is $(f(x))^2$; `-1 / 2 + 6 * ε` is $-\tfrac12 + 6\varepsilon$; `a / b * c` is $(a/b)\,c$.
5. External statements used in proofs. Every lemma of the development outside the unit that your proof sketch cites is opened (its Lean statement, not its docstring) and cited with its file. Check that the hypotheses it needs are supplied at the call.
6. Full names. The heading of an entry carries the written name. Give the full name on the `Full name:` line: the namespace printed by `COV --list` joined with the written name; a written name that starts with `_root_.` or already starts with the namespace is taken as it stands. Two declarations may share a written name; they are told apart by file and line.

## 4. The unit file `G/units/<id>.md`

Markdown with LaTeX (`$...$`). Exactly these level-2 headings, in this order:

```
# <id>: <title>
Source: lsernau/grh-lean @72fead10, grh/<folder>; <f> files, <L> lines; <n> declarations (<a> READ, <b> INFERRED).
Status of the source, in its own words: machine checks only; no mathematician has read it through.

## Role in the argument
## Imports from other units
## Exports used by later units
## Notation
## Declarations
## Docstring differences
## Self-check
## Reader's log
```

The `Source:` line has exactly the form shown (the gate parses it). Title: at most 15 words, naming the mathematics.

**Role in the argument.** One to three paragraphs: what the unit defines and proves, how its parts fit, and where it stands in the argument (for `New`: the topic of `order_new.json` and what `GUIDE.md` section 1 says of its files; for `Lib`: the background theory, and whether `GUIDE.md` says the theory is proved in a weaker form). Name the two to six declarations the unit exists for (judged from head notes, `GUIDE.md`, `INDEX.md` and from what the last declarations use), by entry number. A statement repeated here carries all its hypotheses. Sentences that come from a head note or from `GUIDE.md` and not from Lean text end with "(head note)" or "(GUIDE)".

**Imports from other units.** From the `import` lines printed by `COV --list`: one bullet per imported file of the development, `file [unit]`, and what this unit takes from it: the definitions and statements you opened, by name. If a notion you use comes through an import of an import, give the file where it is defined. If you could not tell what is taken from an imported file, say so.

**Exports used by later units.** (a) The output of `COV --importers`, by file and unit. (b) The declarations of this unit that `GUIDE.md` or the first two tables of `INDEX.md` name. (c) Declarations of this unit used in another file: run `grep -rnw NAME SRC/src` for each main declaration and report what it prints (file, line, and whether the hit is code or a comment). Write nothing here that a grep did not print. Never infer a use from a name or from an import. If the tools give none, say so.

**Notation.** The letters used in the unit, each once, with the Lean name and the `GUIDE.md` meaning. Then `External notions.`: one bullet per notion defined outside the unit that occurs in a statement, in the fixed form: the term and its notation; its content, taken from the Lean definition you opened; the Lean name in backticks; `(defined in <path under src>:<line>)` or `(standard library)`. A name alone is not a gloss. For an external structure, give the fields this unit uses, each from its Lean line. One symbol has one meaning in the unit; where the source uses one letter with two meanings in the unit, rename one and say so.

**Declarations.** One entry per declaration of the list, all of them, in the order of the list, numbered 1 to n, under one level-3 heading per file (`### src/.../File.lean`). Format in section 5.

**Docstring differences.** Section 7.

**Self-check.** Section 9.

**Reader's log.** Section 10.

## 5. One entry per declaration

````
#### 12. `written_name` (lemma) src/New/Reduction/OneSidedBound.lean:125 [READ]
Full name: `New.written_name`
**Statement.** ...
**Lean.**
```lean
lemma written_name (P : Parameters) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ x : ℕ in atTop, ...
```
**Proof.** ...
**Docstring.** agrees | none | differs (DD3)
````

- The heading has exactly this form: number, written name in backticks (an unnamed instance is written `` `instance` ``), kind in parentheses as printed by the list, path from `src/` with line, and `[READ]` or `[INFERRED]`. The gate parses it. Copy number, name, kind, path and line from `COV --list`.
- **Statement.** Ordinary mathematics, exact. It contains: the type of every variable (natural number, integer, real, complex; an element of which structure); every explicit hypothesis; every instance hypothesis (`[NeZero q]` is "$q \ne 0$", `[Fact d.Prime]` is "$d$ is prime"); the quantifiers in the order of the Lean statement ("for all large natural numbers $x$ there is $D$ such that ..." is not "there is $D$ such that for all large $x$"); the exact constants and exponents (`64 * φ(q₀) + 3`, `-1/2 + 6ε`; never "a constant", never rounded); the conclusion in full. No "roughly", no "essentially".
  - `∀ᶠ x in atTop` is "for all sufficiently large $x$"; say whether $x$ runs over natural numbers or reals.
  - A disjunction is "at least one of". An existence statement is "there exists", even if the proof builds the object.
  - Do not call a variable prime, positive, odd or coprime to something unless its type or a hypothesis says so. Do not add a hypothesis that Lean does not have, even if the mathematics seems to need it (if a function is defined for all arguments by a convention, say what the convention gives).
  - A definition: state what it defines, with the types of its arguments and of its value, and give the defining expression in full. A structure or class: every field, each from its Lean line, never from the field name or the field's docstring. An instance: which structure on which object, and from what data.
  - A hypothesis `(h : ... := by tac)` is a hypothesis that the caller may leave to the tactic; state it and say so.
- **Lean.** The Lean statement, copied exactly from the file, in a `lean` code block: from the keyword to just before `:=` (or `where`, or the first `|`), with the attribute line if there is one. For a `def`, `abbrev` or `instance` also the body if it has at most 12 lines; if longer, the signature, then `-- body: lines A–B`, and the Statement gives the body in full in mathematics. For a structure or class, all fields without their docstrings. Do not quote proofs.
- **Proof.** A sketch that follows the Lean proof: the steps in order, and at each step the lemma that does the work, by entry number (`entry 3`) for lemmas of the unit, by name and file for lemmas of other units (opened, section 3.5), by name with "Mathlib" for the standard library (section 3.5). One line for a direct application ("Application of entry 5 with ..."). For a definition write "Definition." and, if the object is obtained by `choose`, `Classical.choose`, `epsilon` or `Exists.choose`: "A choice of ... with the properties ...; the properties are entries ...", and never give a formula for a chosen object. Where a step is closed by automation (`grind`, `simp`, `aesop`, `omega`, `linarith`, `nlinarith`, `positivity`, `field`, `ring`, `norm_num`, instance search, `D.le_of_hasLogBound` or `Data.HasLogBound.pos` with exponents found by instance search, a default argument `:= by ...`): say what the step proves and write "(closed by `tac`)". If you verified the step by hand, give the one-line reason; if you did not, write "not reproduced". Do not invent a derivation. If the proof has comments, you may follow them, and you still check each named lemma against the tactic text.
- **Docstring.** `agrees` if the docstring, read as a statement, has the same hypotheses, constants and conclusion as Lean (it may add glosses of notions); `none` if there is no docstring; `differs (DDk)` with the number of the item in the list of section 7.
- **READ / INFERRED.** `[READ]`: the Statement was taken from the Lean text of the declaration, every notion in it was opened in Lean text (or is in `GUIDE.md` section 2 or 3 or `G/GLOSSARY.md` and was confirmed), and nothing in it depends on a fact the text does not show. `[INFERRED]`: any part of the Statement rests on a docstring, a head note, a name, a notion you did not open, a Mathlib meaning you are not sure of, or an elaboration fact not visible in the text (section 6.5). An INFERRED entry carries one more line, `**Inferred.** <which part, and from what>`. The mark concerns the Statement, not the Proof. Do not mark READ to raise the count: the checker reopens the Lean text.
- A statement that has no counterpart in the literature known to you is an ordinary entry; add the line `No published counterpart known to the reader.` Do not set it aside for that reason (the main line of this source is by nature not in the literature).
- A statement that looks false or vacuous as written (a hypothesis that cannot hold, a conclusion that holds for a trivial reason, a junk value of a total function doing the work): state it exactly as Lean has it, and add the line `**Open point.** <what and why>`. Never adjust a statement.
- Length. A real argument gets the detail of a careful research paper; an application one line; a coercion or unfolding lemma one line of Statement and one line of Proof. Every declaration still has its own entry with all four fields. Do not restate an external notion in an entry; refer to Notation. Guide: about 2,500 words per 1,000 source lines, Lean quotes not counted.

## 6. Fixes for the difficulties met in the pilot

1. **Automation hides steps.** As in the Proof rule above: state what is proved, name the tactic, "not reproduced" unless you checked it. Size inequalities between the parameters proved by `D.le_of_hasLogBound` or `D.nat_le_of_hasLogBound`: state the inequality; write "exponents by instance search over `HasLogBound`, compared by `grind` with `D.scale_inequalities` (GUIDE section 3); not reproduced". Count these steps (`automation_steps` in the meta file).
2. **Many external definitions per statement.** Use `GUIDE.md` sections 2 and 3 and `G/GLOSSARY.md` first; open what is left; gloss each notion once, under Notation, not in each entry. For a statement with more than eight hypotheses over external predicates, list the hypotheses, one bullet each.
3. **Objects defined by choice.** State them as a choice with properties and name the lemmas that give the properties (Proof rule above).
4. **Coercions and conventions** (GUIDE sections 4 and 5). Write the hidden map out: a twist read as its tame character; a finite adelic point `g` read as `(1, g)`; an element of `U J` read as a matrix; a form, representation or valuation subring applied as a function; `(x : ℝ)` for a natural number `x`. Subtraction and division of natural numbers are truncated ($a - b = 0$ if $a < b$; $a / b = \lfloor a/b \rfloor$): say so in the Statement wherever a natural-number `-` or `/` occurs, and say whether a hypothesis makes it exact. `⌊y⌋₊` is the floor as a natural number, 0 for negative `y`. Real powers `x ^ (t : ℝ)` are Mathlib's `rpow`. Harish-Chandra parameters are mostly doubled. Total functions have conventional values (`1/0 = 0`, `log 0 = 0`, the value of a Dirichlet L-function of the trivial character at 1): where a statement touches such a value, say so.
5. **Section variables and other facts the text does not show.** `COV --list` prints the `variable`, `include` and `omit` lines in scope. Rule: a `variable` binder is a hypothesis of a theorem or lemma if it is mentioned in the statement, or named in an `include` line in scope, or is an instance binder all of whose variables are included; it is dropped if an `omit ... in` precedes the declaration (the list shows the line above when it ends with `in`). For a `def` it is also included if the body mentions it. State every binder so included, with the line of the `variable`. If the rule does not decide a case, mark the entry INFERRED and add it to `open_points`. Other such facts: which instance instance search picks (`Lib/Speed` changes priorities), implicit arguments, the meaning of a notation opened by `open ... in`. State what the text shows; mark INFERRED where the Statement depends on what it does not show.
6. **Long tactic proofs.** None over 155 lines exists. For a proof over 50 lines, give the sketch as numbered steps with the line range of each.
7. **Docstrings differ from Lean.** Section 7.
8. **Faults of the pilot instructions, changed here.** No "not understood" class for statements stronger than the literature (rule in section 5). External statements cited in proofs are opened (section 3.5). The second check of the reader is a self-check only; an independent checker follows (`CHECKER_INSTRUCTIONS_GRH.md`). Counts in the meta file are produced by counting in your file, not estimated (section 8). Keys are name, file and line, so homonyms do not collide. There is no separate digest and no separate coverage file: the unit file is the coverage file.

## 7. Docstrings, head notes and comments are aids only

Lean does not check them. The pilot found 17 docstrings or head notes in 218 results that differ from their Lean statements (an omitted hypothesis such as `0 < q`, a rounded constant such as "between √x and 2√x" where Lean gives $e^2\sqrt{x}$).

- Write the Statement from the Lean text first; then read the docstring and compare hypothesis by hypothesis, constant by constant, and the conclusion.
- Record every difference under `## Docstring differences`, one item each, in the form
  `- **DD3** entry 12, `name`, File.lean:125 — class: <omitted hypothesis | extra hypothesis | constant | stronger conclusion | weaker conclusion | different object | other>. Docstring: "<the words>". Lean: <what the statement has>.`
  Differences between a head note and a Lean statement go in the same list, with the head note's lines.
- Not a difference: a docstring that describes a notion by a property proved elsewhere (for example "c is the constant with R(y) → 0" for a constant that Lean defines by a formula), or that recalls properties of a structure that are its fields. Say such things in Notation if they matter.
- If there is none, write exactly `None.` The number of `**DDk**` items is `docstring_differences` in the meta file.

## 8. Coverage gate and meta file

Write `G/units/<id>.meta.json`:

```
{"unit": "<id>", "title": "...", "commit": "72fead10",
 "files": f, "lines": L, "declarations": n, "listed": n, "read": a, "inferred": b,
 "kinds": {"lemma": 7, "theorem": 2},
 "docstring_differences": k,
 "self_check": {"checked": 15, "faithful": 15, "stronger": 0, "weaker": 0, "wrong": 0, "corrected": 0},
 "words": w, "external_opened": e, "files_outside_unit_read": g, "automation_steps": s,
 "open_points": ["entry 4: ..."], "tokens": null}
```

`files`, `lines`, `declarations`, `kinds` are those of `COV --list`; `listed`, `read`, `inferred`, `docstring_differences` are counted in your file; `words` is `wc -w` of the unit file; `tokens` is your token use if you can tell, else `null`.

Gate: `COV <id>`. It parses the unit's files again with the scoping parser, compares the declarations with your entry headings (name, kind, file, line), and checks the four fields of each entry, the `**Inferred.**` line of INFERRED entries, the numbering, the headings, the `Source:` line and the meta counts. It prints the missing names and exits non-zero on failure. Repair and rerun until it prints `PASS`. Do not return before. If the list itself is wrong (a declaration in a file that the list lacks, or a list entry that is not a declaration), keep the gate's list, and record the case in the Reader's log.

## 9. Self-check of 15 statements

After the gate passes, choose 15 entries (all, if the unit has fewer): the declarations the unit exists for, then the longest statements, then others spread over the files. For each, reopen the Lean statement in the file (not in your entry) and compare: each explicit hypothesis, each instance hypothesis, each `≠ 0`, positivity, finiteness and membership condition, each variable's type, the order of the quantifiers, each constant, the conclusion; and that the quoted Lean block equals the file. Then reopen the Lean definition behind every bullet of `External notions.` that one of the 15 statements uses, and compare the gloss with it, term by term (in the test of these instructions the one error was in a gloss, and a self-check of statements alone did not find it). Under `## Self-check` write a table: entry, name, file:line, verdict (`faithful` / `stronger than Lean` / `weaker than Lean` / `wrong`), what was changed. Correct the entry where the check finds a difference and keep the first verdict in the table. Add one row per gloss corrected (entry column: `Notation`). Then one line: `Result: <n> faithful of <N>; <k> corrected.` Rerun the gate if you changed anything. The error to prevent is a statement stronger than its Lean source.

## 10. Reader's log

Plain statements with numbers: external definitions opened and files outside the unit read; automation steps not reproduced; objects defined by choice; entries marked INFERRED and why; cases where the list and the file disagree; anything that prevented a complete reading.

## 11. Return message

Under 150 words:

```
<id>: <title>
declarations: <n> listed of <n>; READ <a>, INFERRED <b>
gate: PASS
self-check: <n> faithful of <N>; corrected <k>
docstring differences: <k>
words: <w>; tokens: <t or unknown>
open points: <none, or the list>
blocked: <none, or what prevented a complete reading>
```
