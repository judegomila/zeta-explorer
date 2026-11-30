#!/bin/bash
# usage: PYTHON=python ./runA.sh   (logs: ../../../data/s11_vacuum/verify/out/)
cd "$(dirname "$0")"
OUT=../../../data/s11_vacuum/verify/out; mkdir -p $OUT
for args in "win xi 0.75 40" "win xi 3 40" "sin2 disp 0.5 40" "rem xi 0.75 100 1000 10000 100000 1000000"  "rem xi 2 120 631.459 1259.779 3000 100000 10000000"; do
  ${PYTHON:-python} v45_contour.py $args > $OUT/log45_$(echo $args | tr ' ' '_' | cut -c1-40).txt 2>&1
done
