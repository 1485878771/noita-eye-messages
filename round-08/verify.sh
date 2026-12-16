#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 verify.py "$tmp/trace.csv" | diff -u results.txt -
cmp "$tmp/trace.csv" replay.csv
echo 'Bounds and four forward replays OK'
if [[ "${1:-}" != --search ]]; then exit 0; fi
root=$PWD
cp raw.csv "$tmp/"
cd "$tmp"
compile() { g++ -O3 -std=c++17 "$root/search/$1.cpp" "${@:2}" -o run; }
for variant in minimum firstfour; do
 flags=()
 if [[ $variant == firstfour ]]; then flags=(-DFIRST_FOUR); fi
 compile edits "${flags[@]}"
 ./run > stage1.log
 compile edits "${flags[@]}" -DREDUCE
 ./run 1 > stage2.log
 cmp reduced1.txt "$root/keys/$variant.txt"
 echo "$variant regenerated"
done
for variant in directions alchemy; do
 if [[ $variant == directions ]]; then source=phrase; index=0; flags=()
 else source=gold; index=1; flags=(-DGOLD); fi
 compile "$source"
 ./run > candidates.txt
 compile words "${flags[@]}"
 ./run "$index" > stage2.log
 cmp "word$index.txt" "$root/keys/$variant.txt"
 echo "$variant regenerated"
done
