#!/bin/bash
# Test S1: time-delay grids for zeta and eight primitive Dirichlet L-functions at t0 = 1000, three processes.
cd "$(dirname "$0")"
PY=${PYTHON:-python}
mkdir -p ../../data/s14_path/rev1129/s1 ../../data/s14_path/rev1129/logs
{
cat <<J
1009 11 1000 40 0.05 0.01
1009 11 1000 40 0.1 0.02
1009 11 1000 100 0.25 0.05
1009 11 1000 200 0.5 0.1
1009 11 1000 300 1 0.1
J
for ql in "101 2" "13 3" "13 9" "13 12" "5 2" "5 3" "5 4" "1 0"; do
cat <<J
$ql 1000 100 0.05 0.01
$ql 1000 100 0.1 0.02
$ql 1000 200 0.25 0.05
$ql 1000 400 0.5 0.1
$ql 1000 400 1 0.1
J
done
} | xargs -P 3 -L 1 bash -c '$0 ltau_grid.py $1 $2 $3 $4 $5 $6 ../../data/s14_path/rev1129/s1/lt_q$1_l$2_a$5.npz > ../../data/s14_path/rev1129/logs/s1_q$1_l$2_a$5.log 2>&1' $PY
echo done
