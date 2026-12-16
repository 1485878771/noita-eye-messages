# Data and attribution · 数据来源

The nine numerical transcriptions agree at all 1,036 positions. Remove the first value of each row as a header and take the next value, 66, as time zero. That leaves 1,027 observations. Message names use E for east and W for west. The tests begin from the 83-symbol reading. They do not independently reconstruct the original eye directions from game images.

| Local file | Community transcription | Git blob SHA-1 |
|---|---|---|
| [raw.csv](round-03/raw.csv) | [ngraham20 / NoitaCryptographyResearch](https://github.com/ngraham20/NoitaCryptographyResearch/blob/HEAD/eye/reference/noita_eye_data_trigrams.csv) | `be416cbdbbb67979930a78492bac25fbe2903cab` |
| [second.json](round-03/second.json) | [Neontree0720 / lumencrypt-research](https://github.com/Neontree0720/lumencrypt-research/blob/HEAD/noita/data/seq.json) | `6d9c396c10540731e8aee2f4b7028843f0f33248` |

The links follow the upstream default branches. The hashes identify the precise inputs used here. From the repository root, run `git hash-object round-03/raw.csv round-03/second.json` to compare. [SHA256SUMS](round-03/SHA256SUMS) also covers the archived research files.

The fixed-reinsertion hypothesis follows the discussion in [trapperl / noita-eye-puzzle, sections 4.2–4.3](https://github.com/trapperl/noita-eye-puzzle/blob/main/FINDINGS.md). The reported bounds depend on the conventions above. A shared transcription mistake or a different cipher can invalidate their application to the game.

The MIT license applies to the original research code and documentation. Attribution and any rights in third-party materials remain with their respective authors. No game assets or third-party solver binaries are included.

## Extended research archive · Rounds 01–16

The initial description above concerns round 03. Later experiments explicitly test other conventions. The data in individual folders are pinned to their archived versions, including line endings. The MIT license applies to original contributions. Upstream data, third-party material, and game content remain subject to their respective rights.

- [Community cross-check](community/Noita-Eye-Community-Check.md) records prior work and scope. [Opening test](community/opening/README.md) credits Chase Brower. Round 06 includes numerical summaries and simulation observations. Obtain optional external language corpora from the sources in the original reports.
- [Round 13](round-13/Eyes-13.md) credits the raw directions and the game data source. It uses derived collision intervals and offline approximations. [Round 14](round-14/Eyes-14.md) covers map coordinates and trigger observations.
- [Round 15](round-15/Eyes-15.md) links the position generator, NARG, Noita Tools and the starting-flask data. The raw audit table is compressed losslessly as [audit.csv.gz](round-15/audit.csv.gz). All 100,000 simulated cases are included.
- [Round 16 input notes](round-16/sources.md) link both message transcriptions and earlier analyses. The repository uses normalized equality patterns for the buried inscriptions.
