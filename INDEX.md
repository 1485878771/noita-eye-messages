# Noita Eye Messages · 中英词条索引

[Research overview / 研究概览](README.md) · [第三轮中文报告](REPORT.zh-CN.md) · [English methods](METHODS.md)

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

## Topic index for rounds 01–16 · 全轮次检索

[Back to the full timeline / 返回研究进度表](README.md#rounds)

| English keywords | 中文关键词 | Reports and artifacts |
|---|---|---|
| Arithmetic progression, joint deck, edit distance | 等差数列、共同初态、最少差异 | [01](round-01/Eyes-01.md) · [02](round-02/Eyes-02.md) · [03](REPORT.zh-CN.md) |
| Cessation cipher, Void Liquid calendar, creation myth | 终止法术、虚空液体日历、坩埚、创世铭文 | [04](round-04/Eyes-04.md) · [05](round-05/Eyes-05.md) |
| Phrase reset, positional coincidences, isomorphs, shuffle | 短语边界、同位重合、同构、洗牌 | [06](round-06/Eyes-06.md) · [Opening test](community/opening/README.md) |
| GAK, group autokey, top swap, deck cipher | 群自密钥、顶牌交换、牌组密码 | [07](round-07/README.md) · [08](round-08/README.md) |
| Common prefix, disjoint swaps, trigger slots | 公共前缀、双次交换、触发位置 | [09](round-09/README.md) · [10](round-10/README.md) · [11](round-11/README.md) · [12](round-12/README.md) |
| Karl, racing cart, eye directions, shuffled controls | 卡尔的跑道、小车、眼睛方向、对照实验 | [13](round-13/Eyes-13.md) · [Route](round-13/Karl-Lap.png) |
| Fast travel room, portals, friend room, biome coordinates | 快速旅行室、隐藏传送门、好友房、区块坐标 | [14](round-14/Eyes-14.md) · [Seed lookup](round-14/seeds.csv) |
| Lively Concoction, LC, Alchemic Precursor, AP, Draught of Midas, starting flask, seed collision | 活性混合物、炼金前体、点金药水、开局药瓶、种子碰撞 | [15](round-15/Eyes-15.md) · [Calculator](round-15/Eye-Alchemy.html) · [Data](round-15/audit.csv.gz) |
| Secret messages, G9, we are watching you, crib, repeating key, mod 83 | 主世界留言、我们正在注视着你、已知明文、循环密钥、模 83 | [16](round-16/Eyes-16.md) · [Survivors](round-16/survivors.csv) |
| Prior work, reproduction, negative results | 社区查重、可复现性、排除结果 | [Review](community/Noita-Eye-Community-Check.md) · [Checks](verify-all.sh) |
