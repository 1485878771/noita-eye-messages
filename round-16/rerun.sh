#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 inputs.py
python3 structural.py >structural.log
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS crib.cpp -o crib
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS -march=native keys.cpp -o keys
./crib >crib.csv
./keys >keys.csv 2>survivors.csv
python3 check.py > check.log
cat check.log
