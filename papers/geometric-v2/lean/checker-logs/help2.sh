#!/bin/bash
export HOME=/work/home; export PATH=/work/home/.elan/toolchains/leanprover--lean4---v4.35.0/bin:/work/home/.elan/bin:$PATH
cd /work/grh-lean/grh
for t in leanchecker leanchecker-paranoid lean4lean; do for f in --help -h --version; do
 echo "===== lake env $t $f"; timeout 120 lake env $t $f </dev/null 2>&1 | head -40; echo "exit ${PIPESTATUS[0]}"
done; done
ls .lake/build/lib/lean | head; ls .lake/build/lib/lean/Main* ; ls /work/twin/.lake/build/lib/lean | head -20
