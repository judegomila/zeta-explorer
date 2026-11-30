#!/usr/bin/env python3
"""Unit files -> LaTeX bodies (build/tex/units/GNNN.tex), glossary -> build/tex/glossary.tex.
Run: scripts/memcap.sh 8 python3 -I build/md2tex.py [unit ids]. Writes build/typeset_notes.json and build/decl_count.json."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import mdtex
from mdtex import inline, plain, blocks, clean_line, esc_icode, esc_text

OUT = os.path.join(LE, "build", "tex", "units"); os.makedirs(OUT, exist_ok=True)
SMALL = ("Self-check", "Reader's log")

def unit_tex(uid):
    mdtex.WHERE[0] = uid
    raw = open(os.path.join(UNITS, uid + ".md"), encoding="utf-8", newline="").read()
    raw = raw.replace("\r\n", "\n")
    L = []; incode = False
    for ln in raw.split("\n"):
        if ln.startswith("```"): incode = not incode; L.append(ln); continue
        L.append(ln if incode else clean_line(ln))
    out = []; i = 0; n = len(L); small = False; ndecl = 0
    m = re.match(r"^# (G\d\d\d): (.*)$", L[0]); assert m and m.group(1) == uid, uid
    out.append("\\unit{%s}{%s}{%s}" % (uid, inline(m.group(2)), plain(m.group(2))))
    i = 1; head = []
    while i < n and not L[i].startswith("## "):
        if L[i].strip(): head.append(inline(L[i].strip()))
        i += 1
    out.append("{\\small " + "\\par ".join(head) + "\\par}\n")
    buf = []
    def flush():
        nonlocal buf
        if buf: blocks(buf, heading=lambda lv, t: "\\uhead{%s}" % inline(t), out=out); buf = []
    while i < n:
        ln = L[i]
        if ln.startswith("```"):
            buf.append(ln); i += 1
            while i < n and not L[i].startswith("```"): buf.append(L[i]); i += 1
            if i < n: buf.append(L[i]); i += 1
            continue
        if ln.startswith("## "):
            flush()
            if small: out.append("\\endgroup"); small = False
            t = ln[3:].strip(); out.append("\\usec{%s}" % esc_text(t))
            if t in SMALL: out.append("\\begingroup\\small"); small = True
            i += 1; continue
        if ln.startswith("### "):
            flush(); t = ln[4:].strip()
            if t.startswith("src/"): out.append("\\ufile{%s}{%s}" % (esc_icode(t), esc_text(t)))
            else: out.append("\\uhead{%s}" % inline(t))
            i += 1; continue
        m = HEAD.match(ln)
        if m:
            flush(); ndecl += 1
            k, name, kind, f, line, mark = m.groups(); full = None; j = i + 1
            if j < n and L[j].startswith("Full name:"): full = L[j][len("Full name:"):].strip(); i = j
            second = "\\code{%s:%s}" % (esc_icode(f), line)
            if full and full.strip("`") != name: second = "full name %s\\quad " % inline(full) + second
            out.append("\\decl{%s}{%s}{%s}{%s}{%s}{%s}" % (uid, k, esc_icode(name), kind, mark, second))
            i += 1; continue
        if ln.startswith("#### "):
            flush(); mdtex.note("heading", "declaration heading not in the required form: " + ln[:80]); out.append("\\uhead{%s}" % inline(ln[5:])); i += 1; continue
        if ln.strip() == "**Lean.**" and i + 1 < n and L[i + 1].startswith("```"): i += 1; continue
        if ln.startswith("**Docstring.**") and len(ln) < 70 and buf and buf[-1].strip() and not buf[-1].startswith(("```", "|", "$$", "- ", "  ")) \
                and not re.match(r"^\d+\. ", buf[-1]) and not buf[-1].rstrip().endswith("$$"):
            rest = ln[len("**Docstring.**"):].strip()
            buf[-1] = buf[-1].rstrip() + " \u2003**Docstring.**" + ("\u00a0" if len(rest) <= 24 and " " not in rest.replace(" (", "(") else " ") + rest; i += 1; continue
        buf.append(ln); i += 1
    flush()
    if small: out.append("\\endgroup")
    out = [x.replace("{\\bfseries Docstring.}", "\\mbox{\\bfseries Docstring.}") for x in out]
    open(os.path.join(OUT, uid + ".tex"), "w", encoding="utf-8").write(mdtex.apply_refine(uid, "\n".join(out) + "\n"))
    return ndecl

def glossary():
    mdtex.WHERE[0] = "GLOSSARY"
    L = [clean_line(x) for x in open(os.path.join(LE, "method", "GLOSSARY.md"), encoding="utf-8").read().split("\n")]
    def h(lv, t):
        if lv == 1: return "{\\raggedright\\large\\bfseries %s\\par}" % inline(t)
        if lv == 2: return "\\usec{%s}" % inline(t)
        return "\\uhead{%s}" % inline(t)
    open(os.path.join(LE, "build", "tex", "glossary.tex"), "w", encoding="utf-8").write(mdtex.apply_refine("glossary", "\n".join(blocks(L, heading=h)) + "\n"))

if __name__ == "__main__":
    ids = [a for a in sys.argv[1:] if re.match(r"G\d\d\d$", a)] or [u["id"] for _, _, _, u in order()]
    counts = {u: unit_tex(u) for u in ids}
    glossary()
    if len(ids) > 100:
        json.dump(counts, open(os.path.join(LE, "build", "decl_count.json"), "w"))
        json.dump(mdtex.NOTES, open(os.path.join(LE, "build", "typeset_notes.json"), "w"), ensure_ascii=False, indent=0)
    import collections
    print(len(ids), "units,", sum(counts.values()), "declarations;", dict(collections.Counter(k for k, _, _ in mdtex.NOTES)))
