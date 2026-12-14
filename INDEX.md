# Noita Eye Messages · 中英词条索引

[Research overview / 研究概览](README.md) · [中文报告](REPORT.zh-CN.md) · [English methods](METHODS.md)

## Puzzle and data · 谜题与数据

| English search terms | 中文检索词 | Relevant material |
|---|---|---|
| Noita Eye Messages, Eye Puzzle, Eye Glyphs, Eye Cipher | Noita 眼睛谜题、女巫眼睛谜题、眼睛迷题、眼睛密文 | [Research report](REPORT.zh-CN.md) |
| Parallel Worlds, East 1–5, West 1–4, E1–E5, W1–W4 | 平行世界、东世界、西世界、九条密文 | [JSON](round-03/second.json) · [CSV](round-03/raw.csv) |
| Five directions, trigrams, 83 symbols, glyph transcription | 五向眼睛、三联符、83 种符号、转录顺序 | [Reading convention](SOURCES.md) · [Input checks](round-03/check.py) |
| Header, starting phase, affine offset | 标头、起始相位、线性偏移 | [3,486 checks](round-03/header.txt) · [Code](round-03/header.py) |

## Cryptanalysis and proofs · 密码分析与证明

| English search terms | 中文检索词 | Relevant material |
|---|---|---|
| Fixed permutation, periodic shuffle, cycle decomposition | 固定置换、固定洗牌、置换环分解 | [42-position bound](METHODS.md#fixed-permutation) · [Verifier](round-03/certify.cpp) |
| Cyclic shifts, set cover, residue sets | 循环移位、集合覆盖、时间余数集合 | [Orbit search](round-03/orbit.cpp) · [Tracked labels](round-03/top.cpp) |
| Dynamic programming, lower bound | 动态规划、下界、计算机辅助证明 | [Recurrence](round-03/dp.py) · [380 jobs](round-03/jobs.txt) · [Results](round-03/results.txt) |
| Leave-one-out, leave-two-out, robustness | 删行检验、转录误差、稳健性 | [Single](round-03/robustness.txt) · [Double](round-03/drop2.txt) · [Exceptions](round-03/exception.txt) |
| Move-to-depth, fixed reinsertion, deck cipher | 动态牌组、固定插回、抽牌、读牌位置 | [13-position bound](METHODS.md#fixed-reinsertion) · [454 constraints](round-03/constraints.txt) |
| Z3, SMT, SAT, cardinality constraints | 约束求解、基数约束、可满足性 | [Near positions](round-03/make_sat.py) · [Far positions](round-03/far.cpp) · [Unresolved branch](round-03/case15) |
| Four contiguous runs, branch and bound, pruning | 四段连续布局、分支定界、剪枝 | [Sieve](round-03/sieve.cpp) · [Search](round-03/regroup.cpp) · [Counts](round-03/check.py) |
| Reproducible research, C++17, Python, checkpoint | 开源复现、断点续算、未判定组合 | [Run](verify.sh) · [Archive](round-03/remaining.bin) · [Reader](round-03/archive.py) |

## GitHub search · 站内搜索

- [Noita Eye Messages repositories](https://github.com/search?q=noita+eye+messages&type=repositories)
- [Noita Eye Puzzle repositories](https://github.com/search?q=noita+eye+puzzle&type=repositories)
- [Search this repository for fixed reinsertion](https://github.com/search?q=repo%3A1485878771%2Fnoita-eye-messages+reinsertion&type=code)
- [在本仓库检索「固定插回」](https://github.com/search?q=repo%3A1485878771%2Fnoita-eye-messages+%E5%9B%BA%E5%AE%9A%E6%8F%92%E5%9B%9E&type=code)
