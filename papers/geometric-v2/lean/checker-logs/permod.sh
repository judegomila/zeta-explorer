#!/bin/bash
# Inside the container, cwd = project. Usage: permod.sh TOOL PAR MAXGROUP
# Runs `lake env TOOL -v <module>` once per module of this project (one process per module:
# several modules in one process exceeded 64 GB), PAR processes at a time.
tool=$1; par=$2; maxg=$3
proj=$(basename "$PWD"); out=/checkers/logs/permod/$proj-$tool; rm -rf "$out"; mkdir -p "$out"
( cd .lake/build/lib/lean && find . -name "*.olean" ! -name "*.server.olean" ! -name "*.private.olean" | sed -e "s|^\./||" -e "s|\.olean$||" -e "s|/|.|g" | sort ) > "$out/modules.txt"
echo "modules in $PWD/.lake/build/lib/lean: $(wc -l < "$out/modules.txt")"
# a module name that is a prefix of others makes the tool replay the whole group in one process
: > "$out/run.txt"; : > "$out/skipped.txt"
while read -r m; do g=$(grep -c -E "^$(echo "$m" | sed "s/\./\\\\./g")(\.|$)" "$out/modules.txt"); if [ "$g" -le "$maxg" ]; then echo "$m" >> "$out/run.txt"; else echo "$m group=$g" >> "$out/skipped.txt"; fi; done < "$out/modules.txt"
echo "run individually: $(wc -l < "$out/run.txt"); skipped (name is a prefix of more than $maxg modules): $(wc -l < "$out/skipped.txt")"; cat "$out/skipped.txt"
export tool out
lake env xargs -a "$out/run.txt" -P "$par" -I{} bash -c "$tool -v {} > \"$out/{}.out\" 2>&1; echo \"{} rc=\$?\" >> \"$out/rc.txt\""
ok=$(grep -c " rc=0$" "$out/rc.txt"); bad=$(grep -v -c " rc=0$" "$out/rc.txt")
echo "processes exit 0: $ok; processes exit nonzero: $bad"; grep -v " rc=0$" "$out/rc.txt" | head -50
echo "lines \"replaying <module>\" printed: $(cat "$out"/*.out | grep -c "^replaying ")"
echo "other output lines:"; cat "$out"/*.out | grep -v "^replaying " | sort | uniq -c | sort -rn | head -20
[ "$bad" = 0 ]
