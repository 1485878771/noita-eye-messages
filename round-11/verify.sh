#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 replay.py prefix.txt "$tmp/prefix" |diff -u prefix.log -
python3 sweep_check.py
python3 proof.py "$tmp/min" |diff -u proof.txt -
for f in prefix.csv prefix.json min.csv min.json; do cmp "$tmp/$f" "$f"; done
echo 'Forward replays, ranks and 16 trigger patterns OK'
if [[ "${1:-}" == --quick ]]; then exit 0; fi
compile(){ g++ -std=c++17 -O3 -march=native "$1.cpp" -o "$tmp/$1"; }
compile geometry
"$tmp/geometry" |diff -u geometry.txt -
compile exact
"$tmp/exact" prefix.txt 48 0 |diff -u control.txt -
"$tmp/exact" prefix.txt 49 0 |diff -u radius.txt -
echo 'Geometry and radius-two exclusions OK'
if [[ "${1:-}" == --search ]]; then
 compile combine
 "$tmp/combine" 48 1 8 200 <bank48.txt >"$tmp/discovered" 2>"$tmp/search.log"
 cmp prefix.txt "$tmp/discovered"
 compile pairfit
 "$tmp/pairfit" 1 3 0 "$tmp/paired" 2>"$tmp/pair.log"
 cmp min.txt "$tmp/paired"
 compile variants
 for i in 0 1 2 3 4 5 6 7 10 11 14 15;do
   "$tmp/variants" 7 2 0 "$tmp/y" "$i" 2>"$tmp/y.log"
   cmp "patterns/y$i.txt" "$tmp/y"
 done
 echo "All selected witnesses regenerated"
fi
