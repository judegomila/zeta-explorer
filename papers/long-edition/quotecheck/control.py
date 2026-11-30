#!/usr/bin/env python3
"""control.py: independent control of the class `exact` of quotecheck.py.
It does not use the declaration parser of quotecheck.py: only the heading's file:line of each entry,
the first ```lean block of the entry and the raw lines of the Lean file. An entry passes when the
quoted lines (trailing blanks apart) are consecutive lines of the cited file, the block starts at the
cited line or at most 8 lines before it (attribute line, `... in` prefix line) and contains the cited
line; the last quoted line may be an initial part of its source line (a quotation that ends just
before `:=` ends in the middle of a line).
Run after quotecheck.py:  GRH_SRC=grh-lean/grh python3 -I control.py [results.tsv]
Reads files only; nothing of the clone is executed."""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); LE = os.path.dirname(HERE)
UNITS = os.environ.get("QC_UNITS", os.path.join(LE, "units"))
CLONE = os.environ.get("GRH_SRC", "grh-lean/grh")
TSV = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get("QC_OUT", HERE), "results.tsv")
HEAD = re.compile(r"^#### (\d+)\. `([^`]*)` \((\w+)\) (src/\S+?\.lean):(\d+) \[(READ|INFERRED)\]\s*$")
exact = set()
for i, l in enumerate(open(TSV, encoding="utf-8")):
    p = l.rstrip("\n").split("\t")
    if i and p[8] == "exact": exact.add((p[0], int(p[1])))
files = {}
def src(rel):
    if rel not in files: files[rel] = [x.rstrip() for x in open(os.path.join(CLONE, rel), encoding="utf-8").read().split("\n")]
    return files[rel]
ok = 0; bad = []; at = {}
for uid in sorted(set(u for u, _ in exact)):
    lines = open(os.path.join(UNITS, uid + ".md"), encoding="utf-8").read().split("\n"); i = 0; fence = False
    while i < len(lines):
        if lines[i].startswith("```"): fence = not fence; i += 1; continue
        m = None if fence else HEAD.match(lines[i])
        if not m: i += 1; continue
        k = int(m.group(1)); rel = m.group(4); cited = int(m.group(5)); j = i + 1
        while j < len(lines) and not lines[j].startswith("```lean"): j += 1
        e = j + 1
        while e < len(lines) and not lines[e].startswith("```"): e += 1
        q = [x.rstrip() for x in lines[j + 1:e]]; i = e + 1
        if (uid, k) not in exact: continue
        s = src(rel); hit = None
        for start in range(cited, max(0, cited - 9), -1):
            w = s[start - 1:start - 1 + len(q)]
            if q and len(w) == len(q) and w[:-1] == q[:-1] and w[-1].startswith(q[-1]) and start + len(q) > cited: hit = start; break
        if hit is None: bad.append((uid, k))
        else: ok += 1; at[cited - hit] = at.get(cited - hit, 0) + 1
print("entries classed exact: %d; found verbatim at the cited line (or starting up to 8 lines before it and containing it; last line as an initial part): %d; not found: %d" % (len(exact), ok, len(bad)))
print("start of the quotation, lines before the cited line: %s" % dict(sorted(at.items())))
for b in bad[:50]: print("  not found: %s entry %d" % b)
sys.exit(1 if bad or ok != len(exact) else 0)
