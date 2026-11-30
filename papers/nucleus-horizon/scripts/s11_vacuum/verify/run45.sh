#!/bin/bash
# usage: PYTHON=python ./run45.sh   (logs: ../../../data/s11_vacuum/verify/out/)
cd "$(dirname "$0")"
OUT=../../../data/s11_vacuum/verify/out; mkdir -p $OUT
for args in "sin2 xi 0.75 40" "sin2 xi 1.3 33" "sin2 xi 0.6 40" "sin2 disp 0.15 40" "sin2 disp 0.5 40" "win xi 0.3 40" "win xi 0.75 40" "win xi 1.5 40" "win xi 3 40" "win xi 0.75 100" "win disp 0.5 40" "win disp 0.15 40"; do
  ${PYTHON:-python} v45_contour.py $args > $OUT/log45_$(echo $args | tr ' ' '_').txt 2>&1
done
