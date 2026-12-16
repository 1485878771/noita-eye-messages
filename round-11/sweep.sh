#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -march=native -std=c++17 sweep_initial.cpp -o "$tmp/baseline"
g++ -O3 -march=native -std=c++17 sweep.cpp -o "$tmp/again"
for i in 0 1 2 3 4 5; do
 "$tmp/baseline" prefix.txt 49 "$i" >"$tmp/log$i" &
done
wait
grep -h '^trigger' "$tmp"/log* |sort -nk2 |diff -u sweep_counts.txt -
grep -h '^retry' "$tmp"/log* |cut -d' ' -f2- |sort -n -k3,3 -k1,1 -k2,2 |diff -u retry.txt -
split -n r/6 -d retry.txt "$tmp/batch"
for i in 00 01 02 03 04 05;do
 "$tmp/again" prefix.txt 49 6 <"$tmp/batch$i" >"$tmp/result$i" &
done
wait
cat "$tmp"/result* |sort -n -k3,3 -k1,1 -k2,2 |diff -u unresolved.txt -
python3 sweep_check.py
