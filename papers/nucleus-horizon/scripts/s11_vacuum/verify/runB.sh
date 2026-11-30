#!/bin/bash
# usage: PYTHON=python ./runB.sh   (logs: ../../../data/s11_vacuum/verify/out/)
cd "$(dirname "$0")"
OUT=../../../data/s11_vacuum/verify/out; mkdir -p $OUT
for args in "win xi 1.5 40" "win disp 0.5 40" "win xi 0.3 40" "rem xi 0.25 120 3000 100000 10000000" "rem xi 0.5 120 3000 100000 10000000" "rem xi 0.1 120 3000 1000000 1000000000"; do
  ${PYTHON:-python} v45_contour.py $args > $OUT/log45_$(echo $args | tr ' ' '_' | cut -c1-40).txt 2>&1
done
