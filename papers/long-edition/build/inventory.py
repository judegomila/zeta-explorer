#!/usr/bin/env python3
"""Inventory of the unit readings. Run: scripts/memcap.sh 8 python3 -I build/inventory.py [--units DIR]
Writes INVENTORY.md and inventory.json beside units/. Runs tools/coverage.py (the gate of the reading)
once per unit against the Lean files; reads files only, executes nothing from the Lean clone."""
import sys, os, re, json, subprocess, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

udir = UNITS
if "--units" in sys.argv: udir = sys.argv[sys.argv.index("--units") + 1]
label = "long-edition/units (text of record, with the recorded fixes)" if os.path.samefile(udir, UNITS) else udir

def unit_stats(uid):
    p = os.path.join(udir, uid + ".md"); text = open(p, encoding="utf-8").read()
    lines = text.split("\n"); incode = False; prose = 0; code = 0; sec = None; opn = []
    for ln in lines:
        if ln.startswith("```"): incode = not incode; continue
        if incode: code += 1; continue
        if ln.strip(): prose += 1
        if ln.startswith("**Open point.**"): opn.append(ln)
    ent = parse_unit(p)
    dd = re.findall(r"^- \*\*(DD\d+)\*\*(.*)$", text, re.M)
    return {"md_lines": len(lines), "prose_lines": prose, "lean_quote_lines": code,
            "words": len(text.split()), "entries": len(ent),
            "read": sum(e["mark"] == "READ" for e in ent), "inferred": sum(e["mark"] == "INFERRED" for e in ent),
            "theorems_lemmas": sum(e["kind"] in ("theorem", "lemma") for e in ent),
            "docstring_differences": len(dd), "inline_open_points": len(opn)}

def gate(uid):
    r = subprocess.run([sys.executable, "-I", os.path.join(LE, "tools", "coverage.py"), uid, "--src", SRC, "--dir", udir],
                       capture_output=True, text=True, cwd=LE)
    out = r.stdout.strip().split("\n")
    m = re.match(r"\S+: declarations in files (\d+) \(units.json (\d+)\), entries (\d+), READ (\d+), INFERRED (\d+), docstring differences (\d+)", out[0])
    return {"pass": r.returncode == 0 and out[-1] == "PASS", "fresh_count": int(m.group(1)) if m else None,
            "units_json": int(m.group(2)) if m else None, "output": out if r.returncode else out[:1]}

ROW = re.compile(r"^\|\s*(\d+)\s*\|(.*)\|\s*(faithful|imprecise|false|uncertain)\s*\|(.*)\|\s*$")
def parse_check(path):
    t = open(path, encoding="utf-8").read()
    g = re.search(r"^Gate: (\S+)", t, re.M); v = re.search(r"^Verdict: (\S+)", t, re.M)
    s = re.search(r"^Sample: (\d+) entries", t, re.M)
    c = re.search(r"^Counts: faithful (\d+), imprecise (\d+), false (\d+), uncertain (\d+)", t, re.M)
    # first table only (later tables belong to "Earlier rounds")
    cut = t.find("\n## "); head = t if cut < 0 else t[:cut]
    rows = []
    for ln in head.split("\n"):
        m = ROW.match(ln)
        if m:
            mid = m.group(2); j = mid.rfind("|")
            rows.append({"entry": int(m.group(1)), "name": mid[:j].strip(), "where": mid[j + 1:].strip(),
                         "class": m.group(3), "difference": m.group(4).strip()})
    rep = re.search(r"^## To repair\s*\n(.*?)(?=^## |\Z)", t, re.M | re.S)
    cnt = collections.Counter(r["class"] for r in rows)
    res = {"file": os.path.basename(path), "gate": g.group(1) if g else None, "verdict": v.group(1) if v else None,
           "sampled": int(s.group(1)) if s else None,
           "faithful": int(c.group(1)), "imprecise": int(c.group(2)), "false": int(c.group(3)), "uncertain": int(c.group(4)),
           "table_rows": len(rows), "table_counts": dict(cnt),
           "nonfaithful": [r for r in rows if r["class"] != "faithful"],
           "to_repair": rep.group(1).strip() if rep else ""}
    res["consistent"] = (res["sampled"] == len(rows) == res["faithful"] + res["imprecise"] + res["false"] + res["uncertain"]
                         and all(cnt.get(k, 0) == res[k] for k in ("faithful", "imprecise", "false", "uncertain")))
    return res

units = []; seen = collections.Counter()
for part, gi, gt, u in order():
    uid = u["id"]; seen[uid] += 1
    M = json.load(open(os.path.join(udir, uid + ".meta.json")))
    st = unit_stats(uid); gt_ = gate(uid)
    c2 = os.path.join(udir, uid + ".check2.md"); c1 = os.path.join(udir, uid + ".check.md")
    chk = parse_check(c2 if os.path.exists(c2) else c1)
    earlier = [parse_check(c1)] if os.path.exists(c2) else []
    flags = []
    if not gt_["pass"]: flags.append("coverage gate FAIL")
    if st["entries"] != M["declarations"] or M["listed"] != st["entries"] or gt_["fresh_count"] != st["entries"]:
        flags.append("declaration counts differ (entries %s, meta %s/%s, Lean files %s)" % (st["entries"], M["declarations"], M["listed"], gt_["fresh_count"]))
    if st["read"] != M["read"] or st["inferred"] != M["inferred"]: flags.append("READ/INFERRED differ from meta.json")
    if st["docstring_differences"] != M["docstring_differences"]: flags.append("docstring differences differ from meta.json")
    if chk["false"]: flags.append("check reports %d false statement(s)" % chk["false"])
    if chk["verdict"] != "PASS" or chk["gate"] != "PASS": flags.append("check verdict %s, gate %s" % (chk["verdict"], chk["gate"]))
    if not chk["consistent"]: flags.append("check file: Sample/Counts lines and table rows disagree")
    for e in earlier:
        if e["verdict"] != "PASS": flags.append("earlier check round (%s) ended in %s; unit repaired and checked again (%s)" % (e["file"], e["verdict"], chk["file"]))
    units.append({"id": uid, "part": part, "group_index": gi, "group": gt, "title": M["title"], "folder": u.get("folder"),
                  "files": [f["path"] if isinstance(f, dict) else f for f in u["files"]],
                  "lean_lines": M["lines"], "declarations_meta": M["declarations"], "listed_meta": M["listed"],
                  "declarations_lean_files": gt_["fresh_count"], "gate_pass": gt_["pass"], "gate_output": gt_["output"],
                  **st, "kinds": M["kinds"], "open_points": M.get("open_points", []),
                  "self_check": M.get("self_check"), "check": chk, "earlier_checks": earlier, "flags": flags})
missing = [k for k in sorted(set(x[:4] for x in os.listdir(udir) if re.match(r"G\d\d\d\.md$", x))) if seen[k] != 1]

def tot(sel):
    us = [u for u in units if sel(u)]
    t = {"units": len(us)}
    for k in ("lean_lines", "declarations_meta", "declarations_lean_files", "entries", "read", "inferred", "theorems_lemmas",
              "md_lines", "prose_lines", "lean_quote_lines", "words", "docstring_differences"):
        t[k] = sum(u[k] for u in us)
    t["files"] = sum(len(u["files"]) for u in us)
    t["open_points"] = sum(len(u["open_points"]) for u in us)
    for k in ("sampled", "faithful", "imprecise", "false", "uncertain"): t["check_" + k] = sum(u["check"][k] for u in us)
    t["gate_fail"] = sum(not u["gate_pass"] for u in us)
    t["units_flagged"] = sum(bool(u["flags"]) for u in us)
    return t
totals = {"New": tot(lambda u: u["part"] == "New"), "Lib": tot(lambda u: u["part"] == "Lib"), "All": tot(lambda u: True)}
items = [dict(unit=u["id"], part=u["part"], **r) for u in units for r in u["check"]["nonfaithful"]]
json.dump({"source": "lsernau/grh-lean @72fead10, grh/ (readable edition)", "units_dir": label, "totals": totals,
           "units_not_exactly_once_in_order": missing, "nonfaithful_items": items, "units": units},
          open(os.path.join(LE, "inventory.json"), "w"), ensure_ascii=False, indent=1)

L = []; W = L.append
W("# Inventory of the unit readings of grh-lean (readable edition, commit 72fead10)\n")
W("Generated by `build/inventory.py`; do not edit. Unit files read from: %s.\n" % label)
W("Columns. *decl (meta / Lean / listed)*: declarations in `meta.json`, a fresh count from the Lean files by `tools/coverage.py`, "
  "entries in the unit file. *gate*: result of `tools/coverage.py` (every declaration of the unit's files listed once, with kind, "
  "file and line, the required fields and the counts of the header and of `meta.json`). *prose*: non-blank lines outside the quoted Lean blocks. "
  "*DD*: docstring differences. *OP*: open points (`meta.json`). *check*: the independent checker's sample: sampled, faithful, imprecise, false, uncertain.\n")
W("## Totals\n")
W("| part | units | Lean files | Lean lines | decl (meta) | decl (Lean files) | entries | READ | INFERRED | theorems and lemmas | unit lines | prose lines | words | DD | OP | sampled | faithful | imprecise | false | uncertain | gate fails |")
W("|---|" + "---:|" * 20)
for k in ("New", "Lib", "All"):
    t = totals[k]
    W("| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d | %d |" % (
        k, t["units"], t["files"], t["lean_lines"], t["declarations_meta"], t["declarations_lean_files"], t["entries"], t["read"], t["inferred"],
        t["theorems_lemmas"], t["md_lines"], t["prose_lines"], t["words"], t["docstring_differences"], t["open_points"],
        t["check_sampled"], t["check_faithful"], t["check_imprecise"], t["check_false"], t["check_uncertain"], t["gate_fail"]))
W("\nUnits in `units/` that do not occur exactly once in `order_new.json` + `order_lib.json`: %s.\n" % (", ".join(missing) or "none"))
W("## Flags\n")
fl = [u for u in units if u["flags"]]
if not fl: W("None: every coverage gate passes, no final check reports a false statement.\n")
for u in fl:
    for f in u["flags"]: W("- %s: %s" % (u["id"], f))
W("\n## Items the checker classed imprecise, false or uncertain (%d)\n" % len(items))
FX = os.path.join(LE, "build", "fixes.json"); fxs = json.load(open(FX)) if os.path.exists(FX) else []
fxk = {(x["unit"], x["entry"]) for x in fxs} | ({("G028", 11), ("G048", 73)} if fxs else set())
W("Status: *corrected* = the correction asked for by the checker was applied in the copy under `long-edition/units/` after a test against the Lean file (`FIXES.md`, %d changes); *not changed* = printed as the reader wrote it, listed in the errata of the final volume.\n" % len(fxs))
W("| unit | entry | declaration | file:line | class | status | difference reported by the checker |\n|---|---:|---|---|---|---|---|")
for it in items: W("| %s | %d | %s | %s | %s | %s | %s |" % (it["unit"], it["entry"], it["name"], it["where"], it["class"], "corrected" if (it["unit"], it["entry"]) in fxk else "not changed", it["difference"].replace("|", "\\|")))
for part in ("New", "Lib"):
    W("\n## Units of %s\n" % ("the argument (src/New and the three top files)" if part == "New" else "the library (src/Lib)"))
    W("| unit | group | files | Lean lines | decl (meta / Lean / listed) | gate | unit lines | prose | READ | INFERRED | DD | OP | check: sampled / faithful / imprecise / false / uncertain | check file |")
    W("|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---|---|")
    for u in units:
        if u["part"] != part: continue
        c = u["check"]
        W("| %s | %d. %s | %d | %d | %d / %d / %d | %s | %d | %d | %d | %d | %d | %d | %d / %d / %d / %d / %d | %s |" % (
            u["id"], u["group_index"], u["group"], len(u["files"]), u["lean_lines"], u["declarations_meta"], u["declarations_lean_files"], u["entries"],
            "PASS" if u["gate_pass"] else "FAIL", u["md_lines"], u["prose_lines"], u["read"], u["inferred"], u["docstring_differences"],
            len(u["open_points"]), c["sampled"], c["faithful"], c["imprecise"], c["false"], c["uncertain"], c["file"]))
open(os.path.join(LE, "INVENTORY.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print(json.dumps(totals, indent=1)); print("flags:", sum(len(u["flags"]) for u in units), "items:", len(items), "missing:", missing)
