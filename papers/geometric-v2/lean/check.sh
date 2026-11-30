#!/bin/bash
# Runs inside the container (network off): build, axioms, dependency check and its negative test.
set -uo pipefail
cd /work/twin
date
lake build TwinLadder Check.DepsLib 2>&1 | tail -${TAIL:-40}
echo "BUILD-EXIT ${PIPESTATUS[0]}"
echo "=== AXIOMS"; lake env lean Check/Axioms.lean 2>&1 | tail -40; echo "AXIOMS-EXIT ${PIPESTATUS[0]}"
echo "=== DEPS"; lake env lean Check/Deps.lean 2>&1 | tail -150; echo "DEPS-EXIT ${PIPESTATUS[0]}"
echo "=== DEPS-NEGATIVE"; lake env lean Check/DepsNegative.lean 2>&1 | tail -40; echo "DEPS-NEGATIVE-EXIT ${PIPESTATUS[0]}"
echo "=== SORRY-GREP"; grep -rn -w -E "sorry|native_decide|axiom" TwinLadder Check --include=*.lean | grep -v -E "^\S+:[0-9]+:\s*(--|/-)" | head; echo "SORRY-GREP-DONE"
echo "CHANGED-UNDER-GRH: $(find /work/grh-lean -newer /work/twin/.marker 2>/dev/null | head -5 | tr '\n' ' ')"
date
