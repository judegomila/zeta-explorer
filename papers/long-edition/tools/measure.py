#!/usr/bin/env python3
"""Text-only measurement of a Lean 4 source tree (no compilation).
usage: python3 -I measure.py <edition_dir> <out.json>
Counts lines (code / comment / blank), declarations by kind, declaration spans,
and the import graph. Reads files only; executes nothing from the tree."""
import sys, os, re, json, collections

KINDS = ["theorem","lemma","def","abbrev","structure","class","instance","inductive",
         "opaque","axiom","example","notation","macro","syntax","macro_rules","elab",
         "infix","infixl","infixr","prefix","postfix","alias","irreducible_def","declare_syntax_cat",
         "initialize","simproc","register_simp_attr"]
MODS = r"(?:(?:private|protected|noncomputable|unsafe|partial|nonrec|public|scoped|local)\s+)*"
ATTR = r"(?:@\[[^\]]*\]\s*)*"
DECL = re.compile(r"^\s*" + ATTR + MODS + ATTR + MODS + r"(" + "|".join(KINDS) + r")\b(?:\s+(?:\(priority[^)]*\)\s*)?([^\s:({\[]+))?")
IMPORT = re.compile(r"^\s*(?:public\s+)?import\s+(\S+)")

def classify_lines(text):
    """Return list of (kind) per line: 'blank','comment','doc','code'. Handles nested /- -/ and --.
    A line with any code outside comments is 'code'. doc = /-- or /-! blocks; comment = /- or --."""
    out = []
    depth = 0; cur_doc = False
    for line in text.split("\n"):
        i = 0; n = len(line)
        has_code = False; has_comment = depth > 0; was_doc = cur_doc if depth > 0 else False
        in_str = False
        while i < n:
            if depth > 0:
                if line.startswith("/-", i): depth += 1; i += 2
                elif line.startswith("-/", i):
                    depth -= 1; i += 2
                else: i += 1
            else:
                ch = line[i]
                if in_str:
                    if ch == "\\": i += 2; continue
                    if ch == '"': in_str = False
                    has_code = True; i += 1
                elif ch == '"':
                    in_str = True; has_code = True; i += 1
                elif line.startswith("/-", i):
                    depth = 1; has_comment = True
                    cur_doc = line.startswith("/--", i) or line.startswith("/-!", i)
                    was_doc = was_doc or cur_doc
                    i += 2
                elif line.startswith("--", i):
                    has_comment = True; break
                else:
                    if not ch.isspace(): has_code = True
                    i += 1
        if not line.strip(): out.append("blank" if depth == 0 or True else "comment")
        elif has_code: out.append("code")
        elif has_comment: out.append("doc" if was_doc else "comment")
        else: out.append("code")
    if out and out[-1] == "blank" and text.endswith("\n"): out.pop()
    return out

def written_name(kind, name, rest):
    """Name rule (changed for version 2 of the long edition, 1 December 2026; the first rule gave
    `name.` for `name.{u}`, `abbrev`/`inductive` for `class abbrev X`/`class inductive X`, and
    `<a,` for an alias with an anonymous-constructor pattern). `rest` is the line after the match."""
    if kind == "class" and name in ("abbrev", "inductive"):           # class abbrev X, class inductive X
        m = re.match(r"\s+([^\s:({\[]+)", rest)
        name = m.group(1) if m else name
    if kind == "alias" and name.startswith("\u27e8"):                  # alias <a, b> := c: the first name that is not `_`
        inner = (name + rest).split("\u27e9")[0][1:]
        names = [x.strip() for x in inner.split(",") if x.strip() and x.strip() != "_"]
        name = names[0] if names else name
    if name.endswith(".") and rest.startswith("{"): name = name[:-1]  # name.{u}: universe list
    return name

def measure_file(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    kinds = classify_lines(text)
    lines = text.split("\n")
    if text.endswith("\n"): lines = lines[:-1]
    cnt = collections.Counter(kinds)
    imports = []; decls = []
    # head doc: the first /-! block
    head_doc = 0; seen_head = False; in_head = False
    for idx, (ln, k) in enumerate(zip(lines, kinds)):
        if not seen_head and ln.lstrip().startswith("/-!"):
            seen_head = True; in_head = True
        if in_head:
            head_doc += 1
            if "-/" in ln: in_head = False
        if k != "code": continue
        m = IMPORT.match(ln)
        if m and not decls: imports.append(m.group(1)); continue
        m = DECL.match(ln)
        if m: decls.append([idx, m.group(1), written_name(m.group(1), m.group(2) or "", ln[m.end():])])
    # attribute on previous line(s): fine, we count from keyword line.
    # spans: from decl line to line before next decl's leading doc/attr block
    spans = []
    for j, (idx, kind, name) in enumerate(decls):
        end = decls[j+1][0] if j+1 < len(decls) else len(lines)
        # walk back over docstring/attribute/blank lines that belong to the next decl
        e = end
        while e > idx+1 and (kinds[e-1] in ("blank","doc","comment") or lines[e-1].lstrip().startswith("@[")
                             or re.match(r"^\s*(variable|open|namespace|section|end|set_option|attribute|include|omit|universe|noncomputable section|local|seal|unseal)\b", lines[e-1])):
            e -= 1
        code = sum(1 for q in range(idx, e) if kinds[q] == "code")
        # does a docstring precede?
        p = idx-1
        while p >= 0 and lines[p].lstrip().startswith("@["): p -= 1
        has_doc = p >= 0 and kinds[p] == "doc"
        # statement/proof split: first ':= by' or ':=' or 'where' at top
        stmt_end = None
        for q in range(idx, e):
            if re.search(r":=\s*(by\b.*)?$|:=\s|\bwhere\s*$|^\s*\|", lines[q]): stmt_end = q; break
        spans.append({"line": idx+1, "kind": kind, "name": name, "len": e-idx, "code": code,
                      "doc": has_doc, "proof": (e-1-stmt_end) if stmt_end is not None else 0,
                      "by": bool(stmt_end is not None and re.search(r":=\s*by\b", lines[stmt_end]))})
    return {"lines": len(lines), "blank": cnt["blank"], "code": cnt["code"],
            "comment": cnt["comment"], "doc": cnt["doc"], "head_doc": head_doc,
            "imports": imports, "decls": spans}

def main():
    root, out = sys.argv[1], sys.argv[2]
    src = os.path.join(root, "src")
    files = {}
    for dp, dn, fn in os.walk(src):
        for f in fn:
            if f.endswith(".lean"):
                p = os.path.join(dp, f)
                mod = os.path.relpath(p, src)[:-5].replace(os.sep, ".")
                files[mod] = measure_file(p)
    json.dump(files, open(out, "w"))
    print(len(files), "files", sum(v["lines"] for v in files.values()), "lines")
main()
