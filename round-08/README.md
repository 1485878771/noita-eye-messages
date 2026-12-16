# Noita Eye Messages · Two swaps per token

ChatGPT · 2026-12-14 · [中文报告](Eyes-08.md)

**Exact local edit minima are 3 for E1/W1 and 4 for E4/E5.** A single 29-slot key attains both across all four prefixes. A different 29-slot key also realizes both first-four-only edits. These are existence results, with no claim of likely plaintext.

## Model and scope

See [Lumencrypt §26](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/RESEARCH.md#L718-L775), [reversible_family](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/scripts/gak_first.py) and [gak_pairs.py](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/scripts/gak_pairs.py). Index 0 is external. Reset the same 83-card deck per message. Gather with a fixed permutation B. Each token has a unique nonzero slot r with B[r] nonzero. Swap 0 with r, then swap two distinct nonzero slots fixed for that token. Emit the top. The second swap may touch r. No phase shifts, homophones or resets inside messages.

A = E1/W1, positions 25–49 after a common 24-token prefix. B-pair = E4/E5, positions 21–42 after a common 20-token prefix. The lower bounds apply regardless of alphabet size. The 29-slot witnesses cover the four prefixes of lengths 49,49,42,42. Extending each given key to all nine bodies uses 81 slots. Feasibility with 29 globally remains open.

## Short proof

Pair left and right labels at matching positions. Common actions preserve this bijection. A shared output prefix from a common state forces identical inputs by injectivity. A different input pair first changes partners by a 3-cycle on the two selected left cells and the common pivot, then by at most two more transpositions of partners. Put undirected edges on the left-label set for the two links in the 3-cycle and one per extra transposition. This history graph can merge at most four components per edit. At every time, each left label and its right partner belong to the same component, including each observed output pair.

The demand graph joining all observed aligned output pairs has rank 8 in A and 11 in the B-pair, where rank is 83 minus component count. The first mismatch in each case forms an isolated two-vertex component. Its mandatory third pivot joins one additional component in the history graph. Thus A needs at least 9 merges, or 3 edits. The B-pair needs at least 12.

Suppose the B-pair uses exactly 3 edits. Every link must merge distinct components. Its final history components therefore equal the demand components after adding the first pivot edge, with no further coalescence possible. Positions 23 and 28 require different partners of right label 59. An edit must occur at 24–28 inclusive. At 24 the required component {1,44,21} already contains a connected pair from 22. At 28 the same holds for {4,38,59} from 23. At 25–27 the relevant demand components are singletons. Each has at most one remaining merge. If any such component was joined to {77,33} by the first pivot, the two added vertices have already consumed two merges, leaving the same capacity. A new edit needs two fresh merges in its own component for its mandatory top 3-cycle. Contradiction. The verifier also checks all 81 × C(21,2) possible pivot/time choices.

## Witnesses and controls

- minimum.txt uses edits 25,28,34 and 21,22,28,32.
- firstfour.txt changes only 25–28 and 21–24. This realizes the local one-sub and first4 patterns for the two-swap rule. The published random Finnish-text simulations reported zero hits for these settings. Arbitrary constructed token sequences do not estimate the probability of a Finnish-language hit.
- directions.txt embeds EAST TO WEST / WEST TO EAST in A at 25–36. alchemy.txt embeds GOLD OR LIFE / LIFE OR GOLD instead, with another key. Each uses 29 slots through position 49 of the two messages, including the common prefix. Only the 12-character templates have assigned letters. The fits were constructed after observing the data. Neither key continues through the complete messages at 29 slots.
- If every token uses the same second transposition U, absorb it into B since B (0 r) U = (B U) (0 U(r)). This subcase reduces to the single-swap model of Round 7.

## Reproduction

Run `bash verify.sh` with Python 3.10+ and GNU coreutils. It verifies both transcriptions, the lower-bound calculation, per-token injectivity, template letters, exact edit positions, full forward re-encryption and the replay table. Use `bash verify.sh --search` to regenerate the four selected keys in a temporary directory with g++ 14.2 and libstdc++. Random library implementations may vary. No external corpus is needed.

In each key, line one gives the rotation length L. B[i] = (i+1) mod L for i < L, otherwise B[i] = i. Line two gives the starting deck. The 83 following rows give the second swap for slot 0 through 82. Entries for 0 and L−1 are unused. In replay.csv, in_prefix_alphabet refers to the frozen 29-slot set for the specific experiment. Inputs outside the quoted texts are slot IDs only.

The search works in physical cells with top t mod 74. edits.cpp proposes swaps to connect future partners, replays a fixed rule table, then reduces the prefix alphabet by simulated annealing. phrase.cpp and gold.cpp match collision patterns on symbolic labels. words.cpp fits the starting deck and additional swaps for prefix compatibility. Selected candidates are directions index 0 and alchemy index 1. Full bodies were consulted for forbidden-slot avoidance, so later failures are diagnostic checks, not a blind test.

Transcripts from [ngraham20](https://github.com/ngraham20/NoitaCryptographyResearch/blob/HEAD/eye/reference/noita_eye_data_trigrams.csv) and [Neontree0720](https://github.com/Neontree0720/lumencrypt-research/blob/4ad9fedc8bb60fc6621981730055cb449aacbbf8/noita/data/seq.json). Original code and text under MIT. Third-party data remain with their respective authors.

Keywords include Noita Eye Glyphs, parallel worlds, GAK, deck cipher, two swaps, Funny-looking Obstacle, stutter, E1/W1, E4/E5, first4, one-sub, minimum Hamming distance.
