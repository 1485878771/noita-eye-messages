#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
for name in audit positive; do
    g++ -O3 -std=c++17 -march=native "$name.cpp" -o "build/$name"
done
python3 recency.py > recency.txt
python3 cribs.py > cribs.txt
python3 verify.py > verify.txt
build/positive > positive.txt
build/audit 32 < constraints.txt > audit32.txt
cat verify.txt positive.txt audit32.txt
if [[ "${1:-}" == "--full" ]]; then
    for name in ap refine edge; do
        g++ -O3 -std=c++17 -march=native "$name.cpp" -o "build/$name"
    done
    build/edge 5 < constraints.txt > edge.txt
    python3 verify.py > verify.txt
    build/audit 30 < constraints.txt > audit30.txt
    build/ap 30 100000 < constraints.txt > ap30.txt
    build/ap 32 50000 < constraints.txt > ap32.txt
    build/refine 32 ap32.txt < constraints.txt > refined.txt
    tail -n1 ap30.txt ap32.txt refined.txt
    python3 sums.py > sums.txt
    python3 family.py > family.txt
fi
if [[ -f mead.usfm && -f hm107.md ]]; then
    python3 corpus.py > corpus.txt
    tail -n1 corpus.txt
fi
