#!/bin/bash
# Zeros of the rails A_a, B_a in two windows (8 jobs, 3 at a time). Needs python-flint.
# usage: PYTHON=python ./run_bridge.sh    (output: ../../../data/s05_nucleus/spectra/bridge_a*_{lo,hi}.npz)
cd "$(dirname "$0")"
OUT=../../../data/s05_nucleus/spectra; mkdir -p $OUT
export OUT PYTHON=${PYTHON:-python}
for spec in "0.1 100 20100 0.02 lo" "0.5 100 20100 0.02 lo" "1 100 20100 0.03 lo" "2 100 20100 0.03 lo" "0.1 1000000 1010000 0.015 hi" "0.5 1000000 1010000 0.015 hi" "1 1000000 1010000 0.02 hi" "2 1000000 1010000 0.02 hi"; do echo "$spec"; done | xargs -P 3 -L 1 bash -c '$PYTHON bridge_zeros.py $0 $1 $2 $3 $OUT/bridge_a$0_$4.npz > $OUT/bridge_a$0_$4.log 2>&1'
