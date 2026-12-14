# Noita Eye Messages · 平行世界眼睛谜题

**Unsolved.** How many read positions would a shuffle cipher need to produce the nine Eye Messages in Noita’s parallel worlds? This repository contains the Round 3 experiments, code and search checkpoints. No plaintext or game algorithm has been confirmed.

[中文研究报告](REPORT.zh-CN.md) · [English methods](METHODS.md) · [中英词条索引 / Keyword index](INDEX.md) · [Data sources](SOURCES.md) · [Open problems](#open-problems)

## Round 3 findings

| Hypothesis | What the data require | What remains open |
|---|---|---|
| A single permutation of 83 positions is applied after every symbol | **At least 42 read positions** for a shared starting state. Two implementations checked 380 subproblems. | Whether 42 suffice |
| The selected card is removed and reinserted at a fixed depth | **At least 13 positions** for an arbitrary layout | Whether 30 suffice |
| 30 positions in exactly four contiguous runs, fixed reinsertion | **161,482,198 of 164,736,936** layout and depth combinations excluded after symmetry reduction | **3,254,738** unresolved combinations |

The 98.02% figure applies only to the four-run search. An unresolved combination may still be impossible. The fixed-permutation result also rules out 30 positions after dropping any two messages, and in a separate experiment with a linear header offset. Neither extension claims the full 42-position bound.

## 中文摘要

《Noita》（女巫）平行世界的九条眼睛密文仍未解开。本项目研究五向眼睛按三联符转录后得到的 83 种符号。每轮做同一个位置置换时，共同初态至少需要 **42** 个读牌位置。抽牌后固定插回时，任意布局的已证下限为 **13**，仍不能排除任意 30 个位置。四段布局的剩余清单可直接继续搜索。

从[完整中文推导](REPORT.zh-CN.md)或[词条索引](INDEX.md)进入。欢迎提交能重放九条密文的实例、反例和可复查的剪枝证明。

## Reproduce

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
