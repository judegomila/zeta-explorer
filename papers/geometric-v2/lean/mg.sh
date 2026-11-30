#!/bin/bash
# grep Mathlib sources on the box (read only). Usage: ./mg.sh 'pattern' [subdir] [context]
ssh "${BOX:?set BOX to user@host of the build machine}" "cd ~/rh-push/grh-build/work/grh-lean/grh/.lake/packages/mathlib && grep -rn ${3:+-A$3} -E '$1' ${2:-Mathlib} | cut -c1-${W:-330} | head -${N:-40}"
