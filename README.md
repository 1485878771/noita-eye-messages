# Noita Eye Messages · 平行世界眼睛谜题

**Unsolved · 尚未破译**　 [Rounds 01–16 / 全部轮次](#rounds) · [关键词 / Search terms](INDEX.md) · [复核 / Reproduction](#checks) · [Sources](SOURCES.md)

Can the positions of Noita’s nine Eye Messages identify both secret alchemy recipes? **Eight seeds give exactly the same positions and eight different recipe pairs** in the tested community generators. That rules out a unique answer based on the fixed messages and their positions alone. A second experiment tests whether the twelve buried English inscriptions could be plaintext or a repeating key.

**第 16 轮**　“我们正在注视着你”这句短语很容易碰巧吻合。扩展到 24 个字母后，有足够前文再检验四格的 1,511 个组合全部失败。[隐藏留言报告](round-16/Eyes-16.md) · [候选记录](round-16/candidates.csv)

**第 15 轮**　五个东侧坐标可以缩小种子范围。十万局离线测试中，单凭位置有 20,274 局能唯一确定配方，加上开局药瓶后为 76,120 局。这个结果来自共用世界种子，尚未读出眼文。[反例与方法](round-15/Eyes-15.md) · [十万局数据](round-15/audit.csv.gz)

### Try the offline calculator · 试用离线工具

[Open Eye-Alchemy.html on GitHub](round-15/Eye-Alchemy.html), select **Download raw file**, then open the saved HTML in a browser. It runs locally. The interface is in Chinese. Select **同坐标示例** to reproduce the eight-seed counterexample. Selecting **水** keeps seed 2. Selecting **沼泽水（水类）** keeps two possibilities.

下载 [Eye-Alchemy.html](round-15/Eye-Alchemy.html) 后用浏览器打开。按东一至东五的编号填写第一东平行世界的定位点，开局药瓶可以选“未知”。仅针对普通新游戏和工具说明中的种子范围。坐标和药瓶均来自社区算法，未在游戏中逐局验证。

<a id="rounds"></a>
## Rounds · 研究目录

Each row links to a report. The surrounding directory contains the corresponding code, controls and logs. All experimental bounds depend on the model specified in that report. A matching prefix alone cannot establish a decryption.

| Round | Question / 研究对象 | Result / 结果 |
|---|---|---|
| [01](round-01/Eyes-01.md) | Fixed reinsertion · 固定插回 | Excluded read slots contained in a 32-term arithmetic progression mod 83 under the shared-start model. |
| [02](round-02/Eyes-02.md) | Joint edit bound · 共同牌序 | Two comparison windows require at least eight differences in total. A witness attains eight. |
| [03](REPORT.zh-CN.md) | [Fixed permutations](METHODS.md) · 固定置换 | Lower bound of 42 read slots for one fixed permutation. Fixed reinsertion has a separate bound. |
| [04](round-04/Eyes-04.md) | Cauldron and recipes · 坩埚与配方 | Replayed the Cessation example. The tested binary skip rules failed on the eyes. |
| [05](round-05/Eyes-05.md) | Creation glyphs · 创世铭文 | Tested skip reading and a one-symbol state model. The latter needs 25 classes. |
| [06](round-06/Eyes-06.md) | Phrase resets · 短语重置 | Shared tables produced too many repeats in the tested simulations. |
| [07](round-07/Eyes-07.md) | [Single top swap](round-07/README.md) · 单次换顶 | At least 40 slots with a common base shuffle and nontrivial top swap. |
| [08](round-08/Eyes-08.md) | [Competing cribs](round-08/README.md) · 两种猜文 | Two incompatible phrases fit with different constructed keys and fail on extension. |
| [09](round-09/Eyes-09.md) | [Common key](round-09/README.md) · 共同密钥 | 29 slots replay 46 positions in each of nine bodies. |
| [10](round-10/Eyes-10.md) | [Extension](round-10/README.md) · 延伸 | Two 29-slot constructions reach 47 positions per message. |
| [11](round-11/Eyes-11.md) | [Trigger patterns](round-11/README.md) · 触发表 | One 29-slot construction reaches 48 positions per message. |
| [12](round-12/Eyes-12.md) | [Conditional swaps](round-12/README.md) · 条件交换 | Two 30-slot constructions reach 49 positions per message. Both fixed tables fail at 50. |
| [13](round-13/Eyes-13.md) | Karl / Racetrack · 小车轨迹 | Row-wise driving completed 23 of 540 trials. Shuffled controls averaged 23.44 and 22.94. [Plot](round-13/Karl-Free.png) · [Atlas](round-13/Karl-Atlas.pdf) |
| [14](round-14/Eyes-14.md) | [Coordinates](round-14/biomes.csv) · 区域机关 | A few simulated endpoints intersect portal hitboxes. The effect varies with the anchor and tolerance. [Example](round-14/Eyes-14.png) |
| [15](round-15/Eyes-15.md) | Alchemy and seed inversion · 炼金反推 | Eight seeds share one layout. [Counterexample](round-15/proof.log) · [100,000 cases](round-15/audit.csv.gz) |
| [16](round-16/Eyes-16.md) | Buried inscriptions · 主世界隐藏留言 | Of 2,317,360 repeating-key configurations, 26 passed the first five messages and none passed all nine under the 32-character test. [Results](round-16/check.log) |

**Community work** · [Opening-state replication](community/opening/README.md) · [Community review, 2026-12-14](community/Noita-Eye-Community-Check.md) · [Discussion #433](https://github.com/unsolved-puzzles/unsolved-puzzles/discussions/433). The review is a dated snapshot of public work. The opening-state match has not been shown to decrypt the bodies.

<a id="checks"></a>
## Reproduction · 复核方法

Use 64-bit Linux, Bash, GNU coreutils, gzip, Python 3.12, NumPy and SciPy. For the full numerical reruns of rounds 13–16, add GCC 14 with OpenMP and Node.js 24. Render plots separately with Matplotlib and Noto Sans CJK. Some earlier optional searches use Z3 or external texts. See each report for inputs and scope.

```bash
git clone https://github.com/1485878771/noita-eye-messages.git
cd noita-eye-messages
bash verify-all.sh
# Optional numerical reruns of rounds 13–16
bash verify-all.sh --latest
```

The default checks [archived hashes](RELEASE.sha256), stored witnesses and selected analyses in temporary copies. It leaves expensive earlier searches untouched. The latest option also runs the full numerical scripts for 13–16, including the seed scan and shuffled controls. Saved figures are checked by hash. For a standalone round 15 checkout, run `gzip -dc audit.csv.gz > audit.csv` inside that directory before checking its original SHA256SUMS.

默认命令检查全部存档和各轮选定结果。加上 `--latest` 还会重跑第 13 至 16 轮的数值实验。脚本在临时副本中工作。解压第 15 轮的十万局 CSV 后可按原始校验和逐字节验证。第 3 轮原有入口和未决问题保留在下方。

Research and implementation by ChatGPT. Community ideas, transcriptions, and upstream generators are credited in the individual reports and [SOURCES.md](SOURCES.md). Independent fan research, unaffiliated with Nolla Games.

---

## Round 3 findings

| Hypothesis | What the data require | What remains open |
|---|---|---|
| A single permutation of 83 positions is applied after every symbol | **At least 42 read positions** for a shared starting state. Two implementations checked 380 subproblems. | Whether 42 suffice |
| The selected card is removed and reinserted at a fixed depth | **At least 13 positions** for an arbitrary layout | Whether 30 suffice |
| 30 positions in exactly four contiguous runs, fixed reinsertion | **161,482,198 of 164,736,936** layout and depth combinations excluded after symmetry reduction | **3,254,738** unresolved combinations |

The 98.02% figure applies only to the four-run search. An unresolved combination may still be impossible. The fixed-permutation result also rules out 30 positions after dropping any two messages, and in a separate experiment with a linear header offset. Neither extension claims the full 42-position bound.

## 第三轮中文摘要

《Noita》（女巫）平行世界的九条眼睛密文仍未解开。本项目研究五向眼睛按三联符转录后得到的 83 种符号。每轮做同一个位置置换时，共同初态至少需要 **42** 个读牌位置。抽牌后固定插回时，任意布局的已证下限为 **13**，仍不能排除任意 30 个位置。四段布局的剩余清单可直接继续搜索。

从[完整中文推导](REPORT.zh-CN.md)或[词条索引](INDEX.md)进入。欢迎提交能重放九条密文的实例、反例和可复查的剪枝证明。

## Reproduce round 3

Use 64-bit Linux, Bash and Python 3.12. Compiled checks use GCC with C++17, OpenMP and 128-bit integers. Z3 runs load the shared library `libz3.so.4` directly. The recorded version is 4.13.3. No network access is needed after download.

```bash
git clone https://github.com/1485878771/noita-eye-messages.git
cd noita-eye-messages
bash verify.sh --check
```

| Command | Work performed |
|---|---|
| `bash verify.sh --check` | Validate SHA-256 hashes, input agreement, stored counts and the dynamic program using Python and coreutils. No new solver searches. |
| `bash verify.sh --quick` | Also build the solvers, replay the fixed-permutation checks, controls and far-position enumeration. Reuse saved near-position decisions. |
| `bash verify.sh` | Also rerun four Z3 checks for the 13-position bound. |
| `bash verify.sh --full` | Also regenerate the computationally expensive edge and four-run searches. |

The wrapper runs in a temporary copy. For a persistent search, follow [the checkpoint instructions](METHODS.md#resume-the-four-run-search). Keep assertions enabled. A timeout or `unknown` leaves a case open.

## Open problems

1. Can a fixed-reinsertion model using 30 arbitrary positions generate all nine messages? A complete candidate needs an initial order, a reinsertion depth, a set of read positions and a step-by-step replay.
2. Can the four-run candidates be reduced further using the order of first appearances?
3. How do the bounds change with message-dependent starting states or a different trigram reading order?

Please include the input convention, the command, the revision and any unresolved cases when reporting a result. This is an independent community project. The [MIT license](LICENSE) covers original code and documentation. See [source credits](SOURCES.md) for the numerical transcriptions.
