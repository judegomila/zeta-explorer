#!/usr/bin/env python3
"""quotecheck.py: program-check of the QUOTATIONS and REFERENCES of the long and short editions
against the Lean source (text only; nothing of the clone is executed, compiled or imported).

Run (from anywhere outside the clone; GRH_SRC = folder grh of a clone of grh-lean at commit 72fead10;
optional QC_UNITS, QC_SHORT, QC_OUT override the unit folder, the TeX folder of the short edition and the
output folder):
  GRH_SRC=grh-lean/grh python3 -I long-edition/quotecheck/quotecheck.py            full run, writes results
  ... quotecheck.py --show CLASS [N] [SEED]     print N entries of a class, quotation beside source
  ... quotecheck.py --entry G012 34             print one entry in the same form
The full run also writes proposed_fixes.json and PROPOSED_FIXES.md (a patch list; no unit file is edited)
and repeats the check on copies in memory with the patches applied.

For every entry of long-edition/units/G???.md (heading
  #### <k>. `<name>` (<kind>) <src/path/File.lean>:<line> [READ|INFERRED]
followed by `Full name:` and one ```lean block) the script checks:
  (a) the cited file exists in the clone;
  (b) a declaration with that written name is declared in that file (own parser, below);
  (c) the cited line is the line of the declaration keyword (offset = cited - keyword line);
  (d) the quoted block against the source text of that declaration.
It also checks the kind, the `Full name:` field (namespace context) and, for the short edition,
every \\lean{name}{file} and \\leanalso{name}{file} tag of short-proof/tex/p01..p10.tex, inputs.tex.

Classes of (d):
  exact                       the quoted lines are the source lines, character for character (trailing
                              blanks apart), from the first attribute line or the keyword line; the quote
                              ends at the end of the signature (just before the top-level `:=`, `where`
                              or first `|`), or just after that token, or at the end of the declaration.
  exact after normalisation   the same after removing comments and docstrings on both sides and
                              collapsing white space (sub-cases recorded in `norm`: comments/docstrings
                              elided, white space, attribute line not quoted, `... in` prefix quoted).
  truncated, marked           the signature is complete, part of the body is not quoted, and the entry
                              says so (a comment in the block such as `-- body: lines A–B`, or a sentence
                              after the block such as "(The proof fields ... are not quoted.)").
  truncated, unmarked         the quote stops inside the signature, or stops inside the body (or leaves
                              body lines out) with no mark.
  differs                     none of the above: some quoted text is not the source text.
  name not found / file not found.
"""
import sys, os, re, json, collections, random

HERE = os.path.dirname(os.path.abspath(__file__))
LE = os.path.dirname(HERE)
REPO = os.path.dirname(LE)
UNITS = os.environ.get("QC_UNITS", os.path.join(LE, "units"))            # unit files (unpack long-edition-units.tar.gz)
SHORT = os.environ.get("QC_SHORT", os.path.join(REPO, "short-proof", "tex"))
CLONE = os.environ.get("GRH_SRC", "grh-lean/grh")   # folder grh of a read-only clone of grh-lean at commit 72fead10
OUT = os.environ.get("QC_OUT", HERE)                # where the result files are written
TOL_BEFORE = 0   # stated tolerance of (c): see line_status()

KINDS = ["theorem", "lemma", "def", "abbrev", "structure", "class", "instance", "inductive", "alias",
         "opaque", "axiom", "example"]
MODS = ["private", "protected", "noncomputable", "unsafe", "partial", "nonrec", "public", "scoped", "local"]
PREFIX_CMDS = ["omit", "open", "set_option", "seal", "unseal", "include", "variable", "attribute", "universe"]
OPEN_B = "([{⟨⦃"; CLOSE_B = ")]}⟩⦄"

# ----------------------------------------------------------------------------------------------
# Lean text: comments, declarations, signatures
# ----------------------------------------------------------------------------------------------
def mask(text):
    """Same length as text; comments (`--` to end of line, nested `/- -/`, so also docstrings) replaced
    by blanks, new lines kept. String literals are respected."""
    out = []; i = 0; n = len(text); depth = 0; instr = False
    while i < n:
        c = text[i]
        if depth > 0:
            if text.startswith("/-", i): depth += 1; out.append("  "); i += 2
            elif text.startswith("-/", i): depth -= 1; out.append("  "); i += 2
            else: out.append("\n" if c == "\n" else " "); i += 1
        elif instr:
            if c == "\\" and i + 1 < n: out.append(text[i:i + 2]); i += 2
            else:
                if c == '"': instr = False
                out.append(c); i += 1
        elif c == '"': instr = True; out.append(c); i += 1
        elif text.startswith("/-", i): depth = 1; out.append("  "); i += 2
        elif text.startswith("--", i):
            j = text.find("\n", i); j = n if j < 0 else j
            out.append(" " * (j - i)); i = j
        else: out.append(c); i += 1
    return "".join(out)

def norm_map(masked, lo, hi, keep_space=True):
    """Normalised string of masked[lo:hi] (white space runs -> one blank, or removed) and, for each
    character of it, the offset in masked of the source character."""
    s = []; pos = []; pending = False
    for i in range(lo, hi):
        c = masked[i]
        if c.isspace():
            pending = bool(s)
        else:
            if pending and keep_space: s.append(" "); pos.append(i)
            pending = False
            s.append(c); pos.append(i)
    return "".join(s), pos

def comment_lines(text):
    """The lines of text that carry comment characters (after masking they differ)."""
    mm = mask(text)
    return [a for a, b in zip(text.split("\n"), mm.split("\n")) if a != b]

def skip_attr(m, i):
    """m[i:] starts with '@['; return index after the matching ']'."""
    d = 0; n = len(m)
    while i < n:
        if m[i] == "[": d += 1
        elif m[i] == "]":
            d -= 1
            if d == 0: return i + 1
        i += 1
    return n

WORD = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")

def sig_end(m, i, end, kind):
    """Offset of the token that ends the signature (top-level `:=`, `where`, or a `|` that starts a
    line and begins an alternative), searching masked text m[i:end]; `end` if there is none.
    Returns (offset, token)."""
    depth = 0; lets = 0; matches = 0; line_start = False; instr = False
    j = i
    while j < end:
        c = m[j]
        if instr:
            if c == "\\": j += 2; continue
            if c == '"': instr = False
            j += 1; continue
        if c == '"': instr = True; j += 1; continue
        if c == "«":
            k = m.find("»", j); j = (k + 1) if 0 <= k < end else end; continue
        if c == "\n": line_start = True; j += 1; continue
        if c.isspace(): j += 1; continue
        ls = line_start; line_start = False
        if c in OPEN_B: depth += 1; j += 1; continue
        if c in CLOSE_B: depth = max(0, depth - 1); j += 1; continue
        if depth == 0:
            if m.startswith(":=", j):
                if lets > 0: lets -= 1; j += 2; continue
                return j, ":="
            if c == "|" and ls and matches == 0:
                if kind == "inductive": return j, "|"
                a = m.find("=>", j, end); b = m.find(":=", j, end)
                if a >= 0 and (b < 0 or a < b): return j, "|"
            w = WORD.match(m, j)
            if w and (j == 0 or not (m[j - 1].isalnum() or m[j - 1] in "_.'")):
                t = w.group(0)
                nxt = m[w.end()] if w.end() < len(m) else " "
                if nxt not in "'.!?" or t == "where":
                    if t == "where" and not (nxt.isalnum() or nxt in "_'"): return j, "where"
                    if t in ("let", "have", "letI", "haveI"): lets += 1
                    if t == "match": matches += 1      # `match ... with | ...` inside a statement
                j = w.end(); continue
        else:
            w = WORD.match(m, j)
            if w: j = w.end(); continue
        j += 1
    return end, ""

class Decl:
    __slots__ = ("file", "kind", "name", "names", "ns", "full", "fulls", "start", "kw", "kwline", "startline",
                 "end", "sig", "term", "prefix_start", "prefixline", "docline", "mods", "attrs", "idx")

def parse_lean(path, rel):
    """Declarations of one Lean file. Every command starts in column 0 (checked over the tree: no
    declaration keyword is indented); a chunk is the text from one column-0 code line to the next."""
    raw = open(path, encoding="utf-8").read()
    m = mask(raw)
    starts = [0] if raw and not raw[0].isspace() and m[0] != " " else []
    for x in re.finditer(r"\n(?=\S)", m): starts.append(x.end())
    line_of = lambda off: raw.count("\n", 0, off) + 1
    nl = [-1] + [x.start() for x in re.finditer("\n", raw)]
    import bisect
    line_of = lambda off: bisect.bisect_left(nl, off)
    stack = []            # ("namespace", name) / ("section", name)
    decls = []; other = collections.Counter()
    pend_start = None; pend_prefix = None
    for ci, s in enumerate(starts):
        e = starts[ci + 1] if ci + 1 < len(starts) else len(m)
        if pend_start is None: pend_start = s
        j = s; mods = []; attrs = []
        while True:
            while j < e and m[j].isspace(): j += 1
            if m.startswith("@[", j):
                k = skip_attr(m, j); attrs.append(m[j:k]); j = k; continue
            w = WORD.match(m, j)
            if w and w.group(0) in MODS and w.end() <= e:
                mods.append(w.group(0)); j = w.end(); continue
            break
        if j >= e:                       # attributes / modifiers only: belongs to the next chunk
            continue
        w = WORD.match(m, j); t = w.group(0) if w else m[j]
        if t == "section" or (t == "namespace"):
            a = m[w.end():e].split()
            comps = [x.strip("«»") for x in a[0].split(".")] if a else [""]
            for x in comps: stack.append((t, x))      # `namespace A.B` opens two levels; `end B` closes one
            pend_start = None; pend_prefix = None; continue
        if t == "end":
            a = m[w.end():e].split()
            for _ in range(len(a[0].split(".")) if a else 1):
                if stack: stack.pop()
            pend_start = None; pend_prefix = None; continue
        if t == "deriving" and not re.match(r"deriving\s+instance\b", m[j:e]) and decls and not mods and not attrs:
            # `deriving C1, C2` after a definition belongs to that definition
            ee = e
            while ee > j and m[ee - 1].isspace(): ee -= 1
            decls[-1].end = ee
            pend_start = None; pend_prefix = None; continue
        if t == "deriving" or t not in KINDS:
            # a command; `... in` at its end makes it a prefix of the next declaration
            if t in PREFIX_CMDS and re.search(r"\bin\s*$", m[j:e]):
                if pend_prefix is None: pend_prefix = pend_start
                pend_start = None
                continue
            other[t] += 1
            pend_start = None; pend_prefix = None; continue
        d = Decl(); d.file = rel; d.kind = t; d.mods = mods; d.attrs = attrs
        d.start = pend_start; d.kw = j; d.kwline = line_of(j); d.startline = line_of(d.start)
        d.prefix_start = pend_prefix; d.prefixline = line_of(pend_prefix) if pend_prefix is not None else None
        # end of the chunk without trailing blanks
        ee = e
        while ee > j and m[ee - 1].isspace(): ee -= 1
        d.end = ee
        k = w.end()
        while k < e and m[k] in " \t": k += 1
        if t == "class":                     # `class abbrev Name`, `class inductive Name`
            w2 = WORD.match(m, k)
            if w2 and w2.group(0) in ("abbrev", "inductive"):
                k = w2.end()
                while k < e and m[k] in " \t": k += 1
        if t == "instance" and m.startswith("(priority", k):
            k = m.find(")", k) + 1
            while k < e and m[k] in " \t\n": k += 1
        names = []
        if t == "alias" and m[k] == "⟨":
            k2 = m.find("⟩", k)
            names = [x.strip() for x in m[k + 1:k2].split(",") if x.strip() != "_"]
            written = names[0] if names else ""
        else:
            nm = re.match(r"[^\s:({\[⦃]+", m[k:e])
            written = nm.group(0) if nm else ""
            if written.endswith("."): written = written[:-1]       # name.{u}
            if written == "where" or written.startswith(":="): written = ""
            names = [written] if written else []
        d.name = written if written else ("instance" if t == "instance" else "")
        d.names = names
        d.ns = ".".join(x[1] for x in stack if x[0] == "namespace")
        def full(nm):
            if nm.startswith("_root_."): return nm[7:]
            return (d.ns + "." + nm) if d.ns else nm
        d.fulls = [full(x) for x in names]; d.full = d.fulls[0] if d.fulls else ""
        d.sig, d.term = sig_end(m, w.end(), d.end, t)
        # docstring just above the declaration
        d.docline = None
        b = (pend_prefix if pend_prefix is not None else d.start)
        k = b
        while k > 0 and raw[k - 1].isspace(): k -= 1
        if k >= 2 and raw[k - 2:k] == "-/":
            o = raw.rfind("/-", 0, k)
            # nested comments inside docstrings are rare; take the nearest opener that is a docstring
            o2 = raw.rfind("/--", 0, k)
            if o2 >= 0 and mask(raw[o2:k]).strip() == "": d.docline = line_of(o2)
        d.idx = len(decls); decls.append(d)
        pend_start = None; pend_prefix = None
    return {"raw": raw, "mask": m, "decls": decls, "other": other, "line_of": line_of, "nl": nl}

_cache = {}
def lean_file(rel):
    """rel like 'src/New/Main.lean'; None if the file does not exist."""
    if rel not in _cache:
        p = os.path.join(CLONE, rel)
        _cache[rel] = parse_lean(p, rel) if os.path.isfile(p) else None
    return _cache[rel]

def all_lean_files():
    out = []
    for dp, dn, fn in os.walk(os.path.join(CLONE, "src")):
        dn.sort()
        for f in sorted(fn):
            if f.endswith(".lean"): out.append(os.path.relpath(os.path.join(dp, f), CLONE))
    return out

# ----------------------------------------------------------------------------------------------
# Unit files
# ----------------------------------------------------------------------------------------------
HEAD = re.compile(r"^#### (\d+)\. `([^`]*)` \((\w+)\) (src/\S+?\.lean):(\d+) \[(READ|INFERRED)\]\s*$")

TEXT_OVERRIDE = {}      # unit id -> text, used only by the dry run of the proposed fixes
def unit_text(uid):
    if uid in TEXT_OVERRIDE: return TEXT_OVERRIDE[uid]
    return open(os.path.join(UNITS, uid + ".md"), encoding="utf-8").read()

def parse_unit(uid):
    lines = unit_text(uid).split("\n")
    ent = []; cur = None; incode = False; i = 0
    for i, ln in enumerate(lines):
        if ln.startswith("```"):
            if cur is not None:
                if not incode:
                    if cur["block"] is None: cur["block"] = []; cur["block_start"] = i + 1; cur["_open"] = True
                    else: cur["blocks"] += 1
                else:
                    if cur.get("_open"): cur["block_end"] = i + 1; cur["_open"] = False
            incode = not incode; continue
        if incode:
            if cur is not None and cur.get("_open"): cur["block"].append(ln)
            continue
        mm = HEAD.match(ln)
        if mm:
            cur = {"unit": uid, "k": int(mm.group(1)), "name": mm.group(2), "kind": mm.group(3), "file": mm.group(4),
                   "line": int(mm.group(5)), "mark": mm.group(6), "full": None, "block": None, "blocks": 1,
                   "head_line": i + 1, "after": [], "before": []}
            ent.append(cur)
        elif ln.startswith("## ") or ln.startswith("### "): cur = None
        elif cur is not None:
            if cur["full"] is None and ln.startswith("Full name:"): cur["full"] = ln[len("Full name:"):].strip()
            if cur["block"] is not None and not cur.get("_open") and not cur.get("_proof"):
                if ln.startswith("**Proof.**") or ln.startswith("**Docstring.**") or ln.startswith("**Inferred.**"): cur["_proof"] = True
                else: cur["after"].append(ln)
            if cur["block"] is None and ln.startswith("**Lean.**"): cur["before"].append(ln)
    for e in ent:
        for k in ("_open", "_proof"): e.pop(k, None)
    return ent

def order():
    out = []
    n = json.load(open(os.path.join(LE, "order_new.json")))
    for t in n["topics"]:
        for u in t["units"]: out.append(("New", u["id"]))
    l = json.load(open(os.path.join(LE, "order_lib.json")))
    for t in l["theories"]:
        for u in t["units"]: out.append(("Lib", u["id"]))
    return out

def volumes():
    """(unit, entry) -> volume number, from INDEX.tsv (the index of the typeset volumes)."""
    vol = {}
    rows = open(os.path.join(LE, "INDEX.tsv"), encoding="utf-8").read().split("\n")
    hdr = rows[0].split("\t")
    iu, ie, iv = hdr.index("unit"), hdr.index("entry"), hdr.index("volume")
    for r in rows[1:]:
        c = r.split("\t")
        if len(c) > iv: vol[(c[iu], int(c[ie]))] = c[iv]
    return vol

# ----------------------------------------------------------------------------------------------
# The comparison of one quotation with one declaration
# ----------------------------------------------------------------------------------------------
MARK_IN = re.compile(r"body|lines? \d|…|\.\.\.|omitted|elided|not quoted|proof|fields?|cut|continues|rest", re.I)
MARK_AFTER = re.compile(r"not quoted|not shown|not reproduced|omitted|elided|is cut|are cut|truncated|abridged|"
                        r"quote(d)? (stops|ends|only)|only the (signature|first|statement)|"
                        r"body (is|runs|occupies|continues)|(lines?|fields?) [^.]{0,80}(follow|continue)|remaining (lines|fields)|"
                        r"rest of the (body|definition|declaration)", re.I)

def quote_marks(e, F, d):
    """Explicit marks of omission: comment lines of the block that are not source lines and name an
    omission; sentences after (or before) the block that say something is not quoted."""
    marks = []
    src_lines = set(x.strip() for x in F["raw"][d.start:d.end].split("\n"))
    for ln in e["block"]:
        s = ln.strip()
        if s.startswith("--") and s not in src_lines and MARK_IN.search(s): marks.append(("in block", s))
        elif s in ("…", "...", "⋯", "-- …", "-- ..."): marks.append(("in block", s))
    for ln in e["after"] + [x[len("**Lean.**"):] for x in e["before"]]:
        if MARK_AFTER.search(ln): marks.append(("beside block", ln.strip()[:200]))
    return marks

def where_ends(F, d, p):
    """Position p (offset in the file, exclusive end of the quoted prefix) relative to the declaration."""
    m = F["mask"]
    if p < d.sig and m[p:d.sig].strip() != "": return "in signature"
    if m[p:d.end].strip() == "": return "full declaration"
    t = m[d.sig:p].strip() if p > d.sig else ""
    if t == "": return "signature"
    if re.fullmatch(r"(:=|where|\|)(\s*(by|calc))?", t): return "signature and its end token"
    return "in body"

def compare(e, F, d):
    """Returns dict: cls, extent, norm (list of normalisation notes), marks, detail."""
    raw = F["raw"]; m = F["mask"]
    q = [x.rstrip() for x in e["block"]]
    while q and not q[-1]: q.pop()
    while q and not q[0]: q.pop(0)
    res = {"norm": [], "marks": quote_marks(e, F, d), "detail": ""}
    qtext = "\n".join(q)
    if not qtext.strip():
        res["cls"] = "differs"; res["extent"] = "empty"; res["detail"] = "empty quotation"; return res
    cands = [("", d.start)]
    after_attr = d.kw
    # start of the modifiers (after the attributes)
    j = d.start
    while True:
        while j < d.kw and m[j].isspace(): j += 1
        if m.startswith("@[", j): j = skip_attr(m, j); continue
        break
    if j != d.start: cands.append(("attribute not quoted", j))
    if d.prefix_start is not None: cands.append(("`... in` prefix quoted", d.prefix_start))
    if d.docline is not None:
        o = F["nl"][d.docline - 1] + 1
        cands.append(("docstring quoted", o))
    # level A: verbatim lines
    for note, s in cands:
        ls = raw.rfind("\n", 0, s) + 1
        if raw[ls:s].strip(): continue
        src = raw[ls:d.end].split("\n")
        if len(q) > len(src): continue
        ok = all(q[i] == src[i].rstrip() for i in range(len(q) - 1)) and src[len(q) - 1].startswith(q[-1])
        if ok:
            p = ls + sum(len(x) + 1 for x in src[:len(q) - 1]) + len(q[-1])
            ext = where_ends(F, d, p)
            res["extent"] = ext; res["verbatim"] = True
            if note: res["start"] = note
            return finish(res, d)
    # level B/C: normalised prefix
    qm = mask(qtext)
    for keep in (True, False):
        qn, _ = norm_map(qm, 0, len(qm), keep)
        if not qn: break
        for note, s in cands:
            sn, pos = norm_map(m, s, d.end, keep)
            if sn.startswith(qn) or qn.startswith(sn):
                if len(qn) > len(sn):
                    continue        # the quote runs past the declaration: handled as differs below
                p = pos[len(qn) - 1] + 1
                # the prefix must end at a token boundary
                if len(qn) < len(sn) and keep and sn[len(qn)] != " " and (sn[len(qn)].isalnum() and qn[-1].isalnum()):
                    continue
                res["extent"] = where_ends(F, d, p); res["verbatim"] = False
                if note: res["start"] = note
                srcseg = raw[s:p]
                src_c = set(x.strip() for x in comment_lines(srcseg)); q_c = set(x.strip() for x in comment_lines(qtext))
                if src_c - q_c: res["norm"].append("comments or docstrings of the source not quoted")
                if q_c - src_c: res["norm"].append("quote has comment lines that are not source lines")
                if not keep: res["norm"].append("white space inside tokens / lines joined")
                if not res["norm"]: res["norm"].append("white space only")
                return finish(res, d)
    # level G: quoted lines are source lines in order, with lines left out
    qn_lines = [" ".join(x.split()) for x in qm.split("\n")]
    qn_lines = [x for x in qn_lines if x]
    for note, s in cands[:2]:
        ls = raw.rfind("\n", 0, s) + 1
        offs = []; o = ls
        for x in m[ls:d.end].split("\n"):
            offs.append((o, " ".join(x.split()))); o += len(x) + 1
        offs = [(o, x) for o, x in offs if x]
        i = 0; gaps = []; last = None; okk = True; firstgap = None
        for k, ql in enumerate(qn_lines):
            j = i
            while j < len(offs) and offs[j][1] != ql:
                # last quoted line may be a source line cut before its end token
                if k == len(qn_lines) - 1 and offs[j][1].startswith(ql) and re.fullmatch(r"\s*(:=|where|:=\s*by)?", offs[j][1][len(ql):]): break
                j += 1
            if j >= len(offs): okk = False; break
            if j > i: gaps.append((offs[i][0], offs[j][0]))
            if k == 0 and j > 0: okk = False; break
            i = j + 1
        if okk and qn_lines:
            gap_in_sig = any(a < d.sig for a, b in gaps)
            tail = (i < len(offs))
            res["verbatim"] = False
            if note: res["start"] = note
            if gap_in_sig:
                res["cls"] = "differs"; res["extent"] = "signature lines left out"
                res["detail"] = "%d source line group(s) of the signature are not in the quote" % sum(1 for a, b in gaps if a < d.sig)
                return res
            res["extent"] = "body lines left out" if gaps else "in body"
            if not gaps and not tail: res["extent"] = "full declaration"
            return finish(res, d)
    # differs: locate the first difference
    qn, _ = norm_map(qm, 0, len(qm), False)
    best = (-1, "", 0)
    for note, s in cands[:2]:
        sn, pos = norm_map(m, s, d.end, False)
        k = 0
        while k < min(len(qn), len(sn)) and qn[k] == sn[k]: k += 1
        if k > best[0]: best = (k, sn, pos[min(k, len(pos) - 1)] if pos else s)
    k, sn, off = best
    res["cls"] = "differs"; res["extent"] = "text differs"
    res["detail"] = "first difference after %d non-blank characters (source line %d): quote `%s` / source `%s`" % (
        k, F["line_of"](off), qn[max(0, k - 25):k + 40], sn[max(0, k - 25):k + 40])
    res["diff_in_sig"] = off < d.sig
    return res

def finish(res, d):
    ext = res["extent"]; marked = bool(res["marks"])
    body_is_statement = d.kind in ("structure", "class", "inductive")
    if ext == "in signature":
        res["cls"] = "truncated, unmarked" if not marked else "truncated, marked"
        res["sig_cut"] = True
    elif ext in ("in body", "body lines left out"):
        res["cls"] = "truncated, marked" if marked else "truncated, unmarked"
    elif ext in ("signature", "signature and its end token") and marked:
        res["cls"] = "truncated, marked"
    elif ext in ("signature", "signature and its end token") and body_is_statement and d.term in ("where", "|", ":="):
        res["cls"] = "truncated, unmarked"      # the fields or constructors are the statement
    else:
        res["cls"] = "exact" if res.get("verbatim") else "exact after normalisation"
    return res

# ----------------------------------------------------------------------------------------------
# References: file, name, line, kind, full name
# ----------------------------------------------------------------------------------------------
_global = None
def global_index():
    global _global
    if _global is None:
        byfull = collections.defaultdict(list); bywritten = collections.defaultdict(list)
        for rel in all_lean_files():
            F = lean_file(rel)
            for d in F["decls"]:
                for f in d.fulls: byfull[f].append(d)
                for n in (d.names or [d.name]): bywritten[n].append(d)
        _global = (byfull, bywritten)
    return _global

def name_matches(d, name):
    if d.name == name: return True
    if name in d.names or name in d.fulls: return True
    return any(f.endswith("." + name) for f in d.fulls)

def find_decl(e):
    """-> (status, F, d, note). status: ok / file not found / name not found."""
    F = lean_file(e["file"])
    if F is None:
        return "file not found", None, None, ""
    name = e["name"]
    c = [d for d in F["decls"] if d.name == name]
    how = "written name"
    if not c:
        c = [d for d in F["decls"] if name_matches(d, name)]; how = "name matches the full name or one alias name"
    if not c:
        byfull, bywritten = global_index()
        o = bywritten.get(name, []) + [d for f, ds in byfull.items() if f == name or f.endswith("." + name) for d in ds]
        o = sorted(set((d.file, d.kwline) for d in o))
        at = [d for d in F["decls"] if d.kwline == e["line"]]
        note = ""
        if o: note = "declared in " + ", ".join("%s:%d" % x for x in o[:4])
        if at: note += ("; " if note else "") + "the declaration at the cited line is `%s` (%s)" % (at[0].name, at[0].kind)
        return "name not found", F, (at[0] if at else None), note
    d = min(c, key=lambda d: (abs(d.kwline - e["line"]), d.kwline))
    return "ok", F, d, how

def line_status(e, d):
    """offset = cited line - line of the declaration keyword. Tolerance: the cited line is accepted when it
    lies between the first line of the docstring / `... in` prefix / attribute lines of the declaration and
    its keyword line (class 'within the head'); anything else is 'wrong line'."""
    off = e["line"] - d.kwline
    lo = min(x for x in (d.startline, d.prefixline, d.docline) if x is not None)
    if off == 0: return off, "keyword line"
    if lo - TOL_BEFORE <= e["line"] < d.kwline: return off, "within the head (docstring, attribute or `... in` lines)"
    return off, "wrong line"

def full_status(e, d):
    f = e["full"] or ""
    names = [x[7:] if x.startswith("_root_.") else x for x in re.findall(r"`([^`]+)`", f)]
    if d.kind == "instance" and not d.names:
        return "unnamed instance"
    if not names: return "no name given"
    if all(any(n == x for x in d.fulls) for n in names) and len(names) >= 1: return "agrees"
    if any(n in d.fulls for n in names): return "agrees"
    return "differs"

# ----------------------------------------------------------------------------------------------
# Short edition
# ----------------------------------------------------------------------------------------------
GAP = r"(?:%[^\n]*\n|\s)*"
TAG = re.compile(r"\\(lean|leanalso)(?:\[([^\]]*)\])?" + GAP + r"\{([^{}]*)\}" + GAP + r"\{([^{}]*)\}")

def short_edition():
    r"""Every \lean / \leanalso tag (arguments may continue after `%` and a line end); `ibid.` is the
    file of the tag before it in the same .tex file. A name is found in the cited file when a
    declaration of that file has that written name or a full name ending in `.name`."""
    byfull, bywritten = global_index()
    rows = []
    for fn in ["p%02d.tex" % i for i in range(1, 11)] + ["inputs.tex"]:
        text = open(os.path.join(SHORT, fn), encoding="utf-8").read()
        text = "\n".join("" if ln.lstrip().startswith("%") else ln for ln in text.split("\n"))
        prev = None
        for mm in TAG.finditer(text):
            name = mm.group(3).replace("\\_", "_").strip(); f = mm.group(4).strip()
            ibid = f.rstrip(".") == "ibid"
            if ibid: f = prev
            else: prev = f
            rel = "src/" + (f or "") + ".lean"
            F = lean_file(rel) if f else None
            r = {"tex": fn, "tex_line": text.count("\n", 0, mm.start()) + 1, "macro": mm.group(1), "name": name, "file": f, "ibid": ibid}
            hits = [d for d in (F["decls"] if F else []) if name_matches(d, name)]
            if hits:
                r["cls"] = "found"; r["line"] = hits[0].kwline
                r["full"] = [x for x in hits[0].fulls if x == name or x.endswith("." + name)][:1] or hits[0].fulls[:1]
                r["n_hits"] = len(hits)
            else:
                o = [d for n, ds in bywritten.items() if n == name for d in ds]
                o += [d for fl, ds in byfull.items() if fl == name or fl.endswith("." + name) for d in ds]
                o = sorted(set((d.file, d.kwline) for d in o))
                if o: r["cls"] = "found in another file"; r["elsewhere"] = ["%s:%d" % x for x in o[:6]]
                else: r["cls"] = "not found"
                r["file_exists"] = F is not None
            rows.append(r)
    return rows

# ----------------------------------------------------------------------------------------------
# Main run
# ----------------------------------------------------------------------------------------------
def check_all():
    vol = volumes(); res = []
    for part, uid in order():
        for e in parse_unit(uid):
            r = {"unit": uid, "entry": e["k"], "name": e["name"], "kind": e["kind"], "file": e["file"], "line": e["line"],
                 "part": part, "volume": vol.get((uid, e["k"])), "head_line": e["head_line"],
                 "block_start": e.get("block_start"), "block_end": e.get("block_end"), "blocks": e["blocks"]}
            st, F, d, note = find_decl(e)
            r["ref"] = st; r["ref_note"] = note
            if st != "ok":
                r["cls"] = st
                if d is not None: r["at_line_decl_line"] = d.kwline
                if d is not None and e["block"] is not None:      # compare with the declaration at the cited line
                    c = compare(e, F, d); r["quote_vs_decl_at_line"] = c["cls"]; r["at_line_name"] = d.name
            else:
                r["decl_line"] = d.kwline; r["decl_kind"] = d.kind; r["decl_full"] = d.fulls
                r["offset"], r["line_status"] = line_status(e, d)
                r["kind_ok"] = (d.kind == e["kind"])
                r["full_status"] = full_status(e, d); r["full_written"] = e["full"]
                if e["block"] is None:
                    r["cls"] = "differs"; r["extent"] = "no lean block"; r["detail"] = "no lean block"
                else:
                    c = compare(e, F, d)
                    for k in ("cls", "extent", "norm", "detail", "sig_cut", "diff_in_sig", "start"):
                        if k in c: r[k] = c[k]
                    r["marks"] = [x[1] for x in c["marks"]]
                    # the stated body lines of a mark `-- body: lines A–B`
                    for x in r["marks"]:
                        mm = re.search(r"lines? (\d+)\s*[–-]\s*(\d+)", x)
                        if mm and re.match(r"--\s*body\b", x):
                            a, b = int(mm.group(1)), int(mm.group(2))
                            sl = F["line_of"](d.sig); el = F["line_of"](d.end - 1)
                            # first line with code after the end token of the signature
                            o = d.sig + len(d.term); mk = F["mask"]
                            while o < d.end and mk[o].isspace(): o += 1
                            fc = F["line_of"](o)
                            r["mark_lines"] = [a, b]; r["body_lines"] = [sl, fc, el]
                            r["mark_lines_ok"] = (a in (sl, sl + 1, fc) and b == el)
            res.append((r, e, F, d))
    return res

CLASSES = ["exact", "exact after normalisation", "truncated, marked", "truncated, unmarked", "differs",
           "name not found", "file not found"]

def show(r, e, F, d, out=sys.stdout):
    w = out.write
    w("=" * 100 + "\n%s.%d `%s` (%s) %s:%d  class=%s extent=%s\n" % (r["unit"], r["entry"], r["name"], r["kind"], r["file"],
      r["line"], r["cls"], r.get("extent")))
    w("  ref=%s %s offset=%s (%s) kind_ok=%s full=%s norm=%s\n  marks=%s\n  detail=%s\n" % (r["ref"], r.get("ref_note"),
      r.get("offset"), r.get("line_status"), r.get("kind_ok"), r.get("full_status"), r.get("norm"), r.get("marks"), r.get("detail")))
    w("--- quote (md lines %s-%s)\n" % (r.get("block_start"), r.get("block_end")))
    for x in (e["block"] or []): w("  Q| " + x + "\n")
    for x in e["after"]:
        if x.strip(): w("  after| " + x[:160] + "\n")
    if d is not None:
        s = d.prefix_start if d.prefix_start is not None else d.start
        txt = F["raw"][F["raw"].rfind("\n", 0, s) + 1:d.end].split("\n")
        l0 = F["line_of"](s)
        sl = F["line_of"](d.sig)
        w("--- source %s lines %d-%d (keyword line %d, signature ends line %d token %r)\n" % (d.file, l0, l0 + len(txt) - 1, d.kwline, sl, d.term))
        lim = max(len(e["block"] or []) + 6, 14)
        for i, x in enumerate(txt[:lim]): w("  S%5d| %s\n" % (l0 + i, x))
        if len(txt) > lim: w("  S     | ... (%d more lines)\n" % (len(txt) - lim))

def show_diff(r, e, F, d, out=sys.stdout):
    import difflib
    w = out.write
    w("== %s.%d `%s` (%s) %s:%d  %s | %s | start=%s norm=%s marks=%s\n" % (r["unit"], r["entry"], r["name"], r["kind"], r["file"][4:],
      r["line"], r["cls"], r.get("extent"), r.get("start"), r.get("norm"), r.get("marks")))
    if d is None: return
    s = d.prefix_start if (d.prefix_start is not None and r.get("start")) else d.start
    src = [x.rstrip() for x in F["raw"][F["raw"].rfind("\n", 0, s) + 1:d.end].split("\n")]
    q = [x.rstrip() for x in e["block"]]
    n = 0
    for x in difflib.ndiff(src, q):
        if x[0] in "+-":
            n += 1
            if n <= 14: w("   " + x[:150] + "\n")
    if n > 14: w("   ... %d more differing lines\n" % (n - 14))
    for x in e["after"]:
        if x.strip(): w("   after| " + x[:150] + "\n")

# ----------------------------------------------------------------------------------------------
# Proposed corrections (written as a patch list; the unit files are never edited by this script)
# ----------------------------------------------------------------------------------------------
def rule_quote(F, d, with_prefix=False, force=None):
    """The quotation of declaration d by the rule of method/READER_INSTRUCTIONS_GRH.md section 5:
    from the attribute line or keyword to just before the top-level `:=` / `where` / first `|`;
    def, abbrev, instance: the whole declaration if it has at most 12 lines after the signature line,
    otherwise the signature and `-- body: lines A–B`; structure, class, inductive: the whole
    declaration without the docstrings of the fields. Source lines are copied unchanged."""
    raw = F["raw"]; m = F["mask"]; lo = F["line_of"]
    lines = raw.split("\n"); ml = m.split("\n")
    s_line = lo(d.start); e_line = lo(d.end - 1)
    out = []
    if with_prefix and d.prefix_start is not None:
        for i in range(lo(d.prefix_start), s_line):
            if ml[i - 1].strip(): out.append(lines[i - 1].rstrip())
    mode = force
    if mode is None:
        if d.kind in ("structure", "class", "inductive"): mode = "fields"
        elif d.kind in ("def", "abbrev", "instance"):
            sig_line = lo(d.sig) if d.term else e_line
            mode = "whole" if e_line - sig_line <= 12 else "sig+mark"
        else: mode = "sig"
    if mode == "whole":
        out += [lines[i - 1].rstrip() for i in range(s_line, e_line + 1)]
    elif mode == "fields":
        out += [lines[i - 1].rstrip() for i in range(s_line, e_line + 1) if ml[i - 1].strip() or not lines[i - 1].strip()]
        out = [x for x in out if x.strip()]
    else:
        sig_line = lo(d.sig)
        col = d.sig - (F["nl"][sig_line - 1] + 1)
        out += [lines[i - 1].rstrip() for i in range(s_line, sig_line)]
        last = lines[sig_line - 1][:col].rstrip() if d.term else lines[sig_line - 1].rstrip()
        if last.strip(): out.append(last)
        if mode == "sig+mark" and d.term:
            o = d.sig + len(d.term)
            while o < d.end and m[o].isspace(): o += 1
            out.append("-- body: lines %d–%d" % (lo(o), e_line))
    return out

def propose_fixes(res, short):
    patches = []; human = []
    def verify(e, F, d, new):
        e2 = dict(e); e2["block"] = new
        c = compare(e2, F, d)
        return c["cls"], c.get("extent")
    for r, e, F, d in res:
        base = {"unit": r["unit"], "entry": r["entry"], "name": r["name"], "lean": "%s:%d" % (r["file"], r["line"]),
                "target": "long-edition/units/%s.md" % r["unit"], "volume": r["volume"], "part": r["part"]}
        if r["cls"] == "name not found" and d is not None:
            lines = unit_text(r["unit"]).split("\n"); old = lines[r["head_line"] - 1]
            decl = d.names[0] if d.names else d.name
            if decl.startswith("_root_.") and False: decl = decl[7:]
            new = old.replace("`%s`" % r["name"], "`%s`" % decl, 1)
            x = dict(base); x.update({"kind": "heading name", "class": "wrong reference (name)",
                "start_line": r["head_line"], "end_line": r["head_line"], "old": [old], "new": [new],
                "reason": "the heading name `%s` is not a declared name; %s declared at the cited line is `%s`%s" % (
                    r["name"], d.kind, decl, (" (the alias declares " + " and ".join("`%s`" % n for n in d.names) + ")") if len(d.names) > 1 else ""),
                "requires": "the coverage gate (tools/coverage.py with the parser of tools/measure.py) keys entries by the old written name; "
                            "change the name rule there in the same step, and regenerate INDEX.tsv and the index of volume 11",
                "verified": "the declaration at %s:%d has this name (quotecheck parser); quotation class against it: %s" % (r["file"], d.kwline, r.get("quote_vs_decl_at_line"))})
            patches.append(x)
            if len(d.names) > 1: human.append(dict(base, kind="alias with two names", note="the alias at the cited line declares two names (%s); one heading carries both" % ", ".join(d.names)))
            continue
        if r["ref"] != "ok" or e["block"] is None: continue
        why = None; force = None
        q0 = (e["block"][0].strip() if e["block"] else "")
        pref = d.prefix_start is not None and q0 == F["raw"][d.prefix_start:].split("\n")[0].strip()
        if r["cls"] == "differs":
            why = "quotation error: " + ("the quoted text is not the source text (%s)" % r.get("detail", ""))
            # the cases found: the end token `where` of a structure or class is missing
            n_new = rule_quote(F, d, pref)
            qn = "".join("".join(mask("\n".join(e["block"])).split())); sn = "".join("".join(mask("\n".join(n_new)).split()))
            if sn.replace("where", "", 1) == qn or sn == qn.replace("where", "", 0):
                why = "quotation error: the token `where` that ends the signature is missing from the quote"
        elif r["cls"] == "truncated, unmarked" and r.get("extent") == "in signature":
            why = "quotation error: the quote stops inside the signature (at an inner `:=`); the rest of the statement is missing"
        elif r["cls"] == "truncated, unmarked":
            if d.kind in ("theorem", "lemma"):
                why = "quotation error: the quote runs past the end of the signature and stops inside the body (at an inner `:=`)"
            else:
                why = "quotation error: part of the body is quoted and the rest is left out with no mark"
        elif r.get("mark_lines_ok") is False:
            why = "quotation error: the mark says body lines %d–%d; the body ends at line %d" % (r["mark_lines"][0], r["mark_lines"][1], r["body_lines"][2])
            force = "sig+mark"
        if why is None: continue
        new = rule_quote(F, d, pref, force)
        if r.get("mark_lines_ok") is False:
            # keep the quote, change only the numbers of the mark
            new = [re.sub(r"lines? \d+\s*[–-]\s*\d+", "lines %d–%d" % (r["body_lines"][1], r["body_lines"][2]), x) if re.match(r"\s*--\s*body", x) else x for x in e["block"]]
        cls, ext = verify(e, F, d, new)
        x = dict(base); x.update({"kind": "quotation", "class": "quotation error in our text",
            "start_line": r["block_start"] + 1, "end_line": r["block_end"] - 1, "old": list(e["block"]), "new": new,
            "reason": why, "source_lines": "%s lines %d-%d" % (d.file, d.startline, F["line_of"](d.end - 1)),
            "verified": "new block against the source: %s (%s)" % (cls, ext)})
        if cls not in ("exact", "exact after normalisation", "truncated, marked"): x["verified"] = "NOT VERIFIED: " + x["verified"]
        patches.append(x)
    for i, x in enumerate(patches, 1): x["id"] = i
    for r in short:
        if r["cls"] != "found":
            human.append({"kind": "short edition tag", "target": "short-proof/tex/%s" % r["tex"], "line": r["tex_line"],
                          "name": r["name"], "file": r["file"], "class": r["cls"], "note": r.get("elsewhere", "")})
    return {"format": "each patch replaces lines start_line..end_line (1-based, inclusive) of `target` (path from the repository root); "
                      "`old` must equal those lines; apply the patches of one file from the last to the first. "
                      "A quotation patch replaces the lines between the ```lean fence and the closing fence.",
            "source": "lsernau/grh-lean, folder grh, commit 72fead10", "patches": patches, "human_look": human}

def dry_run(fixes):
    """Apply the patches to copies in memory, run the whole check again, return the class totals."""
    by = collections.defaultdict(list)
    for x in fixes["patches"]: by[x["unit"]].append(x)
    bad = []
    for uid, ps in by.items():
        lines = unit_text(uid).split("\n")
        for x in sorted(ps, key=lambda x: -x["start_line"]):
            if lines[x["start_line"] - 1:x["end_line"]] != x["old"]: bad.append(x["id"]); continue
            lines[x["start_line"] - 1:x["end_line"]] = x["new"]
        TEXT_OVERRIDE[uid] = "\n".join(lines)
    res = check_all()
    TEXT_OVERRIDE.clear()
    rows = [x[0] for x in res]
    cnt = collections.Counter(r["cls"] for r in rows)
    touched = sorted(set((x["unit"], x["entry"]) for x in fixes["patches"]))
    vols = collections.Counter(x["volume"] for x in {(x["unit"], x["entry"]): x for x in fixes["patches"]}.values())
    return {"by_class": {c: cnt.get(c, 0) for c in CLASSES}, "patches_not_applicable": bad, "entries_changed": len(touched),
            "units_changed": sorted(by), "volumes": {k: vols[k] for k in sorted(vols, key=int)},
            "mark_lines": dict(collections.Counter(str(r.get("mark_lines_ok")) for r in rows if "mark_lines_ok" in r))}

def write_fixes(fixes, after, summary):
    fixes = dict(fixes); fixes["dry_run"] = after
    json.dump(fixes, open(os.path.join(OUT, "proposed_fixes.json"), "w"), ensure_ascii=False, indent=1)
    o = []; w = o.append
    w("# Proposed corrections to the long edition (not applied)\n")
    w("Generated by `quotecheck.py`. The unit files were not edited. `proposed_fixes.json` holds the same list in a form a script can apply: "
      "each patch names the file, the first and last line to replace (1-based, inclusive), the present lines (`old`) and the new lines (`new`); "
      "patches of one file are applied from the last to the first. Every new quotation was compared by the script with the Lean file "
      "(commit 72fead10) and its class is given.\n")
    w("Totals: %d patches in %d entries of %d unit files. Dry run (patches applied to copies in memory, whole check repeated): %s.\n" % (
        len(fixes["patches"]), after["entries_changed"], len(after["units_changed"]), ", ".join("%s %d" % (c, n) for c, n in after["by_class"].items())))
    kinds = collections.OrderedDict()
    for x in fixes["patches"]: kinds.setdefault((x["class"], re.sub(r"lines \d+–\d+; the body ends at line \d+", "a wrong line range", x["reason"].split(":", 1)[1].strip()) if x["kind"] == "quotation" else "the heading name is not the declared name"), []).append(x)
    w("| kind | patches |\n|---|---|")
    for k, v in kinds.items(): w("| %s: %s | %d |" % (k[0], k[1], len(v)))
    w("")
    req = [x for x in fixes["patches"] if x["kind"] == "heading name"]
    if req: w("Note on the %d heading-name patches: %s.\n" % (len(req), req[0]["requires"]))
    for x in fixes["patches"]:
        w("## %d. %s entry %d, `%s`, %s (volume %s): %s\n" % (x["id"], x["unit"], x["entry"], x["name"], x["lean"], x["volume"], x["kind"]))
        w("%s.\n" % x["reason"].rstrip("."))
        w("File `%s`, lines %d to %d. Old:\n" % (x["target"], x["start_line"], x["end_line"]))
        fence = "```lean" if x["kind"] == "quotation" else "```text"
        w(fence); o.extend(x["old"]); w("```\n"); w("New:\n"); w(fence); o.extend(x["new"]); w("```\n")
        w("Check: %s.\n" % x["verified"])
    w("## Items for a human look (no patch)\n")
    for h in fixes["human_look"]:
        w("- " + "; ".join("%s: %s" % (k, v) for k, v in h.items() if v not in ("", None)))
    open(os.path.join(OUT, "PROPOSED_FIXES.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")

def write_tables(summary, rows, short, fixes, after):
    o = []; w = o.append
    short_names = ["exact", "exact after norm.", "truncated, marked", "truncated, unmarked", "differs", "name not found", "file not found"]
    def tab(title, keyf, keys, label):
        w("### " + title + "\n"); w("| %s | entries | %s |" % (label, " | ".join(short_names))); w("|---|--:|" + "--:|" * len(CLASSES))
        for k in keys:
            sub = [r for r in rows if keyf(r) == k]
            if not sub: continue
            c = collections.Counter(r["cls"] for r in sub)
            w("| %s | %d | %s |" % (k, len(sub), " | ".join(str(c.get(x, 0)) for x in CLASSES)))
        c = collections.Counter(r["cls"] for r in rows)
        w("| all | %d | %s |\n" % (len(rows), " | ".join(str(c.get(x, 0)) for x in CLASSES)))
    tab("By part", lambda r: r["part"], ["New", "Lib"], "part")
    tab("By typeset volume", lambda r: "volume " + str(r["volume"]), ["volume %d" % i for i in range(1, 11)], "volume")
    w("### By class and extent of the quotation\n"); w("| class | extent | entries |\n|---|---|--:|")
    for k, v in summary["by_extent"].items():
        a, b = k.split(" | "); w("| %s | %s | %d |" % (a, b if b != "None" else "(reference)", v))
    w("")
    w("### By kind of declaration\n"); w("| kind | entries | %s |" % " | ".join(short_names)); w("|---|--:|" + "--:|" * len(CLASSES))
    for k, n in collections.Counter(r["kind"] for r in rows).most_common():
        c = collections.Counter(r["cls"] for r in rows if r["kind"] == k)
        w("| %s | %d | %s |" % (k, n, " | ".join(str(c.get(x, 0)) for x in CLASSES)))
    w("")
    w("### Short edition tags\n"); w("| file | tags | found | found in another file | not found |\n|---|--:|--:|--:|--:|")
    for f in ["p%02d.tex" % i for i in range(1, 11)] + ["inputs.tex"]:
        c = collections.Counter(r["cls"] for r in short if r["tex"] == f)
        w("| %s | %d | %d | %d | %d |" % (f, sum(c.values()), c["found"], c["found in another file"], c["not found"]))
    c = collections.Counter(r["cls"] for r in short)
    w("| all | %d | %d | %d | %d |\n" % (len(short), c["found"], c["found in another file"], c["not found"]))
    open(os.path.join(OUT, "TABLES.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")

def main():
    a = sys.argv[1:]
    if os.path.realpath(os.getcwd()).startswith(os.path.realpath(CLONE)): sys.exit("run from outside the clone")
    res = check_all()
    if a and a[0] == "--entry":
        for r, e, F, d in res:
            if r["unit"] == a[1] and r["entry"] == int(a[2]): show(r, e, F, d)
        return
    if a and a[0] == "--show":
        b = [x for x in a if x != "--diff"]
        cls = b[1]; n = int(b[2]) if len(b) > 2 else 40; seed = int(b[3]) if len(b) > 3 else 1
        flt = b[4] if len(b) > 4 else None
        pool = [x for x in res if x[0]["cls"] == cls or cls == "any" or cls in (x[0].get("norm") or [])
                or (cls.startswith("extent:") and x[0].get("extent") == cls[7:])]
        if flt: pool = [x for x in pool if flt in json.dumps(x[0], ensure_ascii=False)]
        random.Random(seed).shuffle(pool)
        sys.stdout.write("pool %d\n" % len(pool))
        for x in pool[:n]: (show_diff if "--diff" in a else show)(*x)
        return
    rows = [x[0] for x in res]
    short = short_edition()
    cnt = collections.Counter(r["cls"] for r in rows)
    summary = {"entries": len(rows), "by_class": {c: cnt.get(c, 0) for c in CLASSES},
               "by_part": {p: {c: sum(1 for r in rows if r["part"] == p and r["cls"] == c) for c in CLASSES} for p in ("New", "Lib")},
               "by_volume": {}, "by_extent": {}, "offsets": {}, "line_status": {}, "kind_mismatch": 0, "full_status": {},
               "norm_notes": {}, "mark_lines": {}, "short": {}}
    for v in sorted(set(r["volume"] for r in rows), key=lambda x: (x is None, int(x) if x and x.isdigit() else 0)):
        summary["by_volume"][str(v)] = {c: sum(1 for r in rows if r["volume"] == v and r["cls"] == c) for c in CLASSES}
    ce = collections.Counter((r["cls"], r.get("extent")) for r in rows)
    summary["by_extent"] = {"%s | %s" % k: v for k, v in sorted(ce.items(), key=lambda x: (CLASSES.index(x[0][0]), str(x[0][1])))}
    summary["offsets"] = {str(k): v for k, v in sorted(collections.Counter(r.get("offset") for r in rows if "offset" in r).items())}
    summary["line_status"] = dict(collections.Counter(r.get("line_status") for r in rows if "line_status" in r))
    summary["kind_mismatch"] = sum(1 for r in rows if r.get("kind_ok") is False)
    summary["full_status"] = dict(collections.Counter(r.get("full_status") for r in rows if "full_status" in r))
    summary["norm_notes"] = dict(collections.Counter(n for r in rows for n in (r.get("norm") or [])))
    summary["mark_lines"] = dict(collections.Counter(str(r.get("mark_lines_ok")) for r in rows if "mark_lines_ok" in r))
    summary["blocks_not_one"] = [(r["unit"], r["entry"]) for r in rows if r["blocks"] != 1]
    # source declarations not cited / cited twice
    cited = collections.Counter((r["file"], r.get("decl_line") or r.get("at_line_decl_line")) for r in rows)
    nsrc = 0; uncited = []
    for rel in all_lean_files():
        for d in lean_file(rel)["decls"]:
            if d.kind in ("example",): continue
            nsrc += 1
            if cited[(rel, d.kwline)] == 0: uncited.append("%s:%d %s %s" % (rel, d.kwline, d.kind, d.name))
    summary["source_declarations"] = nsrc; summary["source_files"] = len(all_lean_files())
    summary["source_declarations_not_cited"] = uncited
    summary["source_declarations_with_in_prefix"] = sum(1 for rel in all_lean_files() for d in lean_file(rel)["decls"] if d.prefix_start is not None)
    summary["quotes_starting_at_in_prefix"] = sum(1 for r in rows if r.get("start"))
    summary["declarations_cited_more_than_once"] = sum(1 for k, v in cited.items() if v > 1)
    sc = collections.Counter((r["macro"], r["cls"]) for r in short)
    summary["short"] = {"tags": len(short), "lean": sum(1 for r in short if r["macro"] == "lean"),
                        "leanalso": sum(1 for r in short if r["macro"] == "leanalso"),
                        "by_class": dict(collections.Counter(r["cls"] for r in short)),
                        "by_file": {f: dict(collections.Counter(r["cls"] for r in short if r["tex"] == f)) for f in sorted(set(r["tex"] for r in short))},
                        "by_macro": {"%s | %s" % k: v for k, v in sorted(sc.items())},
                        "not_found": [r for r in short if r["cls"] != "found"],
                        "ambiguous_in_file": sum(1 for r in short if r.get("n_hits", 1) > 1)}
    # results.tsv: one line per entry; results.json: the entries that are not `exact`, and the short edition tags
    with open(os.path.join(OUT, "results.tsv"), "w", encoding="utf-8") as f:
        f.write("unit\tentry\tname\tkind\tfile\tline\tpart\tvolume\tclass\textent\tline_offset\tfull_name\tstart\n")
        for r in rows:
            f.write("\t".join(str(x) for x in (r["unit"], r["entry"], r["name"], r["kind"], r["file"], r["line"], r["part"], r["volume"],
                    r["cls"], r.get("extent", ""), r.get("offset", ""), r.get("full_status", ""), r.get("start", "") or "")) + "\n")
    json.dump({"summary": summary, "entries_not_exact": [r for r in rows if r["cls"] != "exact"], "short": short},
              open(os.path.join(OUT, "results.json"), "w"), ensure_ascii=False, indent=0)
    json.dump(summary, open(os.path.join(OUT, "summary.json"), "w"), ensure_ascii=False, indent=1)
    p = sys.stdout.write
    p("entries %d; source files %d, source declarations %d, not cited %d\n" % (len(rows), summary["source_files"], nsrc, len(uncited)))
    for c in CLASSES: p("  %-28s %6d   New %6d  Lib %6d\n" % (c, cnt.get(c, 0), summary["by_part"]["New"][c], summary["by_part"]["Lib"][c]))
    p("extent: %s\n" % json.dumps(summary["by_extent"], ensure_ascii=False, indent=1))
    p("offsets: %s\nline status: %s\nkind mismatches: %d\nfull name: %s\nnormalisation notes: %s\nmark lines: %s\n" % (
        summary["offsets"], summary["line_status"], summary["kind_mismatch"], summary["full_status"], summary["norm_notes"], summary["mark_lines"]))
    p("short edition: %s\n" % json.dumps({k: v for k, v in summary["short"].items() if k != "not_found"}, ensure_ascii=False))
    fixes = propose_fixes(res, short)
    after = dry_run(fixes)
    write_fixes(fixes, after, summary)
    write_tables(summary, rows, short, fixes, after)
    p("proposed fixes: %d (%s); after a dry run: %s\n" % (len(fixes["patches"]), dict(collections.Counter(x["kind"] for x in fixes["patches"])), after["by_class"]))

if __name__ == "__main__":
    main()
