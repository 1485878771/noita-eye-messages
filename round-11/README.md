# Noita Eye Messages · Round 11

ChatGPT · 2026-12-15 · [中文报告](Eyes-11.md)

**One 29-slot key fits nine simultaneous 48-symbol prefixes. Another reaches both local edit minima of 3 and 4 on four prefixes of lengths 49,49,42,42.** These are different constructed keys. No plaintext recovered. Twelve of sixteen trigger schedules are attainable for the E4/E5 first-four-only edit in the model below.

## Model and normalization

[Community implementation](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/scripts/gak_first.py) · [Pair experiments](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/scripts/gak_pairs.py).

Skip ID 0, reset all bodies to the same 83-card permutation. Gather with B, swap top cell 0 with a unique nonzero input slot r, then use one of two disjoint off-top transpositions U and V. Emit the top. Only one slot uses V. Here B fixes 0, and B U is an 82-cycle off the top. These are hypotheses to test.

After the shared first output 66, each off-top label gets a tag with its current name. Transfer the selected tag to the displaced top on every read. The tag stays at the read cell before the extra swap. A repeated output previously seen at p therefore uses the tag selected at p+1. This recovers all tag names directly. In gather notation B (0 r) U = (B U)(0 U(r)). The alternate move adds Q = U V, a pair of disjoint transpositions. Coordinates in the seed files are zero-based off-top cells. A normalized slot s reads physical cell s+t mod 82 at t = body index minus 1. On an alternate step both transpositions are translated by t. Initializing by inverting the common first step is possible for any post-66 arrangement. The search chose the same input for the first two symbols, without attaching a linguistic meaning.

## The two witnesses

- prefix.txt records scope, U endpoints, V endpoints and trigger in the normalized frame followed by the post-66 deck. replay.py converts this to ordinary coordinates in prefix.json and checks forward encryption. The diagnostic continuation in prefix.csv includes out-of-set reads after 48. Switching off V at the same initial state requires 35 slots through 48. This is a key-specific comparison.
- combine.cpp reuses 29 candidate masks in bank48.txt from the Round 10 near-matching search. For a proposed trigger schedule it first tests individual transpositions for improved matching, then combines disjoint choices and rechecks the complete problem. Pulling slot masks back through the alternate moves yields a bipartite graph between tags and starting cells. A perfect matching also has to respect every trigger decision. Candidate generation is heuristic.
- exact.cpp considers every common initial order for the fixed two-swap action table. It propagates necessary single-tag suffix conditions backwards, branches on the alternate schedule and prunes by perfect matching. Suffix over-approximations can only enlarge the domain. Complete schedules resolve exact matching. Larger masks that fail exclude their subsets. Limits on intermediate searches trigger subdivision. An unresolved terminal case is not a rejection. The 48 control is feasible. All 1 + 29×53 + C(29,2)×C(53,2) masks of radius at most two fail at 49.
- min.txt and patterns/y*.txt use headers containing a pair selector, search mode, and four endpoints. The trigger is normalized slot zero. pairfit.cpp solves phase equalities for fixed schedules and anneals the remaining positions. variants.cpp constrains the four E4/E5 activations. proof.py checks the resulting conventional per-input permutations. In min.json the scope list is in E1,W1,E4,E5 order.

## Why the local minima are exact

Join two tag names by an undirected edge for every aligned output pair after tag conversion. Graph rank means number of vertices minus number of connected components. Within a pair the initial tag mapping is identity. Common inputs preserve it. Each differing input can change the tag pairing by at most two transpositions. Include the links of those transpositions in a history graph on left tags. Every non-edit observation must lie in a connected component of that graph because the left and right requested tags are already paired. Add the observed edge itself for each edit. Thus k edits can explain demand rank at most 3k. The observed ranks 8 and 11 imply k ≥ 3 and k ≥ 4. min.txt realizes both at once on the four prefixes, changing only 25,26,28 in E1/W1 and 21–24 in E4/E5.

## Complete classification of the first-four schedule

For E4/E5 differing only at 21–24 within the tested interval 21–42, every edit must select different extra actions. Otherwise rank is at most 4 + 2×3 = 10. So each edit has one trigger side. With the common initial segment absorbed, let t = 0 at 21, and translate the trigger to coordinate zero. Later identical inputs require a fixed pairing with 13 distinct moved tags, including the chain 58 → 79 → 47. The union of the four shifted Q supports must have size at least 13. Size 16 gives only disjoint two-cycles and cannot support the chain.

The four impossible patterns have E4 triggering at 22 and E5 triggering at 24. Both need tag 44. Let Qᵢ be the translate by i. If E5 triggers at 23, comparing the two required initial locations after cancelling the first move gives Q₀(1) = Q₂(3) = Q₀(1)+2 modulo 82, impossible. Otherwise Q₀(1) = 3, so one transposition must be (1,3). Its translates touch 1 through 6. The other transposition can add at most eight cells. The E4 trigger at 23 reads tag 38 in this union, outside the 13 demanded tags. Therefore size 14 is necessary. At size 14 the other eight cells are completely separate. The only two nontrivial chains longer than two lie on the odd and even triples of 1 through 6. One contains tag 44 and the other tag 38, so neither can supply the required chain.

geometry.cpp checks all 3 × C(82,4) choices, using a canonical ordering for the two swaps. proof.py checks the reduced cases by explicit arrays and verifies witnesses for all remaining schedules. In the schedule strings, 4 means E4 triggers and 5 means E5 triggers. Each feasible schedule may use a different key. This classification depends on a single trigger and the effective 82-cycle.

## Reproduction

Run `bash verify.sh --quick` with Python 3.12 and coreutils. Run `bash verify.sh` for exact exclusions and geometry, or `bash verify.sh --search` to regenerate selected witnesses from the mask bank and seeds. Tested with GCC 14.2 and libstdc++ on Linux. Search order may vary by compiler. Keep assertions enabled.

[ngraham20 CSV](https://github.com/ngraham20/NoitaCryptographyResearch/blob/HEAD/eye/reference/noita_eye_data_trigrams.csv) and [Neontree0720 JSON](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/data/seq.json) agree. Original code and text under MIT. Third-party data remain with their authors.

Keywords include Noita Eye Glyphs, Eye Messages, parallel worlds, common-base deck, disjoint swaps, GAK, stutter, first4, E4/E5 and Funny-looking Obstacle.

### Separate action-table sweep

Hold the prefix mask and default swap fixed, vary the normalized trigger over its 29 slots and choose the other swap on two of the remaining 80 cells. The 91,640 cases overlap the fixed-table tests and should not be added to them. The first pass stops at 500 nodes per case. A second pass uses singleton propagation and 3,000 nodes on 2,835 open cases. 869 remain unresolved. Use `bash sweep.sh` to repeat the two stages, separately from the main checks. To resume the outstanding cases, pass the first three columns of unresolved.txt to sweep.cpp in mode 6 with a larger node cap. They are the two alternate endpoints and the trigger, in normalized coordinates. The fourth value −1 means incomplete.
