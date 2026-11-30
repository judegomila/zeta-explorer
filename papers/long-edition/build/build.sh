#!/bin/bash
# Reproducible build of the long edition. Run from anywhere:  long-edition/build/build.sh
# Steps: corrections -> inventory -> font coverage -> LaTeX of the units -> measuring passes with refinement of
# paragraphs that have overfull lines -> volume plan -> content volumes -> final volume and INDEX.tsv -> volume 0 -> checks.
# Python steps run under the memory cap (scripts/memcap.sh 8); XeLaTeX runs one at a time. Nothing of the Lean clone is executed.
set -eu
B="$(cd "$(dirname "$0")" && pwd)"; LE="$(dirname "$B")"
M="${MEMCAP:-}"   # optional memory-cap wrapper, for example MEMCAP="scripts/memcap.sh 8"
cd "$B"; mkdir -p out
tex() { ( cd "$B/tex" && max_print_line=100000 xelatex -interaction=nonstopmode -output-directory=../out "$1.tex" > "../out/$1.stdout" 2>&1 ) || true; }
if [ "${1:-all}" = "all" ]; then
  # apply_fixes.py needs the unit files of the reading before the corrections of FIXES.md (GRH_READING); the
  # released units/ already contain them (and those of FIXES_V2.md), so the step is skipped without GRH_READING.
  if [ -n "${GRH_READING:-}" ]; then $M python3 -I apply_fixes.py; fi
  $M python3 -I inventory.py | tail -1
  python3 -I fontcov.py
  rm -f refine.json out/*.aux out/*.toc out/*.out
  $M python3 -I md2tex.py
  for pass in 1 2 3; do            # measure, refine paragraphs with overfull lines, convert again
    rm -f out/all.aux; ./measure.sh; python3 -I refine.py out/all.log; $M python3 -I md2tex.py
  done
  rm -f out/all.aux; ./measure.sh
  $M python3 -I volumes.py
fi
NV=$(python3 -I -c "import json;print(len(json.load(open('$B/plan.json'))))")
for i in $(seq 1 "$NV"); do v=$(printf "vol%02d" "$i"); tex "$v"; tex "$v"; tex "$v"; echo "$v: $(grep -o 'pdf ([0-9]* pages' out/$v.stdout)"; done
$M python3 -I backmatter.py
L=$(printf "vol%02d" $((NV + 1)))
tex "$L"; python3 -I refine.py "out/$L.log"; $M python3 -I backmatter.py; tex "$L"; tex "$L"; tex "$L"; echo "$L: $(grep -o 'pdf ([0-9]* pages' out/$L.stdout)"
$M python3 -I front.py; tex vol00; tex vol00; $M python3 -I front.py; tex vol00; tex vol00; tex vol00; echo "vol00: $(grep -o 'pdf ([0-9]* pages' out/vol00.stdout)"
$M python3 -I finish.py
