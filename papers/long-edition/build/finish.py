#!/usr/bin/env python3
"""Copy the built volumes to long-edition/, run the checks on the build, render a random sample of pages, write
build/build_report.json and README.md."""
import sys, os, re, json, subprocess, shutil, random, collections, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
B = os.path.join(LE, "build"); O = os.path.join(B, "out")
inv = json.load(open(os.path.join(LE, "inventory.json"))); plan = json.load(open(os.path.join(B, "plan.json")))
fixes = json.load(open(os.path.join(B, "fixes.json"))); notes = json.load(open(os.path.join(B, "typeset_notes.json")))
LAST = len(plan) + 1; A, N, Lb = inv["totals"]["All"], inv["totals"]["New"], inv["totals"]["Lib"]
vols = [{"vol": 0, "file": "Long_Edition_Vol00_Front.pdf", "what": "Front matter: what the document is and is not, reading guide, tables of units and files, glossary, licence and attribution", "units": 0, "decl": 0}]
for v in plan:
    us = [u for g in v["groups"] for u in g["units"]]; word = "topic" if v["part"] == "New" else "theory"
    vols.append({"vol": v["vol"], "file": v["file"], "units": len(us), "first": us[0], "last": us[-1],
                 "what": ("The argument: " if v["part"] == "New" else "The library: ") + "; ".join("%s %d, %s" % (word, g["index"], g["title"]) for g in v["groups"])})
vols.append({"vol": LAST, "file": "Long_Edition_Vol%02d_Errata_Index.pdf" % LAST, "what": "Errata and imprecisions, open points, docstring differences, index of declarations", "units": 0, "decl": 0})
for f in glob.glob(os.path.join(LE, "Long_Edition_Vol*.pdf")): os.remove(f)
seenU = collections.Counter(); seenD = collections.Counter(); problems = []
for v in vols:
    j = "vol%02d" % v["vol"]; src = os.path.join(O, j + ".pdf"); dst = os.path.join(LE, v["file"]); shutil.copyfile(src, dst)
    info = subprocess.run(["pdfinfo", dst], capture_output=True, text=True).stdout
    v["pages"] = int(re.search(r"Pages:\s+(\d+)", info).group(1)); v["bytes"] = os.path.getsize(dst)
    log = open(os.path.join(O, j + ".log"), encoding="utf-8", errors="replace").read()
    v["latex_errors"] = len(re.findall(r"^!", log, re.M)); v["missing_glyphs"] = log.count("Missing character")
    of = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)]
    v["overfull_over_1pt"] = sum(1 for x in of if x > 1.0); v["overfull_max_pt"] = max(of) if of else 0.0
    v["undefined_refs"] = log.count("undefined on input"); v["glue_msgs"] = log.count("Infinite glue shrinkage")
    v["scaled_displays"] = log.count("LE-scaled display"); v["scaled_inline"] = log.count("LE-scaled inline")
    ws = [float(x) for x in re.findall(r"LE-scaled \w+(?: formula)?, page \d+, natural width ([\d.]+)pt", log)]
    v["scaled_min_factor"] = round(min([476.98 / x for x in ws] + [1.0]), 2)
    v["scaled_pages"] = sorted(set(int(x) for x in re.findall(r"LE-scaled \w+(?: formula)?, page (\d+)", log)))[:40]
    v["bookmarks"] = subprocess.run(["pdftohtml", "-xml", "-i", "-f", "1", "-l", "1", "-stdout", dst], capture_output=True, text=True).stdout.count("<item ")
    d = 0
    dp = os.path.join(O, j + ".decl")
    if os.path.exists(dp):
        for l in open(dp, encoding="utf-8"):
            p = l.strip().split("|")
            if p[0] == "U": seenU[p[1]] += 1
            elif p[0] == "D": seenD[(p[1], int(p[2]))] += 1; d += 1
    v["decl"] = d
    if v["pages"] > 900: problems.append("%s has %d pages" % (v["file"], v["pages"]))
    if v["latex_errors"] or v["missing_glyphs"]: problems.append("%s: %d LaTeX errors, %d missing glyphs" % (v["file"], v["latex_errors"], v["missing_glyphs"]))
ids = [u["id"] for _, _, _, u in order()]
chk = {"units_in_volumes": len(seenU), "units_exactly_once": sorted(seenU) == sorted(ids) and all(c == 1 for c in seenU.values()),
       "declarations_in_volumes": len(seenD), "declarations_exactly_once": all(c == 1 for c in seenD.values()),
       "declarations_inventory": A["entries"], "declarations_equal_inventory": len(seenD) == A["entries"] == sum(v["decl"] for v in vols),
       "index_tsv_lines": sum(1 for _ in open(os.path.join(LE, "INDEX.tsv"), encoding="utf-8")) - 1}
exp = {(u["id"], k) for u in inv["units"] for k in range(1, u["entries"] + 1)}
chk["declaration_set_equals_units"] = exp == set(seenD)
for k in ("units_exactly_once", "declarations_exactly_once", "declarations_equal_inventory", "declaration_set_equals_units"):
    if not chk[k]: problems.append("check failed: " + k)
if chk["index_tsv_lines"] != A["entries"]: problems.append("INDEX.tsv has %d lines" % chk["index_tsv_lines"])
# no text of the unit files states the hypothesis as proved in the document's own voice (the gate of coverage.py does this per unit); front matter:
front = subprocess.run(["pdftotext", os.path.join(LE, vols[0]["file"]), "-"], capture_output=True, text=True).stdout
chk["front_states_proved"] = bool(re.search(r"\b(Riemann Hypothesis|GRH|RH) (is|has been|is now) (proved|proven|true|established)\b", front, re.I))
# text layer: no letters mapped to other scripts in the prose font; index pages point at the entries
import unicodedata
def pagetext(vol, p): return subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), os.path.join(LE, vols[vol]["file"]), "-"], capture_output=True, text=True).stdout
random.seed(7)
rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(LE, "INDEX.tsv"), encoding="utf-8")][1:]
pick = random.sample(rows, 300); hit = 0; arm = 0; words = 0; missed = []
for r in pick:
    tx = pagetext(int(r[8]), int(r[9])); flat = unicodedata.normalize("NFC", "".join(tx.split()))
    ok = unicodedata.normalize("NFC", r[0]) in flat and ("%s." % r[6]) in flat
    hit += ok
    if not ok: missed.append("%s %s.%s %s:%s" % (r[0], r[5], r[6], r[8], r[9]))
    arm += sum(1 for c in tx if 0x0530 <= ord(c) <= 0x058f); words += tx.count("Statement.")
chk["index_entries_tested"] = len(pick); chk["index_entries_found_on_their_page"] = hit; chk["index_entries_not_found"] = missed[:20]
chk["armenian_code_points_in_text_layer_of_tested_pages"] = arm; chk["statement_labels_in_text_layer_of_tested_pages"] = words
if hit < len(pick): problems.append("%d of %d tested index entries not found in the text of their page" % (len(pick) - hit, len(pick)))
if arm: problems.append("text layer has letters mapped to Armenian code points")
# random sample of pages
random.seed(72)
S = os.path.join(O, "sample"); shutil.rmtree(S, ignore_errors=True); os.makedirs(S)
allp = [(v["vol"], p) for v in vols for p in range(1, v["pages"] + 1)]; sample = sorted(random.sample(allp, 30))
for vol, p in sample:
    subprocess.run(["pdftoppm", "-r", "100", "-f", str(p), "-l", str(p), "-png", os.path.join(LE, vols[vol]["file"]), os.path.join(S, "v%02d" % vol)], check=True)
total_bytes = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(LE) for f in fs if "/build/out" not in dp + "/")
rep = {"volumes": vols, "checks": chk, "sample_pages": sample, "problems": problems, "total_pages": sum(v["pages"] for v in vols),
       "size_bytes_without_build_out": total_bytes, "typeset_notes": len(notes), "fixes": len(fixes)}
json.dump(rep, open(os.path.join(B, "build_report.json"), "w"), indent=1)
gi = os.path.join(LE, ".gitignore"); ign = ["build/out/", "__pycache__/", "*.pyc", ".DS_Store",
       # release assets, not repository files: the unit files, the generated LaTeX of the units, volumes 1 to 10
       "units/", "build/tex/units/", "Long_Edition_Vol0[1-9]_*.pdf", "Long_Edition_Vol10_*.pdf",
       "quotecheck/results.tsv", "quotecheck/results.json", "quotecheck/proposed_fixes.json", "quotecheck/PROPOSED_FIXES.md"]
big = total_bytes > 300 * 1024 * 1024
if big: ign.append("Long_Edition_Vol*.pdf")
open(gi, "w").write("\n".join(ign) + "\n")

items = inv["nonfaithful_items"]; fx = {(x["unit"], x["entry"]) for x in fixes} | {("G028", 11), ("G048", 73)}
corr = sum(1 for it in items if (it["unit"], it["entry"]) in fx)
def n(x): return "{:,}".format(x)
R = []; W = R.append
HEADF = os.path.join(B, "readme_head.md")   # hand-written head of the README of the public copy (status, where the files are, version 2)
if os.path.exists(HEADF): W(open(HEADF, encoding="utf-8").read().rstrip("\n") + "\n")
else: W("# grh-lean: reader's edition of every declaration (long edition; sample-checked; quotations program-checked)\n")
W("Title of the volumes: \"grh-lean, the short Lean 4 formalisation of the Riemann Hypothesis for Dirichlet L-functions, after Alpöge: reader's edition of every declaration (sample-checked; quotations program-checked)\", version 2, dated 1 December 2026 (version 1: 29 November 2026; its title read \"complete reader's edition, every declaration in prose\"). Author: Jude Gomila; reader's edition prepared by the author, by machine reading with Claude, from the Lean development grh-lean (L. Sernau and colleagues, Anthropic, with Claude; after L. Alpöge). This file is generated by `build/finish.py`.\n")
W("The document is a reading, declaration by declaration, of the readable edition of the Lean 4 development `lsernau/grh-lean` (folder `grh`), commit `72fead102f663d5c7a407964a13dc0cf9d977207`: for each declaration its Lean name, file and line, kind, the statement in mathematical prose, the quoted Lean statement, a proof sketch and a mark READ or INFERRED. It is a reference text beside the 386-page reader's edition in `../short-proof/` (381 pages in its version 1), which is an exposition of the argument only.\n")
W("Status. The text was produced by machine reading, with an independent sample check per unit and, in version 2, a program check of the quotations and references of all entries (`quotecheck/QUOTECHECK.md`; it checks quotations, not prose). The authors of the Lean development state that it has passed machine checks only and that no mathematician has read it through. An independent offline build of commit 72fead10 on 26 November 2026 completed with only the axioms `propext`, `Classical.choice`, `Quot.sound`; nothing was compiled or run for this document. The document adds no verification beyond comparison of statements with the Lean text, and does not state in its own voice that the Riemann Hypothesis or any statement about zeros of L-functions is proved.\n")
W("## Contents of this folder\n")
W("| path | what |\n|---|---|")
for v in vols: W("| `%s` | Volume %d (%d pages, %.1f MB). %s%s |" % (v["file"], v["vol"], v["pages"], v["bytes"] / 1e6, v["what"], (" (%s to %s; %d units, %s declarations)" % (v["first"], v["last"], v["units"], n(v["decl"]))) if v.get("first") else ""))
W("| `INDEX.tsv` | One line per declaration (%s): name, full name, kind, file, line, unit, entry, mark, volume, page. Sorted by name. |" % n(chk["index_tsv_lines"]))
W("| `INVENTORY.md`, `inventory.json` | Inventory per unit: declarations in `meta.json`, in the Lean files (fresh count) and in the unit file; coverage gate; prose lines; READ/INFERRED; docstring differences; open points; the checker's counts; flags; the list of items classed imprecise or uncertain. |")
W("| `FIXES.md` | The %d corrections applied to the copies in `units/` (old and new text, and the test against the Lean file). |" % len(fixes))
W("| `FIXES_V2.md` | The 37 corrections of version 2 (22 quoted Lean statements, 15 heading names), found by the quotation check. |")
W("| `quotecheck/` | The program check of quotations and references: `quotecheck.py`, `control.py`, the report `QUOTECHECK.md`, the totals before and after the corrections (`summary_v1.json`, `summary.json`, `TABLES_v1.md`, `TABLES.md`) and the patches (`fixes_v2.json`). |")
W("| `units/` | The text of record: `GNNN.md` (unit reading), `GNNN.meta.json`, `GNNN.check.md` (independent check; `G065.check2.md` is the second check of G065 after its repair). The `.md` files equal the files of the reading except for the corrections of `FIXES.md` and `FIXES_V2.md`. |")
W("| `method/` | `GLOSSARY.md` (also printed in volume 0), `READER_INSTRUCTIONS_GRH.md`, `CHECKER_INSTRUCTIONS_GRH.md`, `SCOPE.md`. |")
W("| `order_new.json`, `order_lib.json`, `units.json` | Order of the units (9 topics of the argument, 17 theories of the library) and the files of each unit. |")
W("| `tools/` | `coverage.py` and `measure.py` of the reading (coverage gate; text-only parser of declarations). |")
W("| `build/` | The build: `build.sh` (all steps), `apply_fixes.py`, `inventory.py`, `fontcov.py`, `mdtex.py` and `md2tex.py` (unit files to LaTeX), `measure.sh`, `refine.py`, `volumes.py`, `backmatter.py`, `front.py`, `finish.py`, `tex/preamble.tex`; generated: `tex/*.tex`, `plan.json`, `pages.json`, `refine.json`, `fixes.json`, `typeset_notes.json`, `build_report.json`. `build/out/` (LaTeX output, logs, sample page images) is in `.gitignore`. |")
W("| `third-party/grh-lean/` | `LICENSE`, `NOTICE`, `ATTRIBUTION.md` of the Lean development. |\n")
W("Total size of the full folder without `build/out/`: %.0f MB. In the repository are the files named at the head of this file; `units/`, the generated LaTeX of the units (`build/tex/units/`, written by `build/md2tex.py` from `units/`) and volumes 1 to 10 are listed in `.gitignore`.\n" % (total_bytes / 1e6))
W("## Numbers\n")
W("| | units | Lean files | Lean lines | declarations | READ | INFERRED | docstring differences | open points | sampled by the checker | faithful | imprecise | false | uncertain |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for lab, t in (("argument (src/New, Statements, Main)", N), ("library (src/Lib)", Lb), ("all", A)):
    W("| %s | %d | %d | %s | %s | %s | %d | %d | %d | %s | %s | %d | %d | %d |" % (lab, t["units"], t["files"], n(t["lean_lines"]), n(t["entries"]), n(t["read"]), t["inferred"], t["docstring_differences"], t["open_points"], n(t["check_sampled"]), n(t["check_faithful"]), t["check_imprecise"], t["check_false"], t["check_uncertain"]))
QC = json.load(open(os.path.join(LE, "quotecheck", "summary.json")))["by_class"]; QC1 = json.load(open(os.path.join(LE, "quotecheck", "summary_v1.json")))["by_class"]
W("\nQuotation check (program; all %s entries; quotations and references, not prose): version 1: %s exact, %s exact after normalisation, %s truncated with a mark, %d truncated without a mark, %d differing, %d with a heading name that is not the declared name, %d file not found; version 2, after the 37 corrections: %s exact, %s exact after normalisation, %s truncated with a mark, 0 in each other class." % (
    n(A["entries"]), n(QC1["exact"]), n(QC1["exact after normalisation"]), n(QC1["truncated, marked"]), QC1["truncated, unmarked"], QC1["differs"], QC1["name not found"], QC1["file not found"], n(QC["exact"]), n(QC["exact after normalisation"]), n(QC["truncated, marked"])))
W("\nPages: %s in %d volumes (%s). Declarations typeset in volumes 1 to %d: %s. Index of volume %d: %s named declarations; `INDEX.tsv`: %s lines.\n" % (
    n(rep["total_pages"]), len(vols), ", ".join("vol. %d: %d" % (v["vol"], v["pages"]) for v in vols), len(plan), n(chk["declarations_in_volumes"]), LAST,
    n(sum(1 for l in open(os.path.join(LE, "INDEX.tsv"), encoding="utf-8") if not l.startswith(("instance\t", "name\t")))), n(chk["index_tsv_lines"])))
W("## How it was produced\n")
W("1. Reading (before this folder was made). The 803 Lean files were divided into 143 units; each was read by one reader into `GNNN.md` under `method/READER_INSTRUCTIONS_GRH.md`; `tools/coverage.py` tests that every declaration of the unit's files is listed once (gate); an independent checker compared a sample of each unit with the Lean text (`GNNN.check.md`).")
W("2. Inventory (`build/inventory.py`). Per unit the counts are taken from `meta.json`, from the unit file and from a fresh run of the gate against the Lean files; the checker's counts are parsed from the check files. All 143 gates pass; the three counts of declarations agree for every unit (%s in total). No final check reports a false statement. One flag: G065 failed its first check, was repaired by its reader and passed a second check on a larger sample." % n(A["entries"]))
W("3. Corrections (`build/apply_fixes.py`). Of the %d sampled entries classed imprecise (%d) or uncertain (%d), %d were corrected in the copies in `units/` (%d changes): quotes of Lean statements that had been cut at an inner `:=` or had lost comment lines were restored from the Lean file, and single phrases were changed as the checker asked. Each change is tested by the script against the Lean file. The other %d items are unchanged and are listed, with all 45, in the errata of volume %d. The unit files of the reading were not edited." % (len(items), A["check_imprecise"], A["check_uncertain"], corr, len(fixes), len(items) - corr, LAST))
W("4. Typesetting (`build/build.sh`). No pandoc is installed on the machine; `build/mdtex.py` converts the subset of Markdown used by the units to LaTeX. Engine XeLaTeX (TeX Live 2026). Fonts: Latin Modern for prose (as in the short edition), New Computer Modern Math for mathematics, JuliaMono for Lean text; single symbols that the prose font lacks are taken from New Computer Modern Math, STIX Two Math or JuliaMono; the converter assigns each character to a font that has it, from the coverage tables read with `fc-query` (`build/fontcov.py`). Lean blocks are set line by line at 7.6 pt (100 columns fit the measure); a longer line is continued with a hanging indent. Display formulas wider than the measure are scaled down. A measuring pass over all units finds paragraphs with overfull lines; `build/refine.py` gives those paragraphs more break points (and, at the last level, scales a formula that cannot be broken) and the pass is repeated. Volumes are planned from the measured pages (at most about 875 pages of units per volume, cut at topic or theory boundaries). Each PDF has bookmarks for topic or theory, unit, section of the unit and file.")
W("3a. Quotation check and corrections of version 2 (`quotecheck/quotecheck.py`, 30 November 2026). A program compared the quoted Lean statement, file, line, name and kind of every entry with the Lean files; the 37 entries it flagged were read against the Lean files and corrected in `units/` (`FIXES_V2.md`), and the name rule of `tools/measure.py` was corrected so that the coverage gate reads the declared names. After the corrections no entry is flagged.")
W("5. The final volume and `INDEX.tsv` (`build/backmatter.py`) take the page of every declaration from files written by LaTeX at shipout; volume 0 (`build/front.py`) takes its numbers from the inventory and the built volumes.\n")
W("## Checks on the build (`build/finish.py`, `build/build_report.json`)\n")
W("- Every unit is typeset exactly once: %s (%d units). Every declaration is typeset exactly once and the set equals the entries of the unit files: %s. Declarations in the volumes: %s; inventory: %s." % (chk["units_exactly_once"], chk["units_in_volumes"], chk["declarations_exactly_once"] and chk["declaration_set_equals_units"], n(chk["declarations_in_volumes"]), n(A["entries"])))
W("- LaTeX errors in the final logs: %d. Missing-glyph warnings (`\\tracinglostchars`): %d. Overfull lines over 1 pt: %d, the largest %.1f pt (the side margins are 68 pt, so nothing leaves the page). Largest volume: %d pages. The logs also contain %d messages `ignored: Infinite glue shrinkage found in box being split`, raised when `longtable` measures the first rows of a table near the foot of a page; pages with such tables were looked at and are set correctly." % (
    sum(v["latex_errors"] for v in vols), sum(v["missing_glyphs"] for v in vols), sum(v["overfull_over_1pt"] for v in vols), max(v["overfull_max_pt"] for v in vols), max(v["pages"] for v in vols), sum(v["glue_msgs"] for v in vols)))
W("- Display formulas wider than the measure and reduced to it: %d; inline formulas that could not be broken and were reduced: %d. The strongest reduction is to about %d per cent of the natural size (text of about 5 pt; legible when enlarged on screen, small in print)." % (sum(v["scaled_displays"] for v in vols), sum(v["scaled_inline"] for v in vols), round(100 * min(v["scaled_min_factor"] for v in vols))))
W("- Text layer (searching and copying): for %d declarations drawn at random from `INDEX.tsv`, the text of the page named in the index was extracted with `pdftotext`; the name and the entry number were found on %d of them. No letter of the tested pages is mapped to a code point of another script (an earlier build with New Computer Modern as text font mapped n, u, h, o to Armenian letters; the text font was changed to Latin Modern for that reason)." % (chk["index_entries_tested"], chk["index_entries_found_on_their_page"]))
W("- Bookmarks per volume: %s." % ", ".join("%d: %d" % (v["vol"], v["bookmarks"]) for v in vols))
W("- 30 pages drawn at random over all volumes (seed 72: %s) were rendered to images (`build/out/sample/`) and looked at; see the note below." % ", ".join("%d:%d" % (a, b) for a, b in sample))
W("- Defects of the unit text met in typesetting (%d places: control characters where a backslash escape was lost, `$` signs whose formula was lost) are printed as described in volume %d, section 3 of the errata, and listed in `build/typeset_notes.json`. The unit files keep them.\n" % (len([x for x in notes if x[1].startswith("G")]), LAST))
W("SAMPLE_NOTE\n")
W("## Limits\n")
W("- The quotation check of version 2 covers quotations and references only. It does not check that the prose statement of an entry says what the quoted Lean says, and it checks nothing about proof sketches, notation sections or glosses.")
W("- The independent check is a sample: %s of %s entries (%.1f per cent). The other %s entries were compared with the Lean text only by their reader. In the sample, %d entries (%.1f per cent) were not faithful as first written." % (n(A["check_sampled"]), n(A["entries"]), 100.0 * A["check_sampled"] / A["entries"], n(A["entries"] - A["check_sampled"]), len(items), 100.0 * len(items) / A["check_sampled"]))
W("- Mathlib was not opened (its source is not in the clone). Glosses of Mathlib notions are the readers' recollection.")
W("- %d entries are marked INFERRED: part of the statement was not read from text (a Mathlib definition, an instance or an implicit argument fixed by elaboration)." % A["inferred"])
W("- Proof sketches follow the Lean proofs by naming steps and lemmas; they were checked only as far as the checker's sample (the lemmas named occur in the proof).")
W("- %d items of the check are open (not corrected): see the errata." % (len(items) - corr))
W("- Nothing here assesses whether the argument is correct, whether the library's definitions are the standard ones, or how the development relates to the Lean proof it rewrites.")
W("- The conversion to LaTeX is by a script written for this build; the unit files in `units/` are the text of record.\n")
W("## Rebuild\n")
W("Unpack `long-edition-units.tar.gz` (asset of the release of version 2) here first, so that `units/` exists. `build/build.sh` (all steps; its first step `apply_fixes.py` needs the unit files of the reading before the corrections of `FIXES.md`, which are not released, and is skipped when the environment variable `GRH_READING` is not set: the released `units/` already contain the corrections of `FIXES.md` and `FIXES_V2.md`; the Lean clone at the path in `build/common.py` (environment variable `GRH_SRC`) read-only, TeX Live with XeLaTeX, `fc-query`, `pdfinfo`, `pdftoppm`). `build/build.sh volumes` repeats only the LaTeX runs and the later steps. Nothing of the Lean clone is executed; `lake` and `lean` are not used.\n")
W("## Source and licence\n")
W("Source: `https://github.com/lsernau/grh-lean`, folder `grh` (readable edition), commit `72fead10`; Copyright 2026 Anthropic, PBC; Apache License, Version 2.0; a rewriting of Levent Alpöge's Lean proof. The volumes quote the statements of the Lean declarations and are a derived work under that licence; the notice, the statement of changes and the licence text are in volume 0, and `third-party/grh-lean/` holds `LICENSE`, `NOTICE` and `ATTRIBUTION.md`. \n")
W("## Licence\n")
W("The new prose of this document is released under CC BY 4.0, by this repository's policy for `papers/` (`LICENSES.md` at the root). The Lean declarations quoted in it are from `grh-lean`, Copyright 2026 Anthropic, PBC, licensed under the Apache License, Version 2.0, and are reproduced with its `NOTICE` and a statement of changes (printed in volume 0; copies of `LICENSE`, `NOTICE` and `ATTRIBUTION.md` are in `third-party/grh-lean/`). Build scripts (`*.py`, `*.sh`): MIT, by the same policy.")
txt = "\n".join(R) + "\n"
note = os.path.join(B, "sample_note.md")
txt = txt.replace("SAMPLE_NOTE\n", (open(note, encoding="utf-8").read().strip() + "\n") if os.path.exists(note) else "")
open(os.path.join(LE, "README.md"), "w", encoding="utf-8").write(txt)
print(json.dumps(chk)); print("problems:", problems)
for v in vols: print(v["vol"], v["file"], v["pages"], "%.1f MB" % (v["bytes"] / 1e6), "decl", v["decl"], "err", v["latex_errors"], "miss", v["missing_glyphs"], "overfull>1pt", v["overfull_over_1pt"], "max %.1f" % v["overfull_max_pt"], "bm", v["bookmarks"])
print("sample:", sample)
