#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 proof.py | diff -u proof.txt -
python3 replay.py "$tmp/trace" | diff -u results.txt -
cmp replay.csv "$tmp/trace"
echo "Integer proofs, masks and 4,108 forward steps OK"
if [[ "${1:-}" != --search ]]; then exit 0; fi
g++ -O3 -std=c++17 -march=native matching.cpp -o "$tmp/match"
"$tmp/match" 3 "$tmp/short" 46 29 29 1
"$tmp/match" 6 "$tmp/long" 200 59 59 1
python3 candidate.py "$tmp/short-29" 46 "$tmp/prefix"
python3 candidate.py "$tmp/long-59" 200 "$tmp/full"
for key in keys/*.json; do cmp "$key" "$tmp/${key##*/}"; done
echo "Four keys regenerated"
