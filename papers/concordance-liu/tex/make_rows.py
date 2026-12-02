#!/usr/bin/env python3
"""Write rows.tex (the body of the longtable of main.tex) from ../concordance.tsv.

Usage, from this folder:  python3 make_rows.py
Formulas stay in plain text; only the characters that LaTeX treats specially are escaped.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REP = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '#': r'\#', '_': r'\_',
       '^': r'\textasciicircum{}', '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}',
       '<': r'\textless{}', '>': r'\textgreater{}', '|': r'\textbar{}', '°': r'\textdegree{}',
       'α': r'$\alpha$', 'β': r'$\beta$', '₀': r'\textsubscript{0}'}


def esc(text):
    return ''.join(REP.get(c, c) for c in text)


def tt(text, shape=''):
    out = ''
    for c in text:
        out += esc(c)
        if c in '._/:':
            out += r'\allowbreak{}'
    return r'{\ttfamily' + shape + ' ' + out + '}'


def main():
    lines = []
    with open(os.path.join(HERE, '..', 'concordance.tsv'), encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            names = [x.strip() for x in r['lean_declaration'].split(';')]
            files = [x.strip() for x in r['lean_file_line'].split(';')]
            assert len(names) == len(files), r['row']
            liu = esc(r['liu_statement']) + r'\newline p.~' + esc(r['liu_page']).replace('-', '--')
            lean = r'\newline '.join(
                tt(n) + r'\newline{\footnotesize\itshape ' + tt(l, r'\upshape') + '}'
                for n, l in zip(names, files))
            ours = r'\newline '.join(esc(x.strip()) for x in r['short_edition_statement'].split(';'))
            lines.append('%s & %s & %s & %s & \\textbf{%s.} %s\\\\\\addlinespace[3pt]' % (
                r['row'], liu, lean, ours, esc(r['comparison']), esc(r['note'])))
    with open(os.path.join(HERE, 'rows.tex'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print(len(lines), 'rows')


if __name__ == '__main__':
    main()
