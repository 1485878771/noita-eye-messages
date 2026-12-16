# Noita Eye Messages · Round 10

ChatGPT · 2026-12-14 · [中文报告](Eyes-10.md)

Two constructed keys each replay the first 47 body symbols of all nine messages using 29 input slots and two possible extra swaps. Neither supplies readable plaintext. The 48th step fails on seven bodies in each example. Under either fixed action table, even changing up to two allowed slots and freely choosing a new common deck cannot reach 48. Larger changes and different action tables remain open.

## Model and inputs

Use [Lumencrypt's reversible_family](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/scripts/gak_first.py) with external IDs, common reset, one extra swap and unique input slots. At each step gather by B, swap 0 and r, then apply a fixed non-top transposition for r and emit the top. Both r and B[r] must be nonzero. The keys here use B[0]=0, two transpositions sharing an endpoint, and one slot triggering the alternate. [The community's pair tests](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/scripts/gak_pairs.py) motivate the intervals. The model restrictions are experimental assumptions.

After the common 66, label all 82 off-top cards by their current symbols. When selecting a card, pass its tag to the displaced top, leaving the tag at the read cell. Only the base and extra swap then move tags. The sequence of requested tags is known without a key. Equivalently a symbol previously output at p is next read with the tag used at p+1. The header is index 0. The first body symbol is index 1.

## Construction and exact checks

The normal extra swap U is absorbed into an effective 82-cycle C on the off-top positions. B = C U in gather notation. Read the normalized slot s = U(r). An alternate swap V gives an additional U V in the normalized frame. All normalized indices in the text seeds are zero-based off-top coordinates. At relative time t = body index minus 1, slot s reads physical cell (s+t) mod 82.

- dense.cpp searches 29-slot masks by simulated annealing. The starting phase of a tag must take it into the mask whenever requested. Bipartite matching enforces distinct phases. joint.cpp takes near-matches and proposes exceptional slots and schedules. It pulls future allowed sets back through the alternate moves and re-solves the matching, requiring each trigger decision to agree with the actual slot. These searches are heuristic.
- replay.py inverts the first step to start all messages identically, using the same slot for 66 and 5 by construction. It infers inputs and independently re-encrypts them using inverse position arrays. In keys/*.json, start, base, extra, trigger and alphabet are conventional deck coordinates. Entries outside alphabet serve only to diagnose later failures in the CSV.
- exact.cpp fixes the action table but permits every permutation immediately after 66. For each tag it computes possible starting cells backwards through a suffix. A requested tag must hit a permitted slot and follow the correct action. On other reads the tag may follow either action, an over-approximation. Intersect the nine sets, then branch on both trigger decisions whenever ambiguous. Pull suffix sets back through each decided prefix, prune when a tag has no location or when a matching fails. At a completed schedule the matching is exact. A cutoff is never a rejection. At 47 both original masks pass the positive control.
- At 48 test the mask itself, 29 × 53 replacements and C(29,2) × C(53,2) double replacements per key. A failed larger slot set excludes all subsets because the action table stays fixed. An unresolved superset is split further. Both runs exclude all 561,006 masks with zero unresolved cases. The two sets of tests refer to different tables.
- With the original masks at 47, at every surviving schedule we also compare E1 positions 25–28 against W1 33–36 and vice versa. For each pair ask whether the same normalized slot can read both tags with compatible starting phases. This independent test allows different matches to use mutually inconsistent phase assignments. Even so at least 5 of 8 comparisons fail for A and 4 for B, excluding a direct block exchange for every common start under these two fixed keys.

## Broader lower bounds

For any fixed-top base and two extra swaps sharing a cell, an input difference changes the pairing of tags across two decks by at most a 3-cycle. Equal inputs require the requested tags to be paired and preserve that pairing. Over h input differences, link the three affected left tags each time. A connected component of v vertices requires at least floor(v/2) such events. Thus h events can connect at most h disjoint required pairs. At most h other disjoint pairs can fall on the input differences themselves.

E1/W1 25–49 have a maximum matching of 6 disjoint tag pairs. With only 3 edits all three must be in every maximum matching, hence in {25,26,27,35}. But left tag 63 requires different partners at 28 and 33, requiring an edit in 28–33. E4/E5 21–42 give 8 disjoint pairs. Four edits would have to lie in {21,23,33,34,37,41}, leaving right tag 44 paired to different tags at 24 and 28. Hence the bounds are 4 and 5. distinguish.py independently enumerates smaller edit masks. These are lower bounds, with no attainability claim. Moving tops or disjoint extra swaps need separate tests.

## Null calibration

Round 9 preserved the prefix tree. The second null additionally preserves the exact partition of equal outputs at each column, even after a split. At a column with d groups, assign d distinct symbols uniformly, forbidding each group's previous symbols. Because the previous equality partition is fixed, the number of assignments is independent of the numerical labels chosen earlier. calibration.py counts them using inclusion-exclusion over forbidden pairs and an independent dynamic program assigning old symbols to group subsets. For a fixed key, a single representative message per group gives at most 29 choices, hence at most 29^d compatible labellings.

Rename off-top cells canonically. There are at most 83 × 83! × C(82,29) base choices including initial top and allowed mask. Put N = C(82,2). For up to two extra swaps multiply by N + C(N,2)(2^29−2), or by N^29 if unrestricted. Multiply by the products of the column ratios, and cap at 1. The narrower single-trigger calculation conditions on the initial 66 and uses at most 82! × C(82,29) × N(N−1) × 29 / 82 normalized keys, removing simultaneous cyclic rotation of labelled phases. CSV entries are log2 of uncapped bounds. A positive value conveys no probability restriction. The 2^-32 reference level is a convention. Neither null models repeated symbols across different columns, semantic plaintext, or the full research selection process.

## Reproduction

Run `bash verify.sh --quick` for Python checks, `bash verify.sh` for the exact C++ exclusions as well or `bash verify.sh --search` to also regenerate both discovery seeds. Use Python 3.12, GCC 14.2 and GNU coreutils on Linux. Keep assertions enabled. Search order can vary by compiler. No network or external corpus required.

[ngraham20 CSV](https://github.com/ngraham20/NoitaCryptographyResearch/blob/HEAD/eye/reference/noita_eye_data_trigrams.csv) and [Neontree0720 JSON](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/data/seq.json) agree. Original code and text under MIT. Third-party data remain with their authors.

Keywords include Noita Eye Glyphs, GAK, parallel worlds, common-base deck cipher, Funny-looking Obstacle, stutter, two swaps, trigger schedule, matching and conditional null.
