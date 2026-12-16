#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet --check SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 calibration.py "$tmp/cal.csv" |diff -u calibration.txt -
cmp calibration.csv "$tmp/cal.csv"
python3 distinguish.py |diff -u distinguish.txt -
for x in a b;do
 python3 replay.py keys/$x.txt "$tmp/$x" |diff -u "keys/$x.log" -
 cmp "$tmp/$x.json" "keys/$x.json"
 cmp "$tmp/$x.csv" "keys/$x.csv"
done
echo 'Forward replays, edit exclusions and calibration OK'
if [[ "${1:-}" == --quick ]]; then exit 0; fi
compile(){ g++ -O3 -std=c++17 -march=native "$1.cpp" -o "$tmp/$1"; }
compile exact
for x in a b;do
 k=5; if [[ $x == b ]];then k=4;fi
 {
   "$tmp/exact" "keys/$x.txt" 47 0
   "$tmp/exact" "keys/$x.txt" 47 "$k"
   "$tmp/exact" "keys/$x.txt" 48 0
 } | diff -u "keys/$x.exact" -
 echo "$x exact checks OK"
done
if [[ "${1:-}" == --search ]];then
 compile dense
 compile joint
 for x in a b;do
   seed=1; if [[ $x == b ]];then seed=2;fi
   "$tmp/dense" "$seed" 47 29 80 20000 300 80 >"$tmp/bank" 2>"$tmp/bank.log"
   "$tmp/joint" 47 210 1 180 <"$tmp/bank" >"$tmp/key" 2>"$tmp/search.log"
   cmp "$tmp/key" keys/$x.txt
   echo "$x search reproduced"
 done
fi
