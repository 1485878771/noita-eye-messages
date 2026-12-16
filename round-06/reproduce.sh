#!/usr/bin/env bash
set -euo pipefail
# Invoke in the folder containing this file. With no arguments, verify the bundled statistics.
export LC_ALL=C
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
sha256sum -c SHA256SUMS
python3 verify.py | diff - verified.txt
python3 assess.py output real | diff - results.txt
python3 diagnostics.py output | diff - diagnostics.txt
python3 extra.py output | diff - extra.txt
python3 sensitivity.py output | diff - sensitivity.txt
if [ "$#" -eq 0 ]; then echo 'Bundled results PASS'; exit 0; fi
[ "$#" -eq 2 ] || { echo 'supply kalevala.txt and ch.usfm'; exit 1; }
python3 prepare.py "$1" "$2" > "$work/input"
g++ -std=c++17 -O3 simulate.cpp -o "$work/sim"
for mode in cal test en copy real fi2 en2; do
    case "$mode" in
        real) n=1 ;;
        fi2|en2) n=12000 ;;
        *) n=3000 ;;
    esac
    "$work/sim" "$mode" "$n" < "$work/input" | cmp - "output/$mode.csv"
    echo "$mode PASS"
done
