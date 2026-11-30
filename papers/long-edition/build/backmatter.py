#!/usr/bin/env python3
"""Final volume (errata, open points, docstring differences, index of declarations) and INDEX.tsv.
Run after the content volumes are built (build/out/volNN.decl). Writes build/tex/vol<last>.tex, build/tex/bm_*.tex, INDEX.tsv, build/pages.json."""
import sys, os, re, json, collections, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import mdtex, volumes
from mdtex import inline, plain, esc_text, esc_icode, blocks, clean_line
B = os.path.join(LE, "build"); T = os.path.join(B, "tex")
plan = json.load(open(os.path.join(B, "plan.json"))); inv = json.load(open(os.path.join(LE, "inventory.json")))
fixes = json.load(open(os.path.join(B, "fixes.json"))); notes = json.load(open(os.path.join(B, "typeset_notes.json")))
VOL = len(plan) + 1

# ---- pages
upage = {}; dpage = {}; fpage = {}; seenU = collections.Counter(); seenD = collections.Counter()
for v in plan:
    for l in open(os.path.join(B, "out", "vol%02d.decl" % v["vol"]), encoding="utf-8"):
        p = l.strip().split("|")
        if p[0] == "U": upage[p[1]] = (v["vol"], int(p[2])); seenU[p[1]] += 1
        elif p[0] == "D": dpage[(p[1], int(p[2]))] = (v["vol"], int(p[3])); seenD[(p[1], int(p[2]))] += 1
        elif p[0] == "F": fpage.setdefault(p[1], {})[int(p[2])] = (v["vol"], int(p[3]))
def ref(uid, k=None):
    v, p = (dpage[(uid, k)] if k is not None else upage[uid]); return "vol. %d, p. %d" % (v, p)

# ---- INDEX.tsv
rows = []
for part, gi, gt, u in order():
    for e in parse_unit(os.path.join(UNITS, u["id"] + ".md")):
        v, p = dpage[(u["id"], e["k"])]
        rows.append((e["name"], (e["full"] or "").strip("`"), e["kind"], e["file"], e["line"], u["id"], e["k"], e["mark"], v, p))
with open(os.path.join(LE, "INDEX.tsv"), "w", encoding="utf-8") as f:
    f.write("name\tfull_name\tkind\tfile\tline\tunit\tentry\tmark\tvolume\tpage\n")
    for r in sorted(rows, key=lambda r: (r[0].lower(), r[0], r[5], r[6])): f.write("\t".join(str(x) for x in r) + "\n")
filepages = {}
for part, gi, gt, u in order():
    hs = re.findall(r"^### (src/\S+\.lean)\s*$", open(os.path.join(UNITS, u["id"] + ".md"), encoding="utf-8").read(), re.M)
    for i, f in enumerate(hs, 1): filepages[f] = [u["id"]] + list(fpage[u["id"]][i])
json.dump({"units": {k: list(v) for k, v in upage.items()}, "files": filepages, "declarations_typeset": len(dpage),
           "units_typeset_once": all(seenU[u["id"]] == 1 for _, _, _, u in order()) and len(seenU) == 143,
           "declarations_typeset_once": all(c == 1 for c in seenD.values())}, open(os.path.join(B, "pages.json"), "w"), indent=0)

def write(name, lines, heading=None):
    mdtex.WHERE[0] = name
    h = heading or (lambda lv, t: ("\\usec{%s}" if lv <= 2 else "\\uhead{%s}") % inline(t))
    open(os.path.join(T, name + ".tex"), "w", encoding="utf-8").write(mdtex.apply_refine(name, "\n".join(blocks([clean_line(x) for x in lines], heading=h)) + "\n"))

# ---- errata
fixed = collections.defaultdict(list)
for i, x in enumerate(fixes, 1): fixed[(x["unit"], x["entry"])].append(i)
NOTATION_FIX = {("G028", 11): [i for i, x in enumerate(fixes, 1) if x["unit"] == "G028"], ("G048", 73): [i for i, x in enumerate(fixes, 1) if x["unit"] == "G048" and x["entry"] is None]}
items = inv["nonfaithful_items"]; E = []
nfix = 0
E.append("## 1. Items of the independent check classed imprecise or uncertain")
E.append("The independent checker compared a sample of %d of the %d entries with the Lean text (%d in the units of the argument, %d in the units of the library). It classed %d as faithful, %d as imprecise, %d as false and %d as uncertain. The %d items that are not faithful are listed here with the checker's words. \"Corrected\" means that the copy of the unit printed in this edition (`long-edition/units/`) was changed as the checker asked, after the change was verified against the Lean file by `build/apply_fixes.py`; the number refers to section 2. \"Not changed\" means that the unit is printed as the reader wrote it and the item is open. An entry classed uncertain is one whose statement the checker could not decide from the files at hand (in every case because a Mathlib definition or an elaborated signature was not available)." % (
    inv["totals"]["All"]["check_sampled"], inv["totals"]["All"]["entries"], inv["totals"]["New"]["check_sampled"], inv["totals"]["Lib"]["check_sampled"],
    inv["totals"]["All"]["check_faithful"], inv["totals"]["All"]["check_imprecise"], inv["totals"]["All"]["check_false"], inv["totals"]["All"]["check_uncertain"], len(items)))
for it in items:
    key = (it["unit"], it["entry"]); fx = fixed.get(key) or NOTATION_FIX.get(key) or []
    status = "corrected in this edition (correction%s %s)" % ("s" if len(fx) > 1 else "", ", ".join(map(str, fx))) if fx else "not changed"
    nfix += bool(fx)
    E.append("- **%s, entry %d** %s, %s (%s) — %s; %s. %s" % (it["unit"], it["entry"], it["name"], it["where"], ref(it["unit"], it["entry"]), it["class"], status, it["difference"]))
E.append("Of the %d items, %d are corrected in this edition and %d are not changed. The \"To repair\" text of each check file, with the correction the checker proposed, is in `long-edition/units/GNNN.check.md`." % (len(items), nfix, len(items) - nfix))
flag = [u for u in inv["units"] if u["flags"]]
E.append("Units with a flag in the inventory: " + ("none." if not flag else "; ".join("%s: %s" % (u["id"], "; ".join(u["flags"])) for u in flag) + ". No final check reports a false statement, and the coverage gate (every declaration of the unit's Lean files listed once, with kind, file and line) passes for all 143 units."))
E.append("## 2. Corrections applied to the unit files printed here")
E.append("The %d changes below are the only differences between the unit files of the reading and the copies printed in this edition. For a correction of a quoted Lean block only the kind of change is given; old and new text are in `long-edition/FIXES.md`." % len(fixes))
for i, x in enumerate(fixes, 1):
    where = "%s, %s" % (x["unit"], x["where"])
    if x["kind"] == "wording": E.append("%d. %s. Old: %s New: %s Verified: %s." % (i, where, x["old"] if x["old"].rstrip().endswith((".", ";", ":", ",", "$")) else x["old"] + " .", x["new"] if x["new"].rstrip().endswith((".", ";", ":", ",", "$")) else x["new"] + " .", x["verified"]))
    else: E.append("%d. %s. Quoted Lean block: %s." % (i, where, x["verified"]))
E.append("## 3. Defects of the unit text found in typesetting")
E.append("The unit files contain a few places where characters were lost when the unit was written: a backslash escape turned into a control character (for example a carriage return followed by `angle` where `\\rangle` was meant), or a formula between two `$` signs dropped. Control characters are printed here as the escape they came from; the unit files in `long-edition/units/` keep them. A lost formula cannot be restored: the `$` signs are printed as they stand.")
for kind, where, detail in notes:
    if where.startswith("G"): E.append("- %s (%s): %s — `%s`" % (where, ref(where), kind, detail.replace("`", "'")))
write("bm_errata", E)

# ---- open points
O = ["The open points that the readers recorded in the `meta.json` file of each unit, in the order of the volumes: %d points in %d units. They name what a reader could not decide from the files (most often the content of a Mathlib declaration, which is not in the clone, or an instance found by elaboration)." % (
    sum(len(u["open_points"]) for u in inv["units"]), sum(1 for u in inv["units"] if u["open_points"]))]
for u in inv["units"]:
    if not u["open_points"]: continue
    O.append("### %s: %s (%s)" % (u["id"], u["title"], ref(u["id"])))
    for x in u["open_points"]: O.append("- " + " ".join(str(x).split()))
write("bm_open", O)

# ---- docstring differences
D = ["A docstring difference is a place where the docstring of a declaration, read as a statement, differs from the Lean statement below it (an omitted hypothesis, a different constant, a different object). The readers recorded %d; they are collected here from the section \"Docstring differences\" of each unit, in the order of the volumes. The entry numbers are those of the unit." % inv["totals"]["All"]["docstring_differences"]]
for u in inv["units"]:
    t = open(os.path.join(UNITS, u["id"] + ".md"), encoding="utf-8").read().replace("\r\n", "\n")
    m = re.search(r"^## Docstring differences\s*\n(.*?)(?=^## )", t, re.M | re.S)
    body = [x for x in m.group(1).split("\n")] if m else []
    if not any(x.strip() for x in body): continue
    D.append("### %s: %s (%s)" % (u["id"], u["title"], ref(u["id"]))); D += body
write("bm_dd", D)

# ---- index
named = [r for r in rows if r[0] != "instance"]; unnamed = len(rows) - len(named)
KIND = {"theorem": "thm", "lemma": "lem", "def": "def", "abbrev": "abbr", "instance": "inst", "structure": "struct", "class": "class", "inductive": "ind", "alias": "alias"}
def skey(r):
    n = r[0].lstrip("_"); return (unicodedata.normalize("NFKD", n).lower(), r[0], r[5], r[6])
X = []; curh = None
for r in sorted(named, key=skey):
    c = r[0].lstrip("_")[:1]; h = c.upper() if c.isascii() and c.isalpha() else "Symbols and other letters"
    if h != curh: X.append("\\ixhead{%s}" % h); curh = h
    X.append("\\ix{%s}{%s}{%s.%d}{%d:%d}" % (esc_icode(r[0]), KIND.get(r[2], r[2]), r[5], r[6], r[8], r[9]))
open(os.path.join(T, "bm_index.tex"), "w", encoding="utf-8").write("\n".join(X) + "\n")

L = [volumes.head(VOL, "", "errata, open points, docstring differences, index of declarations")]
L.append(volumes.titlepage(VOL, "Errata and imprecisions, open points, docstring differences, index of declarations",
    ["\\textbf{This volume.} The list of the items that the independent check classed imprecise or uncertain, with the corrections applied in this edition; "
     "the open points recorded by the readers of all 143 units; the docstring differences of all units; and an index of the %d named Lean declarations "
     "with unit, entry, volume and page. The same index with all %d declarations, with file and line, is the file \\texttt{INDEX.tsv} beside the volumes." % (len(named), len(rows)),
     volumes.STATUS, volumes.LICENCE]))
L.append("{\\renewcommand\\contentsname{Contents of this volume}\\tableofcontents}")
def part(t, f, pre=""):
    L.append("\\clearpage\\phantomsection\\addcontentsline{toc}{part}{%s}\\markright{%s}{\\raggedright\\Large\\bfseries %s\\par}\\vspace{6pt}" % (t, t, t)); L.append(pre); L.append("\\input{%s}" % f)
part("Errata and imprecisions", "bm_errata")
part("Open points", "bm_open")
part("Docstring differences", "bm_dd")
L.append("\\clearpage\\phantomsection\\addcontentsline{toc}{part}{Index of declarations}\\markright{Index of declarations}{\\raggedright\\Large\\bfseries Index of declarations\\par}\\vspace{6pt}")
L.append("Every named Lean declaration of the development (%d; theorems, lemmas, definitions, abbreviations, structures, classes, inductive types, aliases and named instances), "
         "under the name written in its declaration line, without the namespace. Sorting ignores case and leading underscores. After the name: the kind, the unit and the number of the entry in the unit, "
         "and in bold the volume and the page (\\textbf{3:417} is volume~3, page~417). A name that occurs in several files has one line for each declaration. "
         "The %d unnamed instances are not in this index; they are in \\texttt{INDEX.tsv}, which lists all %d declarations with full name, file and line. "
         "To find a declaration from its file: the table of contents of each volume lists the units, the bookmarks of the PDF list the files of each unit, and the entries of a file stand in the order of the file.\\par\\medskip" % (len(named), unnamed, len(rows)))
L.append("\\begin{multicols}{2}\\footnotesize\\raggedcolumns\\input{bm_index}\\end{multicols}")
L.append("\\end{document}")
open(os.path.join(T, "vol%02d.tex" % VOL), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("final volume %d: %d errata items (%d corrected), %d index lines, %d unnamed instances; units once: %s; declarations typeset: %d" % (
    VOL, len(items), nfix, len(named), unnamed, json.load(open(os.path.join(B, "pages.json")))["units_typeset_once"], len(dpage)))
