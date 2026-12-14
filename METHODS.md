# Noita Eye Cipher · Round 3 methods

[Overview](README.md) · [中文完整报告](REPORT.zh-CN.md) · [Keyword index](INDEX.md)

## Fixed permutation

Assume each message starts with the same arrangement and phase. Each plaintext symbol reads one fixed slot. Between reads, the same permutation moves all 83 labels, regardless of the letter or the slot read.

Every position belongs to a cycle. For label x, collect the body times T(x) where it appears in any of the nine messages. In a cycle of length m, its required slots are the residues of T(x) modulo m, translated by a single initial phase. For example, label 60 occurs at 19 distinct times and needs 17 distinct residues when m is 83.

**The 30-slot test.** If the deck used at most 30 slots, at least one cycle of length m would use at most floor(30m/83) slots. For each m from 1 to 83, choose any m labels and try to fit their translated residue sets into that budget. Even allowing labels to share initial phases, no cycle length passes. See [the deletion tests](round-03/robustness.txt).

**The stronger bound.** Each row of [jobs.txt](round-03/jobs.txt) after its first line contains m, k, q and N. The verifier excludes covering q labels from a pool of size N with k positions in a cycle of length m. For N = 83, take q = m. For N = 14, use the tracked labels listed on line one. This gives a lower bound B(m,r) when the cycle contains r tracked labels. Any failed q-label test also applies when r is greater than q.

The dynamic program sums the bounds over all partitions into cycles, allocating the 14 tracked labels once in total.

$$
D(n,t)=\min_{1\le m\le n,\;0\le r\le\min(m,t)}
\big[B(m,r)+D(n-m,t-r)\big].
$$

Use D(0,0) = 0 and mark D(0,t) infeasible for positive t. The computed lower bound D(83,14) is **42**. A minimizing partition need not correspond to a realizable cipher. [certify.cpp](round-03/certify.cpp) reads the CSV, while [recheck.py](round-03/recheck.py) calls a second search over the JSON transcription. Both use the same mathematical reduction.

Two separate robustness experiments target the weaker 30-slot result. All 36 double deletions exclude it. Three require the [exception calculation](round-03/exception.py), which limits how many unusually cheap cycles can be formed from distinct eligible labels. Independently, [header.py](round-03/header.py) replaces t by t + a × h, where h is the header. It tries each slope modulo each cycle length. Arbitrary starting arrangements and combinations of both changes remain outside these tests.

## Fixed reinsertion

Here the card read moves to index d and all other cards retain relative order. Immediately after the shared 66, give every other card a token. On a read, transfer the selected card's token to the old pivot. The token stays on its side of d and moves to the nearest position on that side.

For each repeated token, its distance to the pivot is one plus the count of distinct tokens on the same side used since its previous read. [rebuild.py](round-03/rebuild.py) regenerates 469 observations and 454 unique constraints. A slot at distance j on the left and one at distance j on the right count separately.

- A 30-slot layout must have at least eight cards on either side. The edge counts are available in [small.txt](round-03/small.txt) and [k7.txt](round-03/k7.txt).
- At least nine slots lie within distance ten, by four Z3 cases. At least four lie farther away, by checking 7,534 combinations with all near slots available. Hence the lower bound is **13**. The stronger near-position check has an [unknown branch](round-03/case15).
- With exactly four nonempty runs totaling 30 slots, mirror symmetry and mandatory endpoints leave 164,736,936 layout and depth combinations. The sieve excludes 161,482,198 through a sequence of necessary conditions. Reaching a search limit leaves a combination open.

## Resume the four-run search

Work on a copy of [round-03](round-03) so the archived outputs remain unchanged. Run these commands from the repository root.

```bash
mkdir -p build
cp -R round-03 build/round-03-resume
cd build/round-03-resume
python3 archive.py
python3 archive.py unpack
g++ -std=c++17 -O3 -march=native -fopenmp regroup.cpp -o regroup
./regroup 23 41 50 resume more < constraints.txt
```

Each row holds a, b, c, i, j, d. Starting at slot zero, the lengths of the four runs are a, b, c and 30 − a − b − c. The intervening gaps have lengths i, j and 53 − i − j. The zero-based reinsertion index is d. Files named `more23` through `more41` retain candidates that need additional checks. A complete solution must also account for first reads.

When reporting a candidate, include the slot set, pivot, initial deck, message reset convention and full replay. A readable fragment alone cannot validate the mechanism.
