#!/usr/bin/env python3
"""Read a LaTeX log; for each paragraph of a unit that has an overfull line, raise its level in build/refine.json.
Level 1: more break points inside inline formulas and Lean names of that paragraph. Level 2: a formula that still
does not fit is set as one box and scaled to the line width; Lean text may break after any character.
md2tex.py applies refine.json. Usage: refine.py LOG [LOG ...]"""
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, "refine.json")
R = json.load(open(P)) if os.path.exists(P) else {}
n = 0
for log in sys.argv[1:]:
    cur = None
    for ln in open(log, encoding="utf-8", errors="replace"):
        for m in re.finditer(r"\(\./(?:units/)?(G\d\d\d|glossary|[a-z_]+)\.tex", ln): cur = m.group(1)
        m = re.match(r"Overfull \\hbox \(([\d.]+)pt too wide\) in (paragraph|alignment) at lines (\d+)--(\d+)", ln)
        if m and cur and float(m.group(1)) > 1.0 and m.group(2) == "paragraph":
            d = R.setdefault(cur, {})
            for k in range(int(m.group(3)), int(m.group(4)) + 1):
                d[str(k)] = min(d.get(str(k), 0) + 1, 3); n += 1
json.dump(R, open(P, "w"), indent=0, sort_keys=True)
print("refine: %d overfull paragraph lines; levels now:" % n, {l: sum(1 for d in R.values() for v in d.values() if v == l) for l in (1, 2, 3)})
