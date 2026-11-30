#!/bin/bash
# Queue B (one process at a time): waits for the first S2 scan, then test S4 (zeros, six thicknesses), then the second S2 stage.
cd "$(dirname "$0")"
PY=${PYTHON:-python}
mkdir -p ../../data/s14_path/rev1129/s4
$PY s4_zeros_rs.py 1000000 ../../data/s14_path/rev1129/s4/zeros_1e6.npy > ../../data/s14_path/rev1129/logs_s4.log 2>&1
for a in 0.05 0.1 0.25 0.5 1 2; do
  $PY s4_lambda.py $a ../../data/s14_path/rev1129/s4/zeros_1e6.npy ../../data/s14_path/rev1129/s4/lambda_a$a.json >> ../../data/s14_path/rev1129/logs_s4.log 2>&1
done
./run_s2b.sh 20000-30000 30000-40000 40000-50000
echo queue_b_done >> ../../data/s14_path/rev1129/logs_s4.log
