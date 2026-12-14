#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
compile() { g++ -O3 -std=c++17 -march=native -fopenmp "$1.cpp" -o "$1"; }
for name in orbit top certify planted far; do compile "$name"; done
python3 rebuild.py
./certify <jobs.txt >results.txt
python3 verifydp.py
python3 recheck.py
python3 control.py
python3 robustness.py | tee robustness.txt
python3 drop2.py >drop2.txt
python3 exception.py >exception.txt
python3 header.py >header.txt
python3 stats.py
./planted
./far 8 41 10 3 20 out <constraints.txt >far3
if [[ ${1:-} == --full ]]; then
    for name in sparse triple sieve direct regroup; do compile "$name"; done
    for n in 2 3 4 5 6; do ./sparse "$n" <constraints.txt; done >small.txt
    ./sparse 7 <constraints.txt >k7.txt
    for q in 33 36 39 42 45; do ./triple "$q" 3 10 <constraints.txt >"t$q"; done
    ./sieve 45 >sieve45
    ./direct 8 41 5 rest next <constraints.txt >next.log
    ./regroup 18 22 150 next after <constraints.txt >after.log
    ./regroup 20 22 2000 after late <constraints.txt >late.log
    ./regroup 21 22 20000 late final <constraints.txt >final.log
    ./regroup 22 22 1000000 final last <constraints.txt >last.log
    python3 archive.py make
fi
if [[ ${1:-} != --quick ]]; then
    pids=()
    for i in 0 1 2 3; do
        python3 lens.py 10 8 16 2 "$i" >"split$i" &
        pids+=("$!")
    done
    for p in "${pids[@]}"; do wait "$p"; done
fi
python3 check.py
