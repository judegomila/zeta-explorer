#!/bin/bash
# Sweep of Section 3 (ran on a Linux server, CPU only; python-flint 0.9.0, mpmath 1.4.1).
# usage: PYTHON=python RH_WORKERS=10 ./server_jobs.sh   (output: ../../data/s03_hamiltonian/server/)
cd "$(dirname "$0")"
OUT=../../data/s03_hamiltonian/server; mkdir -p $OUT
jobs=()
for L in 1000 2000 4000 8000; do
  for a in 2 1 0.75 0.5 0.25 0.1 0.01; do jobs+=("xi $a $L $OUT/xi_a${a}_L${L}.json"); done
  jobs+=("xi0 0 $L $OUT/xi0_L${L}.json")
done
printf '%s\n' "${jobs[@]}" | xargs -P ${RH_WORKERS:-10} -L 1 ${PYTHON:-python} run_profile.py
echo ALLDONE
