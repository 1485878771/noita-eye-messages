#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
pids=()
for i in 0 1 2 3; do python3 lens.py 10 9 14 2 "$i" >"s9-$i" & pids+=("$!"); done
for p in "${pids[@]}";do wait "$p";done
pids=()
for i in 3 7 11 15; do python3 lens.py 10 9 14 4 "$i" >"case$i" & pids+=("$!"); done
for p in "${pids[@]}";do wait "$p";done
for f in s9-0 s9-1 s9-2 case3 case7 case11; do grep -q '^unsat' "$f"; done
cat case15
