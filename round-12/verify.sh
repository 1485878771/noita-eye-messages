#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 check.py "$tmp/selected" | diff -u checked.txt -
diff -ru selected "$tmp/selected"
echo 'Stored inventories and positive replays OK'
if [[ "${1:-}" == --quick ]]; then exit 0; fi
ulimit -s 65536
compile(){ g++ -O3 -std=c++17 -march=native "$1.cpp" -o "$tmp/$1"; }
for f in solve two plus trade positions; do compile "$f";done
python3 test_known.py "$tmp/solve" "$tmp/two" | diff -u known.txt -
echo '1000 positive controls OK'
cut -d' ' -f1-3 unresolved.txt | "$tmp/solve" 49 0 |cmp - closed.txt
python3 cases.py | "$tmp/solve" 49 0 |cmp - full.txt
python3 cases.py | "$tmp/solve" 48 0 |cmp - baseline.txt
awk '$4==1{for(i=0;i<512;i++)print $1,$2,$3,i}' baseline.txt | "$tmp/solve" 49 0 sets |cmp - subsets.txt
awk '$4==1{for(l=0;l<9;l++)for(r=0;r<82;r++)print $1,$2,$3,l,r}' baseline.txt|"$tmp/positions" 49 |cmp - positions.txt
awk '{print $3,$4,$5,$1,$2}' extras.txt | "$tmp/plus" 49 0 |cmp - extras.txt
awk '$6==1{print $3,$4,$5,$1,$2}' extras.txt | "$tmp/plus" 50 0 |cmp - long50.txt
awk '$6==1{print $3,$4,$5,$1,$2}' extension.txt | "$tmp/plus" 50 0 |cmp - extra50.txt
awk '{print $3,$4,$5,$1,$2}' trade.txt | "$tmp/trade" 49 0 |cmp - trade.txt
echo 'Single-trigger grid, subsets, required slots and follow-ups OK'
if [[ "${1:-}" != --full ]]; then exit 0;fi
python3 expansion.py | "$tmp/plus" 49 0 | sort -nk3,3 -nk4,4 -nk1,1 -nk5,5 | cmp - extension.txt
# Consume the interleaved shards in generator order. Each pack is accepted only
# if the full ordered key list matches, every case was decided, and all failed.
for label in pairs rest; do
    if [[ $label == pairs ]];then exe=two; src=two_cases; else exe=plus;src=rest;fi
    python3 "$src.py" | split -n r/6 -d - "$tmp/in"
    pids=()
    for i in 00 01 02 03 04 05;do
        "$tmp/$exe" 49 0 <"$tmp/in$i" >"$tmp/output$i" &
        pids+=($!)
    done
    for pid in "${pids[@]}";do wait "$pid"; done
    python3 packruns.py "$label" "$tmp/$label.z" "$tmp"/output??
    python3 - "$label.z" "$tmp/$label.z" <<'PY'
import zlib,sys
from pathlib import Path
assert zlib.decompress(Path(sys.argv[1]).read_bytes())==zlib.decompress(Path(sys.argv[2]).read_bytes())
PY
done
