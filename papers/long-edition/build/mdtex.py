"""Markdown (the subset used by the unit files, the glossary and the generated lists) to LaTeX for XeLaTeX.
No external tools. Characters are assigned to fonts from build/fontcov.json."""
import re, json, os, bisect
HERE = os.path.dirname(os.path.abspath(__file__))
_cov = json.load(open(os.path.join(HERE, "fontcov.json")))
class Cov:
    def __init__(s, r): s.a = [x[0] for x in r]; s.b = [x[1] for x in r]
    def __contains__(s, cp):
        i = bisect.bisect_right(s.a, cp) - 1
        return i >= 0 and cp <= s.b[i]
TEXT, MATH, STIX, MONO = (Cov(_cov[k]) for k in ("text", "math", "stix", "mono"))
NOTES = []   # typesetting notes: (kind, where, detail)
WHERE = [""]
def note(kind, detail): NOTES.append((kind, WHERE[0], detail))

CTRL = {"\r": "\\r", "\x0c": "\\f", "\x0b": "\\v", "\x1b": "\\e", "\x08": "\\b", "\x07": "\\a"}
def clean_line(ln, math_tab=True):
    """Control characters in the unit text: a backslash escape that was interpreted when the unit was written
    (for example CR + 'angle' for \\rangle). They are restored for typesetting and recorded."""
    for c, r in CTRL.items():
        if c in ln:
            note("control character", "%r restored as %s near: %s" % (c, r, ln[max(0, ln.index(c) - 30):ln.index(c) + 30].replace(c, r)))
            ln = ln.replace(c, r)
    if "\t" in ln:
        i = ln.index("\t")
        if re.match(r"\t[a-z]", ln[i:i + 2]) and "$" in ln[:i]:
            note("control character", "TAB restored as \\t near: %s" % ln[max(0, i - 30):i + 30].replace("\t", "\\t"))
            ln = re.sub(r"\t(?=[a-z])", r"\\t", ln)
        ln = ln.replace("\t", "    ")
    if re.search(r"[\x00-\x1f\x7f-\x9f]", ln):
        note("control character", "removed %r near: %r" % (re.findall(r"[\x00-\x1f\x7f-\x9f]", ln), ln[:60]))
        ln = re.sub(r"[\x00-\x1f\x7f-\x9f]", "", ln)
    return ln

COMB = lambda c: 0x300 <= ord(c) <= 0x36f or 0x20d0 <= ord(c) <= 0x20ff
_SPEC = {"\\": "\\textbackslash{}", "{": "\\{", "}": "\\}", "$": "\\$", "&": "\\&", "#": "\\#", "^": "\\textasciicircum{}",
         "_": "\\_\\ab{}", "%": "\\%", "~": "\\textasciitilde{}", "<": "\\textless{}", ">": "\\textgreater{}", "|": "\\textbar{}",
         "\u00a0": "~", "\u2009": "\\,", "\u202f": "\\,", "\u200b": "", "\u00ad": ""}
def fb_text(c):
    """A non-ASCII character (with its combining marks) in running text."""
    cps = [ord(x) for x in c]
    for cov, mac in ((TEXT, None), (MATH, "fbm"), (STIX, "fbs"), (MONO, "fbj")):
        if all(cp in cov for cp in cps): return c if mac is None else "\\%s{%s}" % (mac, c)
    note("no glyph", "U+%s in text" % " U+".join("%04X" % cp for cp in cps)); return "\\fbj{%s}" % c
def esc_text(s, first=True):
    out = []; i = 0; n = len(s)
    while i < n:
        c = s[i]
        if c in _SPEC: out.append(_SPEC[c])
        elif c == '"':
            prev = s[i - 1] if i else " "
            out.append("``" if (prev in " ([{\u2014\u2013/" and i) or (i == 0 and first) or (i == 0 and i + 1 < n and s[1].isalnum() and False) else "''")
        elif c == "/" and 0 < i < n - 1 and s[i - 1].isalnum() and s[i + 1].isalnum(): out.append("/\\ab{}")
        elif c == "." and 0 < i < n - 1 and s[i - 1].isalpha() and s[i + 1].isalpha() and i > 2 and s[i - 2].isalpha(): out.append(".\\ab{}")
        elif ord(c) < 127: out.append(c)
        else:
            j = i + 1
            while j < n and COMB(s[j]): j += 1
            out.append(fb_text(s[i:j])); i = j; continue
        i += 1
    return "".join(out)

_CSPEC = {"\\": "\\bs{}", "{": "\\{", "}": "\\}", "$": "\\$", "&": "\\&", "#": "\\#", "^": "\\cH{}", "_": "\\_", "%": "\\%", "~": "\\cT{}",
          "-": "{-}", "'": "\\char39{}", "`": "\\char96{}", '"': "\\char34{}", ",": "{,}", "<": "{<}", ">": "{>}", "?": "{?}", "!": "{!}"}
def esc_code_chars(s):
    out = []
    for c in s:
        if c in _CSPEC: out.append(_CSPEC[c])
        elif ord(c) < 127 or ord(c) in MONO: out.append(c)
        elif COMB(c): out.append(c)
        else: note("no glyph", "U+%04X in Lean text" % ord(c)); out.append(c)
    return "".join(out)
def esc_icode(s):
    """Inline Lean text: breakable after . _ / : , ) ] and before ( [ and at spaces."""
    out = []; i = 0; n = len(s)
    for i, c in enumerate(s):
        e = esc_code_chars(c)
        if c in "([" and 0 < i: out.append("\\ab{}" + e)
        elif c in "._/:,)]" and i + 1 < n and s[i + 1] != " ": out.append(e + "\\ab{}")
        elif c == " ": out.append(" " if (i and s[i - 1] != " ") else "\\ ")
        else: out.append(e)
    return "".join(out)
def code_line(ln):
    ln = ln.rstrip()
    if not ln: return "\\cle"
    k = len(ln) - len(ln.lstrip(" "))
    body = esc_code_chars(ln[k:]).replace(" ", "\\ ")
    return "\\cl{%d}%s" % (k, body)

# ---------------------------------------------------------------- mathematics
_TXT = re.compile(r"\\(texttt|text|textrm|textbf|textit|textsf|mathtt|mathrm|mathsf|mathbf|mathit|operatorname)\s*\{")
def _match_brace(s, i):
    """s[i] == '{'; index of the matching '}' or -1."""
    d = 0; j = i; n = len(s)
    while j < n:
        c = s[j]
        if c == "\\": j += 2; continue
        if c == "{": d += 1
        elif c == "}":
            d -= 1
            if d == 0: return j
        j += 1
    return -1
def _math_chars(s):
    out = []; i = 0; n = len(s)
    while i < n:
        c = s[i]
        if ord(c) < 127:
            if c == "%" and (i == 0 or s[i - 1] != "\\"): out.append("\\%")
            elif c == "#" and (i == 0 or s[i - 1] != "\\"): out.append("\\#")
            else: out.append(c)
        elif ord(c) in MATH and not (0x2070 <= ord(c) <= 0x209f or c in "¹²³"): out.append(c)
        else:
            j = i + 1
            while j < n and (COMB(s[j])): j += 1
            cps = [ord(x) for x in s[i:j]]
            mac = "fbs" if all(cp in STIX for cp in cps) else "fbj"
            if not all(cp in MONO or cp in STIX for cp in cps): note("no glyph", "U+%04X in mathematics" % cps[0])
            out.append("\\text{\\%s{%s}}" % (mac, s[i:j])); i = j; continue
        i += 1
    return "".join(out)
def _textarg(kind, a):
    """Argument of \\texttt, \\text, ... inside mathematics."""
    if kind == "texttt":
        a = re.sub(r"(?<!\\)_", r"\\_", a); a = re.sub(r"(?<!\\)\^", r"\\cH{}", a)
        a = re.sub(r"(?<!\\)([#&%])", r"\\\1", a); a = re.sub(r"(?<!\\)~", r"\\cT{}", a)
        return a
    if kind in ("text", "textrm", "textbf", "textit", "textsf"):
        if "$" in a or "\\(" in a: return a
        a = re.sub(r"(?<!\\)([_#&%])", r"\\\1", a)
        return "".join(c if ord(c) < 127 or COMB(c) else fb_text(c) for c in a)
    # \mathrm and the like: characters of the text font; others through \text
    return "".join(c if ord(c) < 127 or ord(c) in TEXT else "\\text{\\%s{%s}}" % ("fbm" if ord(c) in MATH else "fbs" if ord(c) in STIX else "fbj", c) for c in a)
_AR1 = set("mathbb mathcal mathrm mathfrak mathsf mathbf mathtt mathscr mathit text texttt operatorname bar hat tilde overline widehat widetilde check dot vec underline sqrt boldsymbol".split())
_AR2 = set("frac tfrac dfrac binom tbinom".split())
_SS = re.compile(r"([_^])\s*\\([A-Za-z]+)")
def _wrap_scripts(s):
    """x_\\cmd -> x_{\\cmd}: with unicode-math a control sequence after _ or ^ needs braces."""
    out = []; i = 0
    while True:
        m = _SS.search(s, i)
        if not m: out.append(s[i:]); break
        j = m.end(); ar = 1 if m.group(2) in _AR1 else 2 if m.group(2) in _AR2 else 0; ok = True
        for _ in range(ar):
            if j < len(s) and s[j] == "{":
                e = _match_brace(s, j)
                if e < 0: ok = False; break
                j = e + 1
            elif j < len(s) and ar == 1 and s[j] == " " and j + 1 < len(s) and s[j + 1].isalnum(): j += 2
            elif j < len(s) and ar == 1 and s[j].isalnum(): j += 1
            else: ok = False; break
        if not ok: out.append(s[i:m.end()]); i = m.end(); continue
        out.append(s[i:m.start()] + m.group(1) + "{" + s[m.start() + 1:j].lstrip() + "}"); i = j
    return "".join(out)
def fix_math(s):
    s = re.sub(r"\\mathsf\s*(\{\\Phi\}|\\Phi(?![A-Za-z]))", lambda m: "\\symup{\\Phi}", _wrap_scripts(s))
    out = []; i = 0
    while True:
        m = _TXT.search(s, i)
        if not m: out.append(_math_chars(s[i:])); break
        j = _match_brace(s, m.end() - 1)
        if j < 0: out.append(_math_chars(s[i:])); break
        out.append(_math_chars(s[i:m.start()])); out.append("\\" + m.group(1) + "{" + _textarg(m.group(1), s[m.end():j]) + "}")
        i = j + 1
    r = "".join(out)
    # balance of braces: an unbalanced formula is closed here and recorded
    d = 0; k = 0
    while k < len(r):
        if r[k] == "\\": k += 2; continue
        if r[k] == "{": d += 1
        elif r[k] == "}":
            d -= 1
            if d < 0: break
        k += 1
    if d != 0:
        note("formula", "unbalanced braces, printed as source text: " + s[:80]); return None
    if len(re.findall(r"\\left\b", r)) != len(re.findall(r"\\right\b", r)) or len(re.findall(r"\\begin\{", r)) != len(re.findall(r"\\end\{", r)):
        note("formula", "unbalanced \\left/\\right or \\begin/\\end, printed as source text: " + s[:80]); return None
    return r

# ---------------------------------------------------------------- inline structure
_TOK = re.compile(r"(?P<code>(?P<tk>`+)(?P<c>.+?)(?P=tk)(?!`))|(?P<dm>\$\$(?P<d>.+?)\$\$)|(?P<m>(?<!\\)\$(?P<i>(?:\\text\{[^{}$]*\$[^{}$]*\$[^{}]*\}|[^$])+?)\$)")
_PROSE = re.compile(r"(?<![\\a-zA-Z])[a-z]{3,} [a-z]{2,} [a-z]{2,}")
def tokens(s):
    """List of (kind, text): kind in text, code, math, dmath."""
    # an odd number of $ outside code: a formula was lost in the unit text; a '$' between spaces is printed as it stands
    bare = re.sub(r"(`+).+?\1(?!`)", "", s)
    if (bare.count("$") - bare.count("\\$")) % 2:
        s2 = re.sub(r"(?<=[ (])\$(?=[ ,.;:)])", "\uE000", s, count=1)
        if s2 == s: s2 = s.replace("$", "\uE000")
        note("stray $", "a '$' without partner (a formula is missing in the unit text) near: " + s[max(0, s2.index("\uE000") - 40):s2.index("\uE000") + 40]); s = s2
    for _ in range(6):   # a "formula" that is running prose: two '$' without partners
        bad = None
        for m in _TOK.finditer(s):
            if m.group("m") and _PROSE.search(re.sub(r"\\(text\w*|operatorname|mathrm)\{[^{}]*\}", "", m.group("i"))): bad = m; break
        if bad is None: break
        note("stray $", "two '$' without partners (formulas are missing in the unit text) around: " + bad.group("i")[:70])
        s = s[:bad.start()] + "\uE000" + bad.group("i") + "\uE000" + s[bad.end():]
    out = []; i = 0
    for m in _TOK.finditer(s):
        if m.start() > i: out.append(("text", s[i:m.start()]))
        if m.group("code"): out.append(("code", m.group("c").strip() if m.group("c").strip() else m.group("c")))
        elif m.group("dm"): out.append(("dmath", m.group("d")))
        else: out.append(("math", m.group("i")))
        i = m.end()
    if i < len(s): out.append(("text", s[i:]))
    return out
_EM = re.compile(r"\*\*|\*")
def inline(s, plain=False):
    """LaTeX for one line of running text."""
    toks = tokens(s)
    # emphasis markers over the text tokens
    marks = []  # (tok index, pos, kind)
    for ti, (k, t) in enumerate(toks):
        if k != "text": continue
        for m in _EM.finditer(t):
            a = t[m.start() - 1] if m.start() else (" " if ti == 0 else "x")
            b = t[m.end()] if m.end() < len(t) else (" " if ti == len(toks) - 1 else "x")
            marks.append([ti, m.start(), m.group(), not b.isspace(), not a.isspace(), None])
    bold = [x for x in marks if x[2] == "**"]
    op = None
    for x in bold:
        if op is None and x[3]: op = x
        elif op is not None and x[4]: op[5] = "{\\bfseries "; x[5] = "}"; op = None
    op = None
    for x in [x for x in marks if x[2] == "*"]:
        a_ok = x[3] and (x[1] == 0 or not toks[x[0]][1][x[1] - 1].isalnum())
        if op is None and a_ok: op = x
        elif op is not None and x[4] and (x[0], x[1]) != (op[0], op[1] + 1): op[5] = "{\\itshape "; x[5] = "\\/}"; op = None
    out = []
    for ti, (k, t) in enumerate(toks):
        if k == "text":
            pos = 0
            for x in [x for x in marks if x[0] == ti]:
                out.append(esc_text(t[pos:x[1]], ti == 0 or pos > 0).replace("\uE000", "\\$")); out.append(x[5] if x[5] is not None else esc_text(x[2])); pos = x[1] + len(x[2])
            out.append(esc_text(t[pos:], ti == 0 or pos > 0).replace("\uE000", "\\$"))
        elif k == "code": out.append("\\code{%s}" % esc_icode(t))
        else:
            f = fix_math(t)
            if f is None: out.append("\\code{%s}" % esc_icode(("$$%s$$" if k == "dmath" else "$%s$") % t))
            elif k == "dmath": out.append("\\dm{%s}" % f)
            elif len(t) > 140 and not re.search(r"[=<>,]|\\(le|ge|in|to|cdot|times|mapsto|subset|equiv|ne|simeq|cong|iff|oplus|otimes)\b", re.sub(r"\{[^{}]*\}", "", t)): out.append("\\im{%s}" % f)
            else: out.append("$%s$" % f)
    return "".join(out)
def plain(s):
    """Plain text of a heading for bookmarks and running heads."""
    s = re.sub(r"`+", "", s); s = s.replace("$", ""); s = re.sub(r"\*\*?", "", s)
    s = re.sub(r"\\(mathbb|mathcal|mathrm|mathfrak|operatorname|texttt|text|mathsf|mathbf)\s*\{?", "", s)
    s = re.sub(r"\\([A-Za-z]+)", r"\1", s); s = s.replace("{", "").replace("}", "").replace("\\", "")
    return esc_text(s)

# ---------------------------------------------------------------- blocks
def split_row(ln):
    cells = [""]; 
    for k, t in tokens(ln.strip()):
        if k == "text":
            parts = re.split(r"(?<!\\)\|", t)
            cells[-1] += parts[0].replace("\\|", "|")
            for p in parts[1:]: cells.append(p.replace("\\|", "|"))
        elif k == "code": cells[-1] += "`" + t + "`" if "`" not in t else "`` " + t + " ``"
        elif k == "math": cells[-1] += "$" + t + "$"
        else: cells[-1] += "$$" + t + "$$"
    if cells and not cells[0].strip(): cells = cells[1:]
    if cells and not cells[-1].strip(): cells = cells[:-1]
    return [c.strip() for c in cells]
def table(rows, size="\\footnotesize"):
    head = split_row(rows[0]); n = len(head); body = []
    for r in rows[2:] if len(rows) > 1 and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", rows[1]) else rows[1:]:
        c = split_row(r)
        if len(c) > n: c = c[:n - 1] + [" | ".join(c[n - 1:])]
        body.append(c + [""] * (n - len(c)))
    def w(j):
        ls = sorted(len(re.sub(r"[`$\\{}]", "", r[j])) for r in body + [head])
        return max(4, min(60, ls[int(0.9 * (len(ls) - 1))], max(ls)))
    def longest(j):   # longest piece that cannot be broken, in characters (prose words; Lean names break at . and _)
        m = 1
        for r in body + [head]:
            for k, s in tokens(r[j]):
                for x in (re.split(r"[\s._/:,()\[\]]+", s) if k == "code" else re.split(r"[\s/_]+", s) if k == "text" else []): m = max(m, len(x))
        return min(m, 30)
    ws = [max(w(j), longest(j) * 1.25 + 2, max([len(x) for x in re.sub(r"[`$]", "", head[j]).split()] + [1]) + 3) for j in range(n)]; tot = float(sum(ws))
    spec = "".join(">{\\raggedright\\arraybackslash\\hspace{0pt}}p{\\dimexpr %.4f\\linewidth-2\\tabcolsep\\relax}" % (x / tot) for x in ws)
    out = ["\\par{%s\\setlength\\tabcolsep{3pt}\\begin{longtable}{@{}%s@{}}" % (size, spec), "\\toprule",
           " & ".join("\\textbf{%s}" % inline(c) for c in head) + "\\\\", "\\midrule\\endhead"]
    for r in body: out.append(" & ".join(inline(c) for c in r) + "\\\\")
    out.append("\\bottomrule\\end{longtable}}")
    return "\n".join(out)

LIST = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
def blocks(lines, heading=None, out=None):
    """Generic block converter. lines: list of str (already cleaned). heading(level, text) -> LaTeX for headings."""
    out = [] if out is None else out; i = 0; n = len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip(): i += 1; continue
        if ln.lstrip().startswith("```"):
            ind = len(ln) - len(ln.lstrip()); j = i + 1; code = []
            while j < n and not lines[j].lstrip().startswith("```"): code.append(lines[j][ind:] if lines[j][:ind].strip() == "" else lines[j]); j += 1
            out.append("\\begin{lean}\n" + "\n".join(code_line(c) for c in code) + "\n\\end{lean}"); i = j + 1; continue
        if re.match(r"^\s*-{3,}\s*$", ln): out.append("\\par\\medskip{\\color{black!50}\\hrule}\\medskip"); i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)$", ln)
        if m and heading: out.append(heading(len(m.group(1)), m.group(2).strip())); i += 1; continue
        if ln.lstrip().startswith("|") and i + 1 < n and lines[i + 1].lstrip().startswith("|"):
            j = i
            while j < n and lines[j].lstrip().startswith("|"): j += 1
            out.append(table(lines[i:j])); i = j; continue
        if ln.startswith("$$") and ln.count("$$") == 1:   # display over several lines
            j = i + 1; buf = [ln]
            while j < n and "$$" not in lines[j]: buf.append(lines[j]); j += 1
            if j < n: buf.append(lines[j])
            out.append(inline(" ".join(buf)) + "\n"); i = j + 1; continue
        m = LIST.match(ln)
        if m:
            lvl = len(m.group(1)) // 2; lab = m.group(2); lab = "--" if lab in "-*+" else lab
            out.append("\\li{%d}{%s}%s\\eli" % (lvl, lab, inline(m.group(3)))); i += 1; continue
        if ln.startswith("  ") and out and (out[-1].endswith("\\eli")):
            lvl = (len(ln) - len(ln.lstrip())) // 2 - 1
            out.append("\\lic{%d}%s\\eli" % (max(lvl, 0), inline(ln.strip()))); i += 1; continue
        if ln.startswith("> "):
            out.append("\\lic{0}%s\\eli" % inline(ln[2:])); i += 1; continue
        out.append(inline(ln.strip()) + "\n"); i += 1
    return out

# ---------------------------------------------------------------- refinement of paragraphs with overfull lines
_CTOK = re.compile(r"\\[A-Za-z]+\{\}|\\[A-Za-z]+|\\.|\{[^{}]\}|.")
def _refine_code(body, level):
    if level >= 2:
        return "".join(x if x in ("\\ab{}", " ", "\\ ") else x + "\\ab{}" for x in _CTOK.findall(body)).replace("\\ab{}\\ab{}", "\\ab{}")
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", r"\\ab{}", body)
def _refine_math(body, level):
    if level >= 2: return None
    out = []; d = 0; i = 0; n = len(body)
    while i < n:
        c = body[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", body[i:]); tok = m.group(0)
            if d == 0 and tok in ("\\texttt", "\\mathrm", "\\operatorname", "\\text") and out and out[-1][-1:] not in "_^{(=+-<>" and i > 0: out.append("\\allowbreak ")
            out.append(tok); i += len(tok)
            if d == 0 and tok in ("\\ ", "\\,", "\\;", "\\quad", "\\qquad", "\\cdot", "\\times"): out.append("\\allowbreak ")
            continue
        if c == "{": d += 1
        elif c == "}": d -= 1
        out.append(c); i += 1
        if d == 0 and c in ")]" :
            j = i
            while j < n and body[j] == " ": j += 1
            if j < n and body[j] not in "_^}),.;:'!" and not body.startswith("\\right", j) and not body.startswith("\\big", j) and not body.startswith("\\Big", j): out.append("\\allowbreak ")
    return "".join(out)
def refine_line(ln, level):
    """Rewrite one line of generated LaTeX (a paragraph) at the given level."""
    if ln.startswith(("\\cl{", "\\cle", "\\decl{", "\\unit{", "\\ufile{", "\\usec{", "\\begin", "\\end")): return ln
    out = []; i = 0; n = len(ln)
    while i < n:
        if ln.startswith("\\code{", i):
            j = _match_brace(ln, i + 5)
            if j < 0: out.append(ln[i:]); break
            out.append("\\code{" + _refine_code(ln[i + 6:j], level) + "}"); i = j + 1; continue
        if ln.startswith("\\dm{", i) or ln.startswith("\\im{", i):
            j = _match_brace(ln, i + 3)
            if j < 0: out.append(ln[i:]); break
            out.append(ln[i:j + 1]); i = j + 1; continue
        c = ln[i]
        if c == "\\": out.append(ln[i:i + 2]); i += 2; continue
        if c == "$":
            j = i + 1
            while j < n and ln[j] != "$":
                j += 2 if ln[j] == "\\" else 1
            if j >= n: out.append(ln[i:]); break
            body = ln[i + 1:j]; r = _refine_math(body, level)
            out.append("\\im{%s}" % body.replace("\\allowbreak ", "") if r is None else "$%s$" % r); i = j + 1; continue
        out.append(c); i += 1
    r = "".join(out)
    if level >= 3 and not r.startswith(("\\li", "\\par{", "\\toprule", "\\midrule", "\\bottomrule")) and not r.rstrip().endswith("\\\\"): r = "{\\small " + r + "\\par}"
    return r
def apply_refine(name, text):
    P = os.path.join(HERE, "refine.json")
    if not os.path.exists(P): return text
    d = json.load(open(P)).get(name)
    if not d: return text
    L = text.split("\n")
    for k, lv in d.items():
        k = int(k) - 1
        if 0 <= k < len(L): L[k] = refine_line(L[k], lv)
    return "\n".join(L)
