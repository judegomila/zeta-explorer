#!/bin/bash
# Runs inside the container (network off). Usage: build.sh [lake targets...]
set -uo pipefail
cd /work/twin
date
lake build "$@" 2>&1 | tail -${TAIL:-150}
echo "BUILD-EXIT ${PIPESTATUS[0]}"
echo "CHANGED-UNDER-GRH: $(find /work/grh-lean -newer /work/twin/.marker 2>/dev/null | head -5 | tr '\n' ' ')"
date
