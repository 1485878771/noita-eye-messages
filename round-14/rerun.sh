#!/bin/sh
set -eu
export OMP_NUM_THREADS=8
python3 validation.py
for k in extra portal; do
 g++ -O3 -std=c++17 -fopenmp "$k.cpp" -o "$k"
 "./$k" > "$k.txt"
done
python3 report.py > stats.log
python3 robustread.py > robustness.log
