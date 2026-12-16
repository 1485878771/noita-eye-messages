# Noita Eye Messages · Round 9

ChatGPT · 2026-12-14 · [中文报告](Eyes-09.md)

**Nine simultaneous 46-symbol prefixes fit one 29-slot key. All 1,027 body symbols fit a different 59-slot key.** No plaintext recovered. The existence of a global 29-slot key is open.

## Definitions

Use [Lumencrypt's reversible_family](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/scripts/gak_first.py) with one extra transposition. Ignore external message ID at 0. All messages reset to the same initial order. For each input, gather 83 labels by a common permutation B, swap cell 0 with r, then swap two distinct nonzero cells U(r) and emit the top. Each input has a unique nonzero r with B[r] nonzero. The second transposition is fixed per r and can touch r. “Two types” means at most two different unordered second transpositions in the whole key. “Cycle length” means the size of a single cycle of the original gather permutation B.

## Short-cycle exclusion for two types

The proof does not restrict the plaintext language. Call a cycle touched when it contains an endpoint of either extra swap. There are at most four touched cycles. Let R be their total size.

**Price certificates.** For an untouched cycle of length m outside the top cycle, each initial label must visit selectable slots at its first-read times in the nine bodies. Until first selected it follows the base permutation alone. Its time set modulo m translated by its initial phase must therefore lie in the cycle's local mask of selectable slots, orienting the cycle by the gather permutation. Every initial phase needs at least one candidate label. Take the union of those candidates and, if there are at least m of them, sum the m highest prices. The verifier checks this sum is at most the slot count times the integer unit for every admissible mask. This relaxation can overcount possibilities. Summing over untouched cycles gives a lower bound of ceil((total price − R × maximum price) / unit) slots outside the touched region when the top cycle is touched. The weights came from linear programming. Their validity is checked using integers only.

**Moving top, maximum cycle length 7.** If the top cycle were untouched, any consecutive return gap equal to its length would be impossible. The previously emitted card would return to the top immediately before a mandatory nonzero read. All distances 2–7 occur. Thus the top cycle is touched. For R ≤ 21 the first7 certificate already requires 30 untouched slots. For R = 22–28 there must be four touched cycles, each with one endpoint, forming two disjoint pairs. The pair outside the top pair needs at least one selectable slot since all labels appear. In the top pair both cycles have length at least R−21. For every gap g with 2 ≤ g < R−21 the previous output can cross at most once to the partner cycle before its next selection. It cannot reach the top or a second fork earlier. At each g the possible read cells are disjoint from those at all other such gaps, since each route advances one step per time and the unique fork is at a fixed distance. This forces max(0,R−23) slots in the top pair. The sums for R = 22 through 28 are 30,30,30,30,31,31,32. No 29-slot key passes.

**Fixed top.** After the shared first output 66, give each off-top label a token with its name. On selection, transfer its token to the displaced top label. This leaves the token at the selected cell until the extra swap. Tokens in untouched cycles follow B alone. The token time sets can be derived by direct transfer or by a recurrence using the previous occurrence. Both agree. All 82 tokens are used. At maximum length 10, token10 gives ≥35 slots if at most three cycles are touched. If four are touched, the untouched cycles need ≥28 and each of the two touched pairs needs a slot. At maximum length 12 and at most three touched cycles, token12 gives ≥30. In particular that last result applies if the two swaps share an endpoint. The limits are necessary conditions only.

**Fixed destination.** Write permutations as gather maps, composed right to left. For a nonzero fixed h distinct from each chosen r, (0 r)(r h) = (0 h)(0 r). The swap of the just-displaced card with h can be absorbed in the common base. This reduces to the single top-swap case from Round 7. Likewise a common second swap U satisfies (0 r)U = U(0 U(r)).

## Search and validation

The constructive search uses a fixed top. Begin with one common second swap U. Choose B such that B U rotates the other 82 cells. For a proposed set of slots and each token, intersect the admissible starting phases of all its reads. Use bipartite matching to require distinct phases. Simulated annealing modifies the mask. The first step is inverted from the common post-66 state. Then choose one slot to trigger a different second swap and re-evaluate. All four keys are independently replayed, including the baseline and changed version for each scope. The two alternate rules change 4 inferred prefix inputs and 10 full-length inputs respectively. No position-dependent exceptions are permitted.

In keys/*.json, start is the initial deck, base is B and extra[r] is the second transposition. The alphabet used for each claim is the union of the observed slots within that scope, recoverable from replay.csv. The prefix keys have additional entries to measure out-of-set failures. They need all 82 slots for full replay. The full keys require 59. The heuristic did not prove any of these sizes minimal.

## Counting control

Fix only the observed prefix tree on the nine message bodies. At each node choose distinct child labels uniformly without replacement, excluding the previous label except at the root. Edges are ordered by message identities. For outdegree d there are (82)ᵈ falling-factorial choices, or (83)ᵈ at the root. A fixed key on k slots admits at most (k)ᵈ input assignments there. Off-top position renaming makes the initial order canonical given the top label. Thus an upper bound on the key count is 83 × 83! × C(82,k) times the action-table count. With N = C(82,2) this is N^k for arbitrary second swaps, or N + C(N,2)(2^k−2) for at most two. Multiply by the ratio of the two tree counts and apply a union bound. For k=29, first crossing below 2^-32 occurs at common prefix lengths 55 and 77 for two and unrestricted types respectively. These are calibration points under this specific random-tree null. No confidence about actual game mechanics follows. The observed non-prefix repetitions and frequencies are not conditioned on.

## Reproduce

Run `bash verify.sh` with Python 3.10+, Bash and GNU coreutils. Run `bash verify.sh --search` to also regenerate the selected witnesses. Tested with Python 3.12 and GCC 14.2 on Linux. Compiler evaluation order and library RNG behavior can affect the heuristic path. No third-party Python packages are needed to check the certificates. Optional derive.py uses NumPy and SciPy to explore price vectors.

Data from [ngraham20](https://github.com/ngraham20/NoitaCryptographyResearch/blob/HEAD/eye/reference/noita_eye_data_trigrams.csv) and [Neontree0720](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/data/seq.json). Original code and text under the bundled MIT license. Third-party data remain with their respective authors.

Search terms include Noita Eye Glyphs, Eye Messages, parallel worlds, GAK, common-base deck cipher, two swaps, slot bound, cycle cover, first occurrences, token transfer, bipartite matching.
