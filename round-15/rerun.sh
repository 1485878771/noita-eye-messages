#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1
python3 model.py
python3 flask.py
python3 proof.py >proof.log
g++ -std=c++17 -O3 -fopenmp -ffp-contract=off inverse.cpp -o inverse
./inverse >scan.log
python3 evaluate.py >results.txt
python3 build.py
python3 -c "import csv; print('\n'.join(r['flask'] for r in csv.DictReader(open('audit.csv'))))" >flasks.txt
node check.cjs >tool.log
cat scan.log proof.log tool.log
head -9 results.txt
