#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --check --quiet SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 check.py | diff -u check.txt -
python3 score.py | diff -u transfer.txt -
if [[ "${1:-}" == --quick ]]; then echo "Stored results and replay OK"; exit 0; fi
compile() { g++ -O3 -march=native -std=c++17 -fopenmp "$1.cpp" -o "$tmp/$1"; }
for f in lower audit orbit first; do compile "$f"; done
"$tmp/lower" | diff -u lower.txt -
"$tmp/audit" 39 | diff -u audit.txt -
python3 tokens.py 39 | "$tmp/orbit" 30000000 | diff -u orbit.txt -
python3 first.py | "$tmp/first" 12000 | diff -u first.txt -
python3 exact.py | diff -u exact.txt -
echo 'Two cover checks, paired bounds and witness OK'
if [[ $# == 2 ]]; then
    compile transfer
    python3 prepare.py "$1" "$2" | "$tmp/transfer" | diff -u probabilities.csv -
    compile construct
    cp seed.txt raw.csv "$tmp/"
    (cd "$tmp" && ./construct > trace)
    diff -u start.txt "$tmp/start.txt"
    diff -u cycle.txt "$tmp/cycle.txt"
    echo 'Simulations and witness reconstruction OK'
fi
