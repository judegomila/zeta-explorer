"""Shared paths and parsers for the long edition build. Reads files only."""
import os, re, json
LE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UNITS = os.path.join(LE, "units")
SRC = os.environ.get("GRH_SRC", "grh-lean/grh")            # folder grh of a read-only clone of grh-lean at commit 72fead10
ORIG = os.environ.get("GRH_READING", os.path.join(LE, "reading"))  # the unit files of the reading before the corrections of FIXES.md
HEAD = re.compile(r"^#### (\d+)\. `([^`]*)` \((\w+)\) (src/\S+?\.lean):(\d+) \[(READ|INFERRED)\]\s*$")

def order():
    """List of (part, group index, group title, unit dict) in the order of the volumes."""
    out = []
    n = json.load(open(os.path.join(LE, "order_new.json")))
    for gi, t in enumerate(n["topics"], 1):
        for u in t["units"]: out.append(("New", gi, t["topic"], u))
    l = json.load(open(os.path.join(LE, "order_lib.json")))
    for gi, t in enumerate(l["theories"], 1):
        for u in t["units"]: out.append(("Lib", gi, t.get("title") or t["theory"], u))
    return out

def parse_unit(path):
    """Entries of a unit file: list of dicts k, name, kind, file, line, mark, full."""
    ent = []; incode = False; cur = None
    for ln in open(path, encoding="utf-8").read().split("\n"):
        if ln.startswith("```"): incode = not incode; continue
        if incode: continue
        m = HEAD.match(ln)
        if m:
            cur = {"k": int(m.group(1)), "name": m.group(2), "kind": m.group(3), "file": m.group(4),
                   "line": int(m.group(5)), "mark": m.group(6), "full": None}
            ent.append(cur)
        elif cur is not None and cur["full"] is None and ln.startswith("Full name:"):
            cur["full"] = ln[len("Full name:"):].strip()
    return ent
