#!/usr/bin/env python3
"""Volume 0: title, what the document is and is not, reading guide, tables of units and files, glossary, licence.
Numbers come from inventory.json, build/plan.json, build/pages.json and the page counts of the built volumes."""
import sys, os, re, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import mdtex, volumes
from mdtex import inline, esc_text, esc_icode
B = os.path.join(LE, "build"); T = os.path.join(B, "tex")
inv = json.load(open(os.path.join(LE, "inventory.json"))); plan = json.load(open(os.path.join(B, "plan.json")))
pages = json.load(open(os.path.join(B, "pages.json"))); fixes = json.load(open(os.path.join(B, "fixes.json")))
tot = inv["totals"]; A, N, Lb = tot["All"], tot["New"], tot["Lib"]
def n(x): return "{:,}".format(x)
def pdfpages(name):
    p = os.path.join(B, "out", name + ".pdf")
    if not os.path.exists(p): return None
    m = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout); return int(m.group(1)) if m else None
LAST = len(plan) + 1
items = inv["nonfaithful_items"]
fx = {(x["unit"], x["entry"]) for x in fixes}
corrected = sum(1 for it in items if (it["unit"], it["entry"]) in fx or (it["unit"], it["entry"]) in (("G028", 11), ("G048", 73)))
units = {u["id"]: u for u in inv["units"]}
QD = os.path.join(LE, "quotecheck")
QC = json.load(open(os.path.join(QD, "summary.json"))); QC1 = json.load(open(os.path.join(QD, "summary_v1.json"))); QFIX = json.load(open(os.path.join(QD, "fixes_v2.json")))["patches"]

L = [volumes.head(0, "", "front matter: what the document is, reading guide, glossary, licence")]
L.append(volumes.titlepage(0, "Front matter: what this document is and is not, reading guide, tables of units and files, glossary, licence and attribution",
    ["\\textbf{The whole document.} %d volumes: this volume; volumes 1 to %d, the argument (\\texttt{src/New} with \\texttt{Statements.lean} and \\texttt{Main.lean}: %d units, %s declarations); "
     "volumes %d to %d, the library (\\texttt{src/Lib}: %d units, %s declarations); volume %d, errata, open points, docstring differences and the index of declarations." % (
         LAST + 1, max(v["vol"] for v in plan if v["part"] == "New"), N["units"], n(N["entries"]), min(v["vol"] for v in plan if v["part"] == "Lib"), len(plan), Lb["units"], n(Lb["entries"]), LAST),
     volumes.STATUS.replace("Volume~0 says", "The section after the contents says"), volumes.LICENCE.replace("are in Volume~0", "are at the end of this volume")]))
L.append("\\tableofcontents")
def sec(t): L.append("\\clearpage\\phantomsection\\addcontentsline{toc}{section}{%s}\\markright{%s}{\\raggedright\\Large\\bfseries %s\\par}\\vspace{6pt}" % (t, t, t))
def sub(t): L.append("\\usec{%s}" % t)
def P(*xs): L.append(" ".join(xs) + "\n")

# ------------------------------------------------------------------ what the document is
# title page of volume 0: the words "sample-checked" under the date (added for the release of 30 November 2026)
assert "\\begin{center}" in L[1]
L[1] = L[1].replace("\\end{center}", "\\vspace{1.4em}{\\large\\bfseries Sample-checked edition; quotations program-checked\\par}\\vspace{0.5em}{\\small Independent checkers compared %s of the %s statements with the Lean text\\\\(%s faithful, %s imprecise, %s false, %s uncertain); the rest were not individually checked.\\par}\\vspace{0.4em}{\\small Quotations and references of all %s entries program-checked against the source\\\\(%s exact, %s exact after normalisation, %s truncated with a mark, 0 other); this checks quotations, not prose.\\par}\n\\end{center}" % ("3,911", "23,841", "3,866", "38", "0", "7", n(QC["entries"]), n(QC["by_class"]["exact"]), n(QC["by_class"]["exact after normalisation"]), n(QC["by_class"]["truncated, marked"])), 1)
sec("What this document is and is not")
P("\\textit{Author and preparation.} This reader's edition was prepared by Jude Gomila, by machine reading with Claude (Anthropic). The Lean development that it reads, \\texttt{grh-lean}, is the work of L.~Sernau and colleagues at Anthropic, with Claude, after L.~Alp\\\"oge; the author of this edition is not an author of that development, and the edition was not prepared, reviewed or endorsed by its authors.")
P("\\textit{Subject.} This document is a reading, declaration by declaration, of the readable edition of the Lean~4 development \\texttt{lsernau/grh-lean}",
  "(folder \\texttt{grh}) at commit \\texttt{72fead102f663d5c7a407964a13dc0cf9d977207} (25 November 2026): all %d Lean files, %s lines, %s declarations by a text count." % (A["files"], n(A["lean_lines"]), n(A["entries"])),
  "The development builds on Mathlib. Its README states that it is ``a shorter rewriting of Levent Alp\\\"oge's Lean proof'', that the proof ``is Levent Alp\\\"oge's, with Claude'', and that the Lean text and the documents of the project were written by Claude.",
  "The files \\texttt{Statements.lean} and \\texttt{Main.lean} hold four propositions about Mathlib's \\texttt{riemannZeta} and \\texttt{DirichletCharacter.LFunction} and five declarations whose types are those propositions and Mathlib's \\texttt{RiemannHypothesis} (unit G001).",
  "The folder \\texttt{src/New} (%d files with the two top files; %s lines; %s declarations) carries the argument; the folder \\texttt{src/Lib} (%d files; %s lines; %s declarations) is the background library, which the repository classes as known results." % (
      N["files"], n(N["lean_lines"]), n(N["entries"]), Lb["files"], n(Lb["lean_lines"]), n(Lb["entries"])))
P("For every declaration the document gives: its Lean name, file and line; its kind; its statement in mathematical prose; the Lean statement, quoted; a sketch of the Lean proof; whether the docstring agrees with the statement; and a mark \\texttt{READ} or \\texttt{INFERRED}.",
  "The earlier \\emph{reader's edition} (381 pages in its version~1, 386 in its version~2) is an exposition of the argument in the form of a paper, in which about nine tenths of the declarations of \\texttt{src/New} are not stated individually and the library is assumed. The present edition omits no declaration and includes the library; it is a reference text and not an exposition.")
P("\\textit{Status of the Lean development.} The authors of the development state that the proof has passed machine checks only and that no mathematician has read it through.",
  "According to its README, every file compiles with the pinned versions of Lean and Mathlib without errors or \\texttt{sorry}, the five final declarations depend only on the axioms \\texttt{propext}, \\texttt{Classical.choice} and \\texttt{Quot.sound}, and an export of the five declarations was accepted by independent checkers.",
  "An independent offline build of commit \\texttt{72fead10}, completed on 26~November 2026, completed with only the axioms \\texttt{propext}, \\texttt{Classical.choice} and \\texttt{Quot.sound}.",
  "That build is separate from the preparation of this document: for this document nothing of the development was compiled or run; the Lean files were read as text.",
  "Checks of the development by third parties, reported since 26~November 2026, and our own checker runs of 30~November 2026 are set out in the section \\emph{Verification record} below.")
P("\\textit{Meaning of an entry.} The line \\textbf{Statement} of an entry reports that the Lean file contains a declaration of that name whose statement, read as mathematics, is the one given, with its hypotheses, the order of quantifiers, the constants and the exponents.",
  "For a theorem or lemma it means that the Lean kernel accepted a declaration with that statement, and nothing more. It is not a claim of this document that the statement is a theorem of mathematics in the sense of having been read and confirmed by a mathematician.",
  "In particular this document does not assert in its own voice that the Riemann Hypothesis, or any statement about the zeros of an $L$-function, has been proved. The line \\textbf{Proof} is a sketch that follows the Lean proof: the main steps and the lemmas named in it; steps closed by automation are named and not reproduced. The sketches were not checked beyond the comparison described below.")
P("\\textit{How the text was produced.} The text was produced by machine reading. The %d files were divided into %d reading units (%d for the argument, %d for the library). Each unit was read by one reader, declaration by declaration, into the form printed here, under written instructions (\\texttt{method/READER\\_INSTRUCTIONS\\_GRH.md} in the repository of this edition) and with a common glossary (printed in this volume)." % (A["files"], A["units"], N["units"], Lb["units"]),
  "A script (\\texttt{tools/coverage.py}) compares the entries of each unit with a fresh count of the declarations in the unit's Lean files: every declaration must be listed exactly once with its kind, file and line, and with the fields Statement, Lean and Proof. This coverage gate passes for all %d units; the count of declarations in the Lean files, in the unit files and in the files \\texttt{meta.json} is %s in each case." % (A["units"], n(A["entries"])),
  "Each reader then compared the entries once more with the Lean text (the section \\emph{Self-check} of each unit).")
P("\\textit{The marks READ and INFERRED.} An entry is marked \\texttt{READ} when its statement was read from the Lean text of the declaration and of the definitions it uses inside the development: %s entries. It is marked \\texttt{INFERRED} when part of the statement rests on something the text does not show, in most cases the content of a Mathlib declaration (the Mathlib source is not part of the clone and was not opened) or an instance or implicit argument fixed by elaboration: %s entries (%d in the argument, %d in the library). Each such entry has a line \\textbf{Inferred} that says what was inferred." % (n(A["read"]), n(A["inferred"]), N["inferred"], Lb["inferred"]))
P("\\textit{The independent check.} For each unit an independent checker, who had not written the unit, compared a sample of the entries with the Lean text (\\texttt{method/CHECKER\\_INSTRUCTIONS\\_GRH.md}): 25 entries chosen by a fixed rule (the first, the last and the middle declaration of each file, then the longest statements), and in addition the declarations that the unit names as its main ones; all entries when the unit has fewer than 25.",
  "The checker classed each sampled entry as faithful, imprecise, false or uncertain. The totals are:")
L.append("{\\small\\begin{longtable}{@{}lrrrrrrr@{}}\\toprule & \\textbf{units} & \\textbf{declarations} & \\textbf{sampled} & \\textbf{faithful} & \\textbf{imprecise} & \\textbf{false} & \\textbf{uncertain}\\\\\\midrule")
for lab, t in (("the argument (\\texttt{src/New}, top files)", N), ("the library (\\texttt{src/Lib})", Lb), ("all", A)):
    L.append("%s & %d & %s & %s & %s & %d & %d & %d\\\\" % (lab, t["units"], n(t["entries"]), n(t["check_sampled"]), n(t["check_faithful"]), t["check_imprecise"], t["check_false"], t["check_uncertain"]))
L.append("\\bottomrule\\end{longtable}}")
P("The sample is %.1f per cent of the declarations. No sampled entry was classed false in a final check. One unit (G065) ended its first check with the verdict FAIL (missed docstring differences and a cut Lean quote); it was repaired by its reader and checked again on a larger sample by a second checker, with the verdict PASS; the counts above are those of the second check." % (100.0 * A["check_sampled"] / A["entries"]),
  "The %d entries classed imprecise or uncertain are listed in volume~%d with the checker's words. For %d of them the correction that the checker asked for was applied to the copy of the unit printed here, after it was verified against the Lean file by a script (%d changes, listed in volume~%d and in \\texttt{FIXES.md}); the other %d are printed as the reader wrote them. The original unit files were not changed." % (
      len(items), LAST, corrected, len(fixes), LAST, len(items) - corrected))
QB = QC1["by_class"]; QA = QC["by_class"]
P("\\textit{The quotation check (version~2).} On 30~November 2026 a program (\\texttt{quotecheck/quotecheck.py} in the repository of this edition; report \\texttt{quotecheck/QUOTECHECK.md}) compared every one of the %s entries with the Lean files at commit \\texttt{72fead10}: that the cited file exists, that a declaration of the heading's name and kind stands at the cited line, and that the quoted Lean block is the text of that declaration, complete at least to the end of its signature." % n(QC["entries"]),
  "On the unit files of version~1 the result was: %s exact, %s exact after normalisation (comments and docstrings removed, white space collapsed), %s truncated with a mark, %d truncated without a mark, %d differing from the source, %d with a heading name that is not the declared name, %d with a file not found." % (
      n(QB["exact"]), n(QB["exact after normalisation"]), n(QB["truncated, marked"]), QB["truncated, unmarked"], QB["differs"], QB["name not found"], QB["file not found"]),
  "The %d entries of the last four classes were read against the Lean files and corrected in version~2 (22 quotations and 15 heading names, listed in \\texttt{FIXES\\_V2.md}; the name rule of \\texttt{tools/measure.py} was corrected in the same step, and the coverage gate passes for all %d units)." % (
      QB["truncated, unmarked"] + QB["differs"] + QB["name not found"] + QB["file not found"] + 1, A["units"]),
  "On the unit files printed here the result is: %s exact, %s exact after normalisation, %s truncated with a mark, and none in the other four classes; a second program that uses only the cited file and line finds every entry of the class exact verbatim at the cited line." % (
      n(QA["exact"]), n(QA["exact after normalisation"]), n(QA["truncated, marked"])),
  "This is a check of quotations and references. It does not check the prose: whether the line \\textbf{Statement} of an entry says what the quoted Lean text says was examined only by the reader and, for the sample above, by the independent checker.")
P("\\textit{Limits.} (1) The independent check is a sample: %s of the %s entries were not compared with the Lean text by anyone but their reader. In the sample %d of %s entries were not faithful as first written (%.1f per cent), nearly all by an unstated type, a cut quotation or a missed docstring difference; the entries outside the sample were not examined for such defects." % (
      n(A["entries"] - A["check_sampled"]), n(A["entries"]), len(items), n(A["check_sampled"]), 100.0 * len(items) / A["check_sampled"]),
  "(2) Mathlib was not opened: where a statement uses a Mathlib notion, its gloss is the reader's recollection of Mathlib, and the entry or the unit's log says so. (3) The %s entries marked \\texttt{INFERRED} contain a part that was not read from text. (4) The proof sketches name the steps and lemmas of the Lean proofs; the checker confirmed for the sampled entries that the named lemmas occur in the proof, and nothing more." % n(A["inferred"]),
  "(5) This document adds no verification beyond the comparison of statements with the Lean text. It does not assess whether the argument is correct, whether the definitions of the library are the standard ones, or whether a statement of the library is the theorem of the literature of the same name; it does not compare the development with the earlier Lean proof that it rewrites.",
  "(6) The volumes were typeset by script from the unit files. A few places where characters had been lost in a unit file are listed in volume~%d. The text of record is the set of unit files in the folder \\texttt{units} of the repository of this edition." % LAST)

# ------------------------------------------------------------------ version 2: changes, verification record, edition note, related expositions
def v2text(name):
    return "\n".join(l for l in open(os.path.join(B, "v2", name + ".tex"), encoding="utf-8").read().split("\n") if not l.startswith("%"))
sec("Version 2: changes since version 1")
P("Version~1 of this edition is dated 29~November 2026 and was released on 30~November 2026 (release tag \\texttt{papers-2026-11-30} of the repository of this edition, where its twelve volumes and unit files remain available, unchanged). Changes in version~2, 1~December 2026:")
L.append("\\begin{enumerate}")
L.append("\\item Title pages of all volumes: the author is named, with the line that says how the text was prepared and that the author of this edition is not an author of the Lean development. The words ``complete reader's edition, every declaration in prose'' in the title are replaced by ``reader's edition of every declaration (sample-checked; quotations program-checked)'': every declaration has an entry, a sample of the entries was independently checked, and the quotations of all entries were checked by program.")
L.append("\\item The quotation check described in the preceding section, and the %d corrections it led to in %d unit files (volumes 1, 2, 3, 5, 6, 7, 9, 10): 22 quoted Lean statements and 15 heading names. The 15 names are also corrected in the index of volume~%d and in \\texttt{INDEX.tsv}." % (len(QFIX), len({x["unit"] for x in QFIX}), LAST))
L.append("\\item New sections in this volume: \\emph{Verification record} (what was certified, for which artefact, by whom and when, including the third-party checks of \\texttt{grh-lean} that version~1 did not cite), \\emph{Edition note} and \\emph{Related expositions}.")
L.append("\\end{enumerate}")
P("No prose statement, proof sketch or mark of any entry was changed. Page numbers may differ from those of version~1 in the eight volumes whose quotations changed.")
sec("Verification record")
P(v2text("verification"))
sec("Edition note")
P(v2text("edition"))
sec("Related expositions")
P(v2text("related"))
P(v2text("related-ours"))

# ------------------------------------------------------------------ reading guide
sec("Reading guide")
sub("The volumes")
L.append("{\\small\\begin{longtable}{@{}r>{\\raggedright\\arraybackslash}p{0.5\\linewidth}rrr@{}}\\toprule \\textbf{vol.} & \\textbf{contents} & \\textbf{units} & \\textbf{declarations} & \\textbf{pages}\\\\\\midrule")
pg0 = pdfpages("vol00"); tp = 0
L.append("0 & Front matter (this volume) & & & %s\\\\" % (pg0 or ""))
for v in plan:
    word = "topic" if v["part"] == "New" else "theory"
    us = [u for g in v["groups"] for u in g["units"]]; pg = pdfpages("vol%02d" % v["vol"]); tp += pg or 0
    L.append("%d & %s: %s (%s to %s) & %d & %s & %s\\\\" % (v["vol"], "The argument" if v["part"] == "New" else "The library",
             "; ".join("%s %d, %s" % (word, g["index"], esc_text(g["title"])) for g in v["groups"]), us[0], us[-1], len(us), n(sum(units[u]["entries"] for u in us)), pg or ""))
pgl = pdfpages("vol%02d" % LAST)
L.append("%d & Errata and imprecisions, open points, docstring differences, index of declarations & & & %s\\\\" % (LAST, pgl or ""))
L.append("\\midrule & all volumes & %d & %s & %s\\\\\\bottomrule\\end{longtable}}" % (A["units"], n(A["entries"]), n(tp + (pg0 or 0) + (pgl or 0))))
P("Each volume has its own page numbers, beginning with 1 on the title page, so that the printed page number is the page number of the PDF file. A reference \\textbf{3:417} is volume~3, page~417.")
sub("The order of the units")
P("A unit is a group of Lean files that were read together: a folder, or part of a folder, of the development. The units are numbered G001 to G143.",
  "The %d units of the argument (G001 to G057) stand in the order of the file \\texttt{order\\_new.json}, grouped by the %d topics of the repository's guide: unit G001 (the statements and final theorems) first; then the criterion, the data and the reduction, whose last declaration (in G004) is the half-plane statement \\texttt{grh}; then the topics that prove what these use." % (N["units"], len([g for v in plan if v["part"] == "New" for g in v["groups"]])),
  "The %d units of the library (G058 to G143, not in numerical order) stand in the order of \\texttt{order\\_lib.json}, grouped by the %d background theories: first the theories for which the repository's guide states a weaker form than the standard theory (theories 1 to 8), then the others, with the general lemmas and the base settings last. Inside a theory a file stands after the files it imports." % (Lb["units"], len([g for v in plan if v["part"] == "Lib" for g in v["groups"]])),
  "The tables at the end of this guide list all units and all files with their places.")
sub("The parts of a unit")
P("Each unit begins on a new page with its number and title and two lines on the source. Its sections are, in this order:")
for a, b in (("Role in the argument", "what the unit's files do, which declarations the unit exists for, and where they are used"),
             ("Imports from other units", "the declarations of other units that the unit uses, with unit numbers in square brackets"),
             ("Exports used by later units", "which files import the unit's files and which of its names are used elsewhere"),
             ("Notation", "the letters and words used in the statements of the unit, each tied to a Lean name; a letter may mean different things in different units"),
             ("Declarations", "one entry for every declaration, grouped by file (a heading ``File'' with the path under \\texttt{grh/}) and in the order of the file"),
             ("Docstring differences", "the places where a docstring, read as a statement, differs from the Lean statement, numbered DD1, DD2, \\dots"),
             ("Self-check", "the reader's second comparison with the Lean text (smaller type)"),
             ("Reader's log", "what was opened, what was not, the automation steps, the objects defined by choice, the INFERRED entries (smaller type)")):
    L.append("\\li{0}{--}\\textit{%s}: %s.\\eli" % (a, b))
sub("The parts of an entry")
P("An entry has a heading with its number in the unit, the name as written in the declaration line, the kind (\\texttt{theorem}, \\texttt{lemma}, \\texttt{def}, \\texttt{abbrev}, \\texttt{structure}, \\texttt{class}, \\texttt{instance}, \\texttt{inductive}, \\texttt{alias}) and the mark. An unnamed instance has the name \\texttt{instance}.",
  "The small line under the heading gives the full name with its namespaces, when it differs from the written name, and the file and line of the declaration. Then follow:")
for a, b in (("Statement", "the statement in mathematical prose. It is meant to be read without the Lean block; it names every hypothesis, including those that come from \\texttt{variable} lines and instance arguments"),
             ("the quoted Lean statement", "in monospaced type with a grey rule at its left: the declaration from its first line up to the \\texttt{:=} that begins the proof or, for a definition, with its body when that is short. The label ``Lean.'' of the unit files is not printed. A Lean line longer than the page is continued on the next line with a hanging indent; no characters are cut"),
             ("Proof", "a sketch of the Lean proof; ``Definition.'' for a definition"),
             ("Docstring", "\\emph{agrees}, \\emph{none}, or \\emph{differs} with the number of the docstring difference. It is printed after the proof"),
             ("Inferred", "for an entry marked INFERRED, what was not read from text")):
    L.append("\\li{0}{--}\\textit{%s}: %s.\\eli" % (a, b))
P("References of the form ``entry 12'' are to entries of the same unit; references to other units give the unit number, or the file and line.")
sub("How to find a declaration")
P("\\textit{By name.} The index in volume~%d lists every named declaration under its written name, with kind, unit, entry number, volume and page. The file \\texttt{INDEX.tsv} beside the volumes has one line for each of the %s declarations (name, full name, kind, file, line, unit, entry, mark, volume, page) and can be searched or sorted with any tool. The PDF files are searchable: Lean names are text, and a search for a name finds its entry and its uses." % (LAST, n(A["entries"])))
P("\\textit{By file.} The table of files below gives the unit and the volume and page of the heading of each file. The bookmarks of each PDF list the topics or theories, the units, the sections of each unit and the files; under a file the entries stand in the order of the file, each with its line number.")
P("\\textit{By subject.} The glossary in this volume ties the words and letters of the argument to Lean names and files. The section \\emph{Role in the argument} of each unit names the declarations the unit exists for.")
sub("Typefaces and symbols")
P("Lean text is set in the typeface JuliaMono, which has the symbols that Lean and Mathlib use (for example \\code{∀ ∃ ↦ ⟨ ⟩ ₀ ᵥ 𝔸 𝓞 ⧸ ⊗ ∑ ∏ ‖}); the prose is set in Latin Modern and the formulas in New Computer Modern Math. A Lean name inside a sentence may be broken at a dot or an underscore at the end of a line; no hyphen is added.",
  "A display formula wider than the page is reduced to the page width; such a formula is small on the page and can be enlarged on a screen.",
  "The running head gives the unit and the file: on a page where the heading of a file stands, that file; otherwise the file that continues from the page before.")

# tables of units and files
sub("Table of units")
L.append("{\\footnotesize\\setlength\\tabcolsep{3pt}\\begin{longtable}{@{}l>{\\raggedright\\arraybackslash}p{0.60\\linewidth}rrrr@{}}\\toprule \\textbf{unit} & \\textbf{title} & \\textbf{files} & \\textbf{decl.} & \\textbf{sampled} & \\textbf{vol.:page}\\\\\\midrule\\endhead")
cur = None
for u in inv["units"]:
    g = (u["part"], u["group_index"], u["group"])
    if g != cur:
        cur = g; L.append("\\multicolumn{6}{@{}l}{\\rule{0pt}{2.6ex}\\textbf{%s %d. %s}}\\\\" % ("Topic" if g[0] == "New" else "Theory", g[1], esc_text(g[2])))
    v, p = pages["units"][u["id"]]
    L.append("%s & %s & %d & %d & %d & %d:%d\\\\" % (u["id"], inline(u["title"]), len(u["files"]), u["entries"], u["check"]["sampled"], v, p))
L.append("\\bottomrule\\end{longtable}}")
sub("Table of files")
P("All %d Lean files in alphabetical order of their paths under \\texttt{grh/}, each with its unit and the volume and page of the heading of the file, where its entries begin." % A["files"])
files = sorted((f, u["id"]) for u in inv["units"] for f in u["files"])
assert set(f for f, _ in files) == set(pages["files"]) and len(files) == len(pages["files"]), "file headings of the units differ from the files of the inventory"
L.append("\\begin{multicols}{2}\\footnotesize\\raggedcolumns")
for f, uid in files:
    uid2, v, p = pages["files"][f]; assert uid2 == uid; L.append("\\ix{%s}{}{%s}{%d:%d}" % (esc_icode(f), uid, v, p))
L.append("\\end{multicols}")

# ------------------------------------------------------------------ glossary
sec("Glossary")
P("The glossary that the readers of the units used. It was built before the reading from the guide and the index of the repository and from the Lean text of the defining declarations, and covers the notions of the argument (\\texttt{src/New}); the notions of the library are explained in the section \\emph{Notation} of each unit. Its own first lines say how its entries are to be read; the instructions in it are addressed to the readers of the units. It is printed as it stands in \\texttt{method/GLOSSARY.md}.")
L.append("\\input{glossary}")

# ------------------------------------------------------------------ licence
sec("Licence and attribution")
P("This document is a derived work of the Lean development \\texttt{grh-lean}, readable edition (folder \\texttt{grh} of \\texttt{https://github.com/lsernau/grh-lean}, commit \\texttt{72fead10}), which is licensed under the Apache License, Version~2.0.",
  "It reproduces, in the quoted blocks, the statements of the declarations of the Lean files (and the bodies of short definitions); it restates them in prose and in mathematical notation, describes the structure of the proofs, reproduces Lean names and file names, and quotes sentences of the docstrings and documents of the repository. These parts are used under that licence. The \\texttt{NOTICE} file of the work reads:")
notice = open(os.path.join(LE, "third-party", "grh-lean", "NOTICE"), encoding="utf-8").read().strip().split("\n\n")
L.append("\\begin{quote}\\small " + "\\par\\smallskip ".join(esc_text(" ".join(x.split("\n"))) for x in notice) + "\\end{quote}")
P("\\noindent The file \\texttt{ATTRIBUTION.md} of the repository lists, declaration by declaration, the Mathlib declarations and files that the development adapts, with the copyright lines of those Mathlib files. Copies of the files \\texttt{LICENSE}, \\texttt{NOTICE} and \\texttt{ATTRIBUTION.md} of the work accompany this document in the folder \\texttt{third-party/grh-lean}.")
P("\\textit{Statement of changes.} The present document is not part of the original work and was not prepared or reviewed by its authors. The quoted Lean blocks are taken from the Lean files of the work at the commit named, without change other than line breaks, except that in some blocks the reader of the unit left out comment lines standing between the lines of a statement or put a line of the form \\texttt{-{}- body: lines a--b} in place of a long body; a block ends before the proof, so that proofs (and the bodies of long definitions) are not reproduced. Everything else in this document (the statements in prose, the notation, the proof sketches, the sections on the role, the imports and exports of each unit, the lists of docstring differences and open points, the arrangement into units and volumes, the indexes) is new text and is not part of the original work; where it differs from the repository's guide, the Lean text was followed. The new prose of the present document is released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0), by the policy of the repository that publishes it for its folder \\texttt{papers/}; the Lean declarations quoted in it are from \\texttt{grh-lean}, Copyright 2026 Anthropic, PBC, licensed under the Apache License, Version~2.0, and are reproduced with its NOTICE and this statement of changes. The notice that the licence prescribes for the files of the original work follows; ``this file'' in it refers to those files.")
L.append("\\begin{quote}\\small Licensed under the Apache License, Version 2.0 (the ``License''); you may not use this file except in compliance with the License. You may obtain a copy of the License at\\par\\quad\\texttt{http://www.apache.org/licenses/LICENSE-2.0}\\par "
         "Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an ``AS IS'' BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.\\end{quote}")
sub("Text of the Apache License, Version 2.0")
P("The file \\texttt{LICENSE} of the work, reproduced so that a copy of the licence accompanies each copy of these volumes.")
lic = open(os.path.join(LE, "third-party", "grh-lean", "LICENSE"), encoding="utf-8").read().rstrip("\n").split("\n")
L.append("\\begin{lean}\n" + "\n".join(mdtex.code_line(x) for x in lic) + "\n\\end{lean}")
L.append("\\end{document}")
open(os.path.join(T, "vol00.tex"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("vol00.tex written; pages known:", pg0, tp, pgl)
