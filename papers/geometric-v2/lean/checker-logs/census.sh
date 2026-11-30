#!/bin/bash
# Inside the container. Census of an export file: record kinds and the axioms it declares.
f=$1
T=$(mktemp -d)
echo "file $f"; head -n 1 "$f"
echo "records by first key:"; cut -d"\"" -f2 "$f" | sort | uniq -c
echo "axiom records:"
grep -a "^{\"axiom\"" "$f" | cut -c1-300 > $T/ax.txt; cat $T/ax.txt
grep -a -o "\"axiom\":{[^}]*" "$f" | head -20
resolve() { local n=$1 out=""; while [ "$n" != 0 ] && [ -n "$n" ]; do l=$(grep -a -m1 "^{\"in\":$n," "$f"); s=$(echo "$l" | sed -n "s/.*\"str\":\"\([^\"]*\)\"}}.*/\1/p"); p=$(echo "$l" | sed -n "s/.*\"pre\":\([0-9]*\).*/\1/p"); out="$s${out:+.$out}"; n=$p; done; echo "$out"; }
for n in $(grep -a -o "\"axiom\":{[^}]*" "$f" | grep -o "\"name\":[0-9]*" | cut -d: -f2); do echo "axiom name index $n = $(resolve $n)"; done
