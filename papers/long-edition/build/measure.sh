#!/bin/bash
# one XeLaTeX pass over all units (build/tex/all.tex): page of every unit and declaration, errors, missing glyphs, overfull lines
cd "$(dirname "$0")/tex" && max_print_line=100000 xelatex -interaction=nonstopmode -output-directory=../out all.tex > ../out/all.stdout 2>&1
cd ../out && echo "pages: $(grep -o 'all.pdf ([0-9]* pages' all.stdout)  errors: $(grep -c '^!' all.log)  missing glyphs: $(grep -c 'Missing character' all.log)  overfull hbox >1pt: $(grep 'Overfull .hbox' all.log | awk -F'[(p]' '$2+0>1' | wc -l)"
