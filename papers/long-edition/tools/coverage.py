#!/usr/bin/env python3
"""Coverage gate and unit listing for the reading of grh-lean (readable edition).

Run from OUTSIDE the clone, with `python3 -I`, under scripts/memcap.sh 8. Reads files only;
executes nothing from the clone. The declarations are found with the parser of the scoping pass
(the functions of tools/measure.py, loaded as text without its main()).

usage:
  coverage.py <id>               gate: compare the declarations of the unit's files with the entries of
                                 units/<id>.md (and with units/<id>.meta.json); exit 0 = PASS, 1 = FAIL
  coverage.py <id> --list        print the unit: files, imports, every declaration (key, kind, line,
                                 statement lines, proof lines, docstring yes/no) and the namespace,
                                 `variable`, `include`, `omit`, `open` lines in scope where they change
  coverage.py <id> --sample [N]  print the checker's sample of N (default 25) declarations
  coverage.py <id> --importers   print, for each file of the unit, the files of the development that import it,
                                 with the unit of each
options: --src DIR (default: the clone's grh/), --dir DIR (default: units/ beside tools/)

Entry heading expected in units/<id>.md, one per declaration:
  #### <k>. `<written name>` (<kind>) <src/path/File.lean>:<line> [READ]      (or [INFERRED])
An unnamed instance has the written name `instance`.
"""
import sys, os, re, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.dirname(HERE)
SRC_DEFAULT = __import__("os").environ.get("GRH_SRC", "grh-lean/grh")

def load_parser():
    text = open(os.path.join(HERE, "measure.py"), encoding="utf-8").read()
    cut = text.rfind("\nmain()")
    if cut < 0: sys.exit("measure.py: main() call not found")
    ns = {}
    exec(compile(text[:cut], "measure.py", "exec"), ns)  # our own tool, not a file of the clone
    return ns

def opt(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name)
        if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--"): return sys.argv[i + 1]
        return True
    return default

def key_of(d, f):
    n = d["name"]
    if d["kind"] == "instance" and (not n or n == ":" or n.startswith("[")): n = ""
    return (n or d["kind"]), f, d["line"]

def scopes(path, P):
    """For each code line index: (namespace string, list of scope lines). Text only."""
    text = open(path, encoding="utf-8", errors="replace").read()
    kinds = P["classify_lines"](text); lines = text.split("\n")
    stack = [["file", "", []]]; out = {}; i = 0; n = min(len(lines), len(kinds))
    while i < n:
        ln = lines[i]
        if kinds[i] == "code":
            m = re.match(r"^(namespace)\s+(\S+)|^(?:noncomputable\s+)?(section)\b\s*(\S*)|^(end)\b\s*(\S*)\s*$", ln)
            if m and m.group(1): stack.append(["namespace", m.group(2), []])
            elif m and m.group(3): stack.append(["section", m.group(4), []])
            elif m and m.group(5):
                if len(stack) > 1: stack.pop()
            elif re.match(r"^(variable|include|omit|open|universe|local notation|local instance|attribute \[local|set_option)\b", ln) \
                    and not re.search(r"\bin\s*$", ln):
                blk = [ln.strip()]; bal = sum(ln.count(a) - ln.count(b) for a, b in ("()", "[]", "{}"))
                j = i
                while bal > 0 and j + 1 < n:
                    j += 1; blk.append(lines[j].strip())
                    bal += sum(lines[j].count(a) - lines[j].count(b) for a, b in ("()", "[]", "{}"))
                stack[-1][2].append("L%d: %s" % (i + 1, " ".join(blk)))
        out[i] = (".".join(s[1] for s in stack if s[0] == "namespace"), [x for s in stack for x in s[2]])
        i += 1
    return out, lines, kinds

def unit_decls(u, src, P, want_scope=False):
    res = []
    for f in u["files"]:
        p = os.path.join(src, f)
        m = P["measure_file"](p)
        sc = scopes(p, P) if want_scope else None
        res.append((f, m, sc))
    return res

def parse_md(path):
    H = re.compile(r"^#### (\d+)\. `([^`]*)` \((\w+)\) (src/\S+?\.lean):(\d+) \[(READ|INFERRED)\]\s*$")
    ent = []; text = open(path, encoding="utf-8").read(); cur = None; bad = []
    for ln in text.split("\n"):
        if ln.startswith("#### "):
            m = H.match(ln)
            if not m: bad.append(ln[:120]); cur = None; continue
            cur = {"k": int(m.group(1)), "name": m.group(2), "kind": m.group(3), "file": m.group(4),
                   "line": int(m.group(5)), "mark": m.group(6), "body": []}
            ent.append(cur)
        elif ln.startswith("## ") or ln.startswith("### "): cur = None
        elif cur is not None: cur["body"].append(ln)
    return text, ent, bad

HEADS = ["## Role in the argument", "## Imports from other units", "## Exports used by later units",
         "## Notation", "## Declarations", "## Docstring differences", "## Self-check", "## Reader's log"]

def sample(decls, N):
    """decls: list of (file, d) in order. First and last of each file, then middles, then longest statements."""
    byf = collections.OrderedDict()
    for i, (f, d) in enumerate(decls): byf.setdefault(f, []).append(i)
    pick = []
    def add(i):
        if i not in pick and len(pick) < N: pick.append(i)
    for f, ix in byf.items(): add(ix[0])
    for f, ix in byf.items(): add(ix[-1])
    for f, ix in byf.items(): add(ix[len(ix) // 2])
    rest = sorted((i for i in range(len(decls)) if i not in pick),
                  key=lambda i: (-(decls[i][1]["len"] - decls[i][1]["proof"]), i))
    for i in rest: add(i)
    return sorted(pick)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args: sys.exit(__doc__)
    uid = args[0]
    src = opt("--src", SRC_DEFAULT); udir = opt("--dir", os.path.join(G, "units"))
    if os.path.realpath(os.getcwd()).startswith(os.path.realpath(os.path.dirname(src))):
        sys.exit("run this tool from outside the clone")
    U = {u["id"]: u for u in json.load(open(os.path.join(G, "units.json")))["units"]}
    if uid not in U: sys.exit("unknown unit " + uid)
    u = U[uid]; P = load_parser()
    listing = "--list" in sys.argv
    files = unit_decls(u, src, P, want_scope=listing)
    decls = [(f, d) for f, m, _ in files for d in m["decls"]]
    keys = [key_of(d, f) for f, d in decls]

    if listing:
        print("%s  %s\nfiles %d, lines %d, declarations %d (units.json: %d)" % (uid, u["role"], len(u["files"]),
              sum(m["lines"] for _, m, _ in files), len(decls), u["declarations"]))
        k = 0
        owner = {x.replace("/", ".")[4:-5]: v["id"] for v in U.values() for x in v["files"]}
        for f, m, sc in files:
            print("\n== %s  (%d lines, %d declarations)\nimports: %s" % (f, m["lines"], len(m["decls"]),
                  ", ".join("%s [%s]" % (i, owner.get(i, "Mathlib or other")) for i in m["imports"])))
            scope, lines, kinds = sc; last = None
            for d in m["decls"]:
                k += 1; ns, sl = scope.get(d["line"] - 1, ("", []))
                if (ns, sl) != last:
                    print("  -- scope: namespace %s" % (ns or "(none)"))
                    for x in sl: print("     " + x[:300])
                    last = (ns, sl)
                pre = lines[d["line"] - 2].strip() if d["line"] >= 2 else ""
                name, _, line = key_of(d, f)
                print("  %3d. `%s` (%s) %s:%d  statement %d lines, proof %d lines, docstring %s%s" % (
                    k, name, d["kind"], f, line, d["len"] - d["proof"], d["proof"], "yes" if d["doc"] else "NO",
                    ("  | line above: " + pre[:120]) if re.search(r"\bin\s*$", pre) else ""))
        return 0

    if "--importers" in sys.argv:
        F = json.load(open(os.path.join(HERE, "measure_grh.json")))
        owner = {f: x["id"] for x in U.values() for f in x["files"]}
        for f in u["files"]:
            mod = f[4:-5].replace("/", ".")
            imp = sorted(m for m, v in F.items() if mod in v["imports"])
            print("%s is imported by %d files:" % (f, len(imp)))
            for m in imp: print("   %s  %s" % (owner.get("src/" + m.replace(".", "/") + ".lean", "?"), m))
        return 0

    if "--sample" in sys.argv:
        v = opt("--sample"); N = int(v) if isinstance(v, str) else 25
        pick = sample(decls, N)
        print("%s: sample of %d from %d declarations" % (uid, len(pick), len(decls)))
        for i in pick:
            f, d = decls[i]; name, _, line = key_of(d, f)
            print("  %3d. `%s` (%s) %s:%d" % (i + 1, name, d["kind"], f, line))
        return 0

    # gate
    md = os.path.join(udir, uid + ".md"); meta = os.path.join(udir, uid + ".meta.json")
    fails = []
    if not os.path.exists(md): print("FAIL: no file", md); return 1
    text, ent, bad = parse_md(md)
    cnt = collections.Counter((e["name"], e["file"], e["line"]) for e in ent)
    kset = set(keys)
    missing = [k for k in keys if cnt[k] == 0]
    dup = [k for k, c in cnt.items() if c > 1]
    unknown = [k for k in cnt if k not in kset]
    kind = {key_of(d, f): d["kind"] for f, d in decls}
    wrongkind = [(e["name"], e["line"], e["kind"], kind[(e["name"], e["file"], e["line"])]) for e in ent
                 if (e["name"], e["file"], e["line"]) in kind and kind[(e["name"], e["file"], e["line"])] != e["kind"]]
    nofield = []
    for e in ent:
        b = "\n".join(e["body"])
        need = ["**Statement.**", "**Lean.**", "**Proof.**"]
        lack = [x for x in need if x not in b]
        if "```lean" not in b: lack.append("```lean block")
        if e["mark"] == "INFERRED" and "**Inferred.**" not in b: lack.append("**Inferred.** line")
        if lack: nofield.append("%d. %s: %s" % (e["k"], e["name"], ", ".join(lack)))
    order = [e["k"] for e in ent] != list(range(1, len(ent) + 1))
    heads = [h for h in HEADS if not re.search("^" + re.escape(h) + r"\s*$", text, re.M)]
    read = sum(e["mark"] == "READ" for e in ent); inf = len(ent) - read
    m = re.search(r"^Source: .*?(\d+) files?, ([\d,]+) lines; (\d+) declarations \((\d+) READ, (\d+) INFERRED\)", text, re.M)
    if not m: fails.append("Source line missing or not in the required form")
    else:
        got = (int(m.group(1)), int(m.group(2).replace(",", "")), int(m.group(3)), int(m.group(4)), int(m.group(5)))
        want = (len(u["files"]), sum(mm["lines"] for _, mm, _ in files), len(decls), read, inf)
        if got != want: fails.append("Source line says files/lines/declarations/READ/INFERRED = %s, counted %s" % (got, want))
    dd = len(re.findall(r"^- \*\*DD\d+\*\*", text, re.M))
    if os.path.exists(meta):
        try:
            M = json.load(open(meta))
            want = {"unit": uid, "files": len(u["files"]), "lines": sum(mm["lines"] for _, mm, _ in files),
                    "declarations": len(decls), "listed": len(ent), "read": read, "inferred": inf, "docstring_differences": dd}
            for k, v in want.items():
                if M.get(k) != v: fails.append("meta.json %s = %r, counted %r" % (k, M.get(k), v))
            for k in ("commit", "title", "kinds", "self_check", "words", "external_opened", "automation_steps", "open_points"):
                if k not in M: fails.append("meta.json lacks " + k)
            if "kinds" in M and M["kinds"] != dict(collections.Counter(d["kind"] for _, d in decls)):
                fails.append("meta.json kinds %r, counted %r" % (M["kinds"], dict(collections.Counter(d["kind"] for _, d in decls))))
        except Exception as ex: fails.append("meta.json unreadable: %s" % ex)
    else: fails.append("no file " + meta)
    if re.search(r"\b(Riemann Hypothesis|GRH|RH) (is|has been|is now) (proved|proven|true|established)\b", text, re.I):
        fails.append("the text states in its own voice that the hypothesis is proved")
    print("%s: declarations in files %d (units.json %d), entries %d, READ %d, INFERRED %d, docstring differences %d" % (
        uid, len(decls), u["declarations"], len(ent), read, inf, dd))
    if len(decls) != u["declarations"]: fails.append("parser count differs from units.json (source changed?)")
    def show(label, xs, fmt=lambda x: "`%s` %s:%d" % (x[0], x[1], x[2])):
        if xs:
            fails.append("%s: %d" % (label, len(xs)))
            print(label + ":"); [print("   " + (fmt(x) if not isinstance(x, str) else x)) for x in xs]
    show("MISSING (in the files, not in the unit)", missing)
    show("DUPLICATE entries", dup)
    show("UNKNOWN entries (not a declaration of the unit at that file and line)", unknown)
    show("KIND differs (name, line, written, parser)", [str(x) for x in wrongkind])
    show("entries lacking a field", nofield)
    show("headings not in the required form", bad)
    show("section headings missing", heads)
    if order: fails.append("entries are not numbered 1..n in order")
    for x in fails: print("fail:", x)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

sys.exit(main())
