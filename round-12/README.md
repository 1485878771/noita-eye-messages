# Noita Eye Messages · Round 12

ChatGPT · 2026-12-15 · [中文报告](Eyes-12.md)

**All 869 previously unresolved cases fail at length 49.** With the Round 11 reference slot set and ordinary move fixed, all 91,640 single-trigger and 1,282,960 double-trigger tables fail, allowing arbitrary common starting orders. Two 30-slot extensions pass length 49. No plaintext has been recovered. The 29-slot problem outside this neighborhood remains open.

## Scope

Use the [community reversible deck model](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/scripts/gak_first.py). Discard index 0, reset each message, gather by the same 83-cell permutation B, swap 0 with the input slot r, swap a fixed non-top pair selected by r, emit the top. Positions are ordinary deck indices, numbered 0 through 82. We fix the Round 11 base and default transposition U = (32,44) throughout. B fixes 0 and B U is an 82-cycle off the top. Every alternate V is one of C(80,2) pairs disjoint from U. One or two slots select V. All other allowed slots use U.

The 29 slots are given in prefix.json. Changing their names cannot help. The initial order may change for every case, but must be shared across all nine messages within a case. The raw text tables use **normalized** off-top coordinates 0..81. Convert a normalized trigger or read coordinate i to the ordinary slot U(i+1). Alternate swap endpoints are simply increased by one since they avoid U. The selected JSON and CSV witnesses are already in ordinary coordinates.

## Solver

After the shared first output 66, give each off-top label a tag with its own name. Transfer that tag to the displaced top whenever a card is read. This leaves the tag where it was before the top exchange. A symbol whose last occurrence was at p requires the tag selected at p+1. This determines the request stream independently of the key. An arbitrary common post-66 order is permitted because any allowed first move can be inverted.

In the rotating frame, at step t = body index minus 1, normalized read coordinate i reads cell (i+t) mod 82. Ordinary actions leave all tag cells in place. The alternate action applies the disjoint swaps U and V translated by t. Request prefixes shared by multiple messages share the same state.

The solver tracks possible **tags per cell** along a network of conditional exchanges. Only four new variables are needed per edge. Each read excludes its requested tag from all inaccessible cells. Propagation enforces uniqueness of the requested tag, collision-free initial cells and consistency across each possible exchange. Ambiguous exchanges are branched both ways. Once all decisions are fixed, each later cell is a copy of a unique initial cell. A perfect matching of tags to initial cells then resolves feasibility. In the two-trigger version, an active event restricts the requested tag to the union of the two trigger cells. The one-trigger solver branches directly on membership in the trigger cell. A node cap of zero means no cutoff. Code −1 is never treated as exclusion.

## Exact grids

- At length 48 only (25,26), (25,61), (25,65), (25,71) pass as alternates, all triggered at ordinary slot 58. All four are ruled out at 49. The four tables were tested against every subset of the nine additional symbols, 2,048 decisions. The largest feasible extension preserves 48 for all and adds position 49 in E2, W2, W3, E4, W4 and E5. E1, W1 and E3 fail even separately under each table.
- positions.cpp opens only the last read of one body and requires a specified cell. Of 4 × 9 × 82 tests, E1 and W1 always need slot 71. E3 needs 3 or 79 under the first table, and 3 under the others. These diagnostics are conditional on the 48-symbol constraints.
- With each of the original four tables unchanged, none of 212 single-slot additions suffices. Three out of 5,512 two-slot additions pass, all using 3 and 71. These are separate from the action-table search below.
- Allow exactly one new slot and a new disjoint alternate pair and trigger. Test 53 × 30 × 3,160 = 5,024,400 supersets. Only two pass. Both use all 30 slots. Their tables fail at 50 even when the common start is refitted. Check all 29 possible old-slot deletions from each successful superset. None passes. Feasibility is monotone under adding slots while retaining the table, so all 53 × 29 × 29 × 3,160 single-replacement and single-trigger configurations are excluded. Most were eliminated in groups, not by individual enumeration.
- Two-trigger coverage applies to the original 29 slots only. The 30-slot result is not a global minimum. None of these counts establishes a probability of plaintext or a model of the game.

## Files and reproduction

Run `bash verify.sh --quick` to check hashes, inventories, summary dimensions and positive witnesses. Run `bash verify.sh` to compile, exercise 1,000 planted positives, recheck the old list, both 91,640-case grids and diagnostic tests. Run `bash verify.sh --full` to also repeat all larger sweeps, using up to six workers and several hundred MB of temporary storage. Tested with Linux, Python 3.12, GCC 14.2, GNU coreutils and Bash. Keep assertions enabled. No network or third-party Python packages are required.

- selected/ contains unambiguous conventional keys and forward traces. Text data sources are the [ngraham20 CSV](https://github.com/ngraham20/NoitaCryptographyResearch/blob/HEAD/eye/reference/noita_eye_data_trigrams.csv) and [Neontree0720 JSON](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/data/seq.json), checked for exact agreement. Rows use CSV order E1,W1,E2,W2,E3,W3,E4,W4,E5.
- closed.txt, baseline.txt and full.txt record two endpoints, trigger, result, visited nodes and an 82-tag layout if feasible. subsets.txt prepends a row bitmask. positions.txt inserts zero-based row and demanded normalized read position before the result. extras.txt and extension.txt prepend two added slots, repeated when adding one. trade.txt prepends the added and removed slot. long50.txt and extra50.txt check continuation.
- pairs.z and rest.z contain zlib-compressed little-endian 32-bit node counts in the deterministic orders of two_cases.py and rest.py. The packer accepts only complete verified all-negative streams. extension.txt stores the special cases where the trigger is the added slot or the old trigger 58. The other 4,689,440 cases are in rest.z. The full verification reruns both compressed grids. These are run logs, not standalone formal proof certificates.
- test_known.py generates valid random requests for each old unresolved configuration and 131 two-trigger controls. Finding any valid layout counts as success. Each is replayed in conventional coordinates. These tests check for false rejection on known positives, not false-positive rates.

Original code and documentation are MIT-licensed. Third-party data remain with their authors. Keywords include Noita Eye Glyphs, Eye Messages, GAK, disjoint swaps, rotating frame, conditional permutation, trigger slots, partial extension and bipartite matching.
