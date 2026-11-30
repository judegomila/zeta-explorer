#!/bin/bash
# Inside the container. Names of the declaration records around a given declaration in an export.
# Usage: identify.sh FILE PARENT_LAST_COMPONENT... (resolves name Function.Bijective.map_prod)
f=$1
T=$(mktemp -d)
grep -a -n -E "^\{\"(thm|def|opaque|axiom|inductive|quot)\"" "$f" | cut -c1-120 > $T/decls.txt
grep -a -E "^\{\"in\":" "$f" > $T/names.txt
echo "declaration records: $(wc -l < $T/decls.txt); name records: $(wc -l < $T/names.txt)"
resolve() { local n=$1 out=""; while [ "$n" != 0 ] && [ -n "$n" ]; do l=$(grep -a -m1 "^{\"in\":$n," $T/names.txt); s=$(echo "$l" | sed -n "s/.*\"str\":\"\([^\"]*\)\"}}.*/\1/p"); [ -z "$s" ] && s=$(echo "$l" | sed -n "s/.*\"i\":\([0-9]*\).*/\1/p"); p=$(echo "$l" | sed -n "s/.*\"pre\":\([0-9]*\).*/\1/p"); out="$s${out:+.$out}"; n=$p; done; echo "$out"; }
a=$(grep -a -m1 "\"str\":{\"pre\":0,\"str\":\"Function\"}" $T/names.txt | sed "s/^{\"in\":\([0-9]*\),.*/\1/")
b=$(grep -a -m1 "\"str\":{\"pre\":$a,\"str\":\"Bijective\"}" $T/names.txt | sed "s/^{\"in\":\([0-9]*\),.*/\1/")
c=$(grep -a -m1 "\"str\":{\"pre\":$b,\"str\":\"map_prod\"}" $T/names.txt | sed "s/^{\"in\":\([0-9]*\),.*/\1/")
echo "name indices: Function=$a Function.Bijective=$b Function.Bijective.map_prod=$c"
k=$(grep -n "\"name\":$c," $T/decls.txt | head -1 | cut -d: -f1)
echo "position of Function.Bijective.map_prod among declaration records: $k"
sed -n "$((k-3)),$((k+12))p" $T/decls.txt | while IFS= read -r l; do n=$(echo "$l" | grep -o "\"name\":[0-9]*" | head -1 | cut -d: -f2); kind=$(echo "$l" | cut -d"\"" -f2); ln=$(echo "$l" | cut -d: -f1); if [ -n "$n" ]; then echo "line $ln $kind $(resolve $n)"; else echo "line $ln $kind (no name field in first 120 chars)"; fi; done
