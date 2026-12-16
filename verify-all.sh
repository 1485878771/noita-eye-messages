#!/usr/bin/env bash
# Use a temporary copy so generated files never replace the checkout.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
case "${1:-}" in ""|--latest) ;; *) echo "Usage: bash verify-all.sh [--latest]" >&2; exit 2;; esac
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
sha256sum --quiet -c RELEASE.sha256
cp -R round-?? community verify.sh "$work/"
cd "$work"
gzip -dc round-15/audit.csv.gz >round-15/audit.csv
for d in round-?? community/opening; do
    if [[ -f "$d/SHA256SUMS" ]]; then (cd "$d" && sha256sum --quiet -c SHA256SUMS); fi
done
echo 'Archive checksums OK'
(cd round-01 && python3 verify.py | diff -u verify.txt -)
(cd round-02 && python3 check_final.py | diff -u replay.txt -)
bash verify.sh --check > r03.log
(cd round-04 && python3 verify.py | diff -u results.txt - && python3 cauldron.py | diff -u cauldron-results.txt -)
(cd round-05 && python3 check.py | diff -u results.txt -)
(cd round-06 && bash reproduce.sh > ../r06.log)
(cd community/opening && python3 replay.py | diff -u replay.txt -)
echo 'Rounds 01–06 and the opening replay OK'
for r in 07 08 09 10 11 12; do
    echo "Round $r"
    (cd "round-$r" && bash verify.sh --quick)
done
(cd round-13 && python3 prepare.py > ../directions.log && python3 analyze.py | diff -u summary.txt -)
cmp round-13/free.txt round-14/free.txt
(cd round-14 && python3 validation.py)
(cd round-15 && python3 proof.py | diff -u proof.log - && python3 flask.py && python3 build.py && sha256sum --quiet -c SHA256SUMS)
(cd round-16 && python3 verify.py ../round-13/eyes.json && python3 structural.py | diff -u structural.log - && python3 check.py |diff -u check.log -)
echo 'Rounds 13–16 stored data and selected checks OK'
if [[ "${1:-}" == --latest ]]; then
    (cd round-13 && g++ -std=c++17 -O3 -fopenmp run.cpp -o run && OMP_NUM_THREADS=8 ./run 999 && python3 analyze.py |diff -u summary.txt -)
    (cd round-14 && bash rerun.sh)
    for file in round-13/{controls.csv,free.csv,free.txt,paths.txt,runs.csv} round-14/{stats.log,robustness.log}; do cmp "$file" "$OLDPWD/$file"; done
    for r in 15 16; do
        (cd "round-$r" && bash rerun.sh && sha256sum --quiet -c SHA256SUMS)
    done
    echo 'Full 13–16 numerical reruns OK'
fi
