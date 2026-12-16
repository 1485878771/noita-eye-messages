#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python3 check_final.py | tee replay.txt
python3 filter.py | tee filter.txt
python3 test_filter.py | tee test_filter.txt
python3 reductions.py | tee reductions.txt
python3 pairs.py >build/pairs.in
for f in pairs planted ranges; do
    g++ -O3 -std=c++17 -march=native "$f.cpp" -o build/"$f"
done
build/pairs <build/pairs.in | tee pairs.txt
build/planted | tee positive.txt
build/ranges 30 3 5000 <constraints.txt | tee ranges.txt
grep -q 'total 718794 .*open 0 sat 0' ranges.txt
python3 order.py 0 0
pids=()
for i in 23 24; do for j in 37 40; do
    python3 order.py "$i" "$j" >"order-$i-$j.txt" &
    pids+=("$!")
done; done
for pid in "${pids[@]}"; do wait "$pid"; done
cat order-*.txt
if [[ "${1:-}" == "--full" ]]; then
    g++ -std=c++17 -O3 -march=native -fopenmp sparse.cpp -o build/sparse
    for k in 2 3 4 5 6; do build/sparse "$k" <constraints.txt; done > small.txt
    build/sparse 7 <constraints.txt > k7.txt
    g++ -std=c++17 -O3 -march=native explore.cpp -o build/explore
    build/explore 13 1000 <constraints.txt >try.log
    python3 reductions.py > reductions.txt
fi
python3 - <<'PY'
import math
a=[list(map(int,l.split())) for p in ['small.txt','k7.txt'] for l in open(p)]
assert len(a)==6
for d,(k,n,leaves,miss) in enumerate(a,2):
    assert k==d and n==math.comb(82,k) and miss==0
print("Checked edge counts",83+sum(v[1] for v in a))
PY
