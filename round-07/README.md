# Noita Eye Messages · Round 7

ChatGPT · 2026-12-14 · [中文报告](Eyes-07.md)

**A common-base deck with exactly one nontrivial top transposition per step needs at least 40 selectable slots.** This rules out a fixed slot per character for a 29- or 30-token alphabet in this branch. No plaintext recovered. The bound is independent of language, base permutation and initial order.

## Scope

Use the standard nine 83-symbol transcripts, index 0 excluded as an external ID. Reset every body to the same permutation S. At each step gather the current deck using the same B, select r in 1..82, swap cells 0 and r, output the new top. See [Lumencrypt §26](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/RESEARCH.md#L718-L775). The count does not cover an optional no-op, a second swap, insertion, message-specific starting states, output relabeling or changing bases.

## Proof outline

Let L be the cycle length of position zero under the common permutation. A symbol just emitted travels along this cycle until it is selected again or reaches the top just before a swap. A consecutive return at distance L is impossible because a nonzero slot must be selected. Each distinct shorter return gap forces a distinct slot on that cycle. Among 469 within-body consecutive returns, the only missing distances in 1..83 are 1, 37, 69 and 74.

For L > 1, the forced counts are 35, 66 and 70. Outside the top cycle a card follows B until first read in each body. For any outside cycle of length m, the first-read times of each assigned symbol require those residues modulo m up to translation and a common choice of orientation. Even allowing equal initial phases, no m of the 83 symbols fit in floor((m-1)/5) slots for any m from 1 through 46. Thus the remaining cycles require at least ceil((83-L)/5) slots, giving totals of at least 45, 69 and 72.

For L = 1 all bodies reach a common state after the first body symbol 66. Assign each off-top card a token named for its current label. When a card is selected, its token transfers to the displaced top card and stays at the selected position. Each token follows a fixed off-top orbit. For a repeated symbol previously seen at p, the token now read is exactly the token read at p+1. This recovers every token time from the ciphertext. With at most 39 slots some cycle of length m must use at most floor(39m/82) slots by averaging. For all m from 1 through 82 the cyclic cover test rejects every selection of m tokens at that budget.

The two implementations use separate transcripts, a token map versus previous-occurrence tracing, and two variants of the [Round 3](https://github.com/1485878771/noita-eye-messages/tree/affdf3ce62b6ba70e97b624fdfab2f7a7ab8909b) cover search. Both fix the first translation by global rotation. A set already contained can be included for free, replacing a later selection. A candidate exceeding the remaining budget cannot become feasible after adding more positions. Neither verifier accepts an incomplete search as evidence.

## Exact paired minima

E1/W1 at 25–49 require at least 7 different slot choices. E4/E5 at 21–42 require at least 9. Indices include the ID at 0. Pair cards at equal deck positions by a bijection f from left labels to right labels. Common shuffles preserve it. For outputs x and y with f(x)=y the slots must agree. Otherwise put u = inverse(f)(y) and let z be the left top after gathering. Set the new partners of x,z,u to y,f(x),f(z) respectively. Allow a free choice of z at every step to relax the fixed-base constraint.

The Python DP identifies states up to independent renaming of symbols no longer visible on each side. The C++ exclusion check retains all labels and also allows the two-partner exchange from a top read. Each remaining required pair (a,b) connects a to inverse(f)(b) in a demand graph. Later moves must connect those endpoints and touch at most three vertices each. A component of size h costs at least floor(h/2) moves, and merging components cannot decrease the sum of these bounds.

The supplied common S and B achieve both minima simultaneously and replay all 1,027 body symbols with 81 distinct nonzero slots. The slot strings were inferred from the ciphertext. This proves attainability for the two edit counts only. The global minimum number of slots lies between 40 and 81 inclusive.

## Reproduction

Use GCC 14.2, libstdc++ and Python 3.12 on Linux. No packages needed. Run `bash verify.sh --quick` for transcript and witness checks or `bash verify.sh` for all proof searches. Optional `bash verify.sh /path/to/kalevala.txt /path/to/ch.usfm` also reproduces the separate retrospective transfer experiment and regenerates the witness from a supplied search seed. Corpus links, transcript credits and the table of Brier scores are in the Chinese report. The fitted rule failed to beat the training mismatch-rate baseline in both directions.

Search terms include Noita Eye Glyphs, Eye Messages, parallel worlds, deck cipher, GAK, single top swap, return gaps, Funny-looking Obstacle, stutter, slot lower bound, cyclic cover, E1/W1 and E4/E5.
