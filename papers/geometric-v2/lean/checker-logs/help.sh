#!/bin/bash
export HOME=/work/home; export PATH=/work/home/.elan/toolchains/leanprover--lean4---v4.35.0/bin:/work/home/.elan/bin:$PATH
mkdir -p /checkers/help; cd /work/grh-lean/grh
for t in lean lake leanchecker leanchecker-paranoid leanexport lean4lean nanoda_bin con-leche con-ron; do
 { echo "===== $t --version"; timeout 60 $t --version </dev/null 2>&1; echo "exit $?"
 echo "===== $t --help"; timeout 60 $t --help </dev/null 2>&1; echo "exit $?"; } > /checkers/help/$t.txt
done
which comparator landrun lean4export 2>&1; ls /work/home/.elan/bin; ls /work/grh-lean/grh/scripts /work/grh-lean/grh/.lake/packages 2>&1
