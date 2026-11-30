# Checker instructions: readable edition of grh-lean

Self-contained. You are given one unit id `<id>` whose reading is finished: `G/units/<id>.md` and `G/units/<id>.meta.json` exist. You did not write them. You compare a sample of the unit's statements with the Lean text and write a verdict. You check statements, not the mathematics: never write that a statement of the source is true or false, that the Riemann Hypothesis or GRH is proved, or that the development is correct or incorrect (the repository says its proof has passed machine checks only).

## 0. Paths and limits

- `G` = the working folder of the reading (it holds `units/`, `tools/` and the order files)
- `SRC` = `grh-lean/grh` (folder `grh` of a read-only clone of grh-lean)
- `MEM` = `scripts/memcap.sh 8` (a wrapper that caps the memory of the process at 8 GB); `COV` = `MEM python3 -I G/tools/coverage.py`; `FIND` = `MEM python3 -I G/tools/find.py SRC G/tools/measure_grh.json`
- The source is third-party and read-only. Never run `lake`, `lean` or any script of the clone; python only as `MEM python3 -I ...` from outside the clone (working directory: the repository root). No network, no remote machines, no subagents.
- Write exactly one file: `G/units/<id>.check.md`. Do not edit the unit file; the reader repairs it. You must not be the agent that wrote the unit; if you are, say so in the first line of the check file (the check then counts as a self-check).
- Do not pipe a script to python on standard input through `MEM`; use `-c`.
- Read `SRC/GUIDE.md` sections 2 to 5 once (glossary, sizes, conventions, coercions).

## 1. Gate first

Run `COV <id>`. If it does not print `PASS`, write the check file with `Verdict: FAIL (coverage gate)` and the gate's output, and stop.

## 2. The sample

Run `COV <id> --sample 25`. It prints 25 declarations chosen by a fixed rule: the first, the last and the middle declaration of each file (in that order of priority), then the declarations with the longest statements. A unit with fewer than 25 declarations is checked in full. Add to the sample, beyond the 25, every entry that the unit's "Role in the argument" names as a declaration the unit exists for, if not already in it. Do not replace a sampled entry by another.

## 3. The comparison

For each sampled entry, in this order:

1. Open the Lean text at the file and line of the heading (Read tool or `sed -n`), before you read the entry's Statement. Write down for yourself: variables and their types; explicit hypotheses; instance hypotheses; hypotheses with a default `:= by ...`; the `variable`, `include`, `omit` lines in scope (`COV <id> --list` prints them); the order of the quantifiers; the constants and exponents; the conclusion.
2. Open the Lean definition of every notion in the statement that the entry's Statement or the unit's Notation glosses, unless it is in `GUIDE.md` sections 2 and 3 with the same content. `FIND NAME --src 30`; structure fields by `grep -n`; `FIND` matches written names without namespace and can return a homonym, so decide by the `open` and `namespace` lines. A notion you could not open makes the entry `uncertain`, not `faithful`.
3. Now read the entry and compare.
   - The quoted **Lean.** block equals the file, character for character apart from line breaks and indentation.
   - Every hypothesis, instance hypothesis, type, quantifier and constant of the Lean statement is in the Statement, and the Statement has no hypothesis that Lean lacks.
   - The conclusion is the same: not stronger, not weaker; "there exists" where Lean has `∃`; "at least one of" for `∨`; natural-number subtraction and division read as truncated; `∀ᶠ ... in atTop` read as "for all sufficiently large", over the right type.
   - Glosses of external notions agree with the definitions you opened.
   - The mark: an entry marked `[READ]` whose Statement depends on something the Lean text does not show should have been `[INFERRED]`.
   - The **Docstring.** line: read the docstring; if the entry says `agrees` and the docstring has a different hypothesis, constant or conclusion, that is a missed difference.
   - The **Proof.** sketch is not classified. Open it only to this extent: the lemmas it names occur in the Lean proof. A named lemma that does not occur is reported under Notes.

## 4. Classes

Each sampled entry gets exactly one class, by its Statement against the Lean statement:

- **faithful**: same hypotheses, quantifiers, constants, types and conclusion; glosses agree with the definitions.
- **imprecise**: nothing false is asserted, and something is not exact: a hypothesis or an instance hypothesis of Lean is missing from the Statement while the Statement is still implied by the Lean statement only with it (say which); a type left unsaid where it matters; a constant given only in words; a gloss that is a name without content; a Lean quote that differs from the file; a wrong `[READ]` mark; a missed docstring difference. The Statement is weaker than or unclear against Lean, not stronger.
- **false**: the Statement asserts something the Lean statement does not give: a missing hypothesis that makes the Statement stronger, a stronger conclusion, a wrong constant or exponent, a wrong order of quantifiers, a gloss that contradicts the definition, a wrong object.
- **uncertain**: you could not decide from the text (an elaboration fact, a notion you could not open, a Mathlib meaning you are not sure of). Say what would decide it.

Rule for a gloss under Notation: a gloss that contradicts the Lean definition (a wrong term, a term inside a sum that Lean has outside, a wrong sign, a wrong domain) is counted once, as **false**, against the first sampled entry whose Statement uses the notion, and the other entries that use it are classified on their own text. Mind the precedence of `∑ x, ...`: its body ends before a binary `+` or `-`.

Rule for a missing hypothesis: if the Statement without it claims more than Lean proves, the class is **false**; if the hypothesis is stated elsewhere in the entry or is a field of a structure already assumed, the class is **faithful**.

## 5. The check file `G/units/<id>.check.md`

```
# Check of <id>: <title>
Source: lsernau/grh-lean @72fead10, grh/. Unit file checked: units/<id>.md (<n> declarations).
Gate: PASS
Sample: <N> entries (<25 or all> by the fixed rule, <k> added as main declarations).

| entry | name | file:line | class | difference |
|---|---|---|---|---|
| 4 | `name` | File.lean:125 | faithful | |

Counts: faithful <a>, imprecise <b>, false <c>, uncertain <d>.
Verdict: PASS | FAIL

## To repair
## Notes
```

- **Verdict.** PASS if and only if the gate passed, no sampled entry is **false**, and at most 2 are **imprecise**. Uncertain entries do not fail the unit; they are listed. Otherwise FAIL.
- **To repair.** Every false and every imprecise entry, also when the verdict is PASS: entry number, name, file:line, the words of the Statement that are wrong, what the Lean statement has (quote it), and what the Statement should say. Then every uncertain entry with what would decide it. If nothing: `None.`
- **Notes.** Docstring differences the reader missed; proof sketches naming a lemma that the Lean proof does not use; glosses in Notation that disagree with a definition, even if no sampled entry uses them; anything in the unit file that states in the reader's voice that the hypothesis is proved or that the source is correct.

After a FAIL the reader repairs the listed entries, reruns the gate, and the unit is checked again with the same sample plus 10 further entries (`COV <id> --sample 35`). The new round replaces the table, counts and verdict; the earlier round's table and counts are kept at the end of the file under `## Earlier rounds`. Wrong file or line numbers in Notation or in proof sketches are reported under Notes and do not change a class.

## 6. Return message

Under 100 words:

```
<id>: check <PASS|FAIL>
sample: <N>; faithful <a>, imprecise <b>, false <c>, uncertain <d>
to repair: <entry numbers, or none>
tokens: <t or unknown>
```
