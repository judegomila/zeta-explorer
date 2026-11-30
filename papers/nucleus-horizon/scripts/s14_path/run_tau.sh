#!/bin/bash
# Runs the time-delay grids, three processes at a time.
cd "$(dirname "$0")"
PY=${PYTHON:-python}
mkdir -p ../../data/s14_path/logs
jobs_list() {
cat <<J
1e2 200 0.01 0.002
1e4 200 0.01 0.002
1e6 200 0.01 0.002
1e8 200 0.01 0.002
1e2 200 0.05 0.01
1e4 200 0.05 0.01
1e6 200 0.05 0.01
1e8 200 0.05 0.01
1e10 100 0.05 0.01
1e2 200 0.1 0.02
1e4 200 0.1 0.02
1e6 200 0.1 0.02
1e8 200 0.1 0.02
1e10 100 0.1 0.02
1e12 40 0.1 0.02
J
}
jobs_list | xargs -P 3 -L 1 bash -c '$0 tau_grid.py $1 $2 $3 $4 ../../data/s14_path/tau_a$3_t$1.npz > ../../data/s14_path/logs/tau_a$3_t$1.log 2>&1' $PY
echo done
