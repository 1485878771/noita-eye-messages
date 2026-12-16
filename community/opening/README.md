# Independent cross-check of the Noita Eye Message openings

14 December 2026 · Review copy · No plaintext claim

## Suggested discussion post

I reproduced [Chase Brower’s opening match](https://github.com/camelCase12/noita-brief/blob/185c84ae6d51f8bb8c3adc13ce443deba45f878a/OPENING_MATCH.md) with a separate C++ enumeration. The last nine cards match in E1, W1, E2, W2, E3, W3, E4, W4, E5 order. Even ignoring order, only state **234899046** survives all nine constraints in that exact shuffle family.

The [Noita_eyes search queue](https://github.com/lamia-zamia/Noita_eyes/blob/2604f75f02741516b4d25ab7cfbe38e0bff11aeb/noita_research_handoff/search_queue.json) lists an initial range of 1 through 1,000,000 for poro_round_legacy. The matching state lies outside that range. Its entire permutation agrees under exact integer rounding and the scalar legacy approximation for this state. This makes it a useful regression fixture.

Across 1,027 body symbols, the simple base-shuffle plus top-swap decoder requires **82 distinct slots** in all eight variants tested. Has anyone independently predicted body positions from this permutation with a different state update? A dated earlier report of this match would also help establish provenance.

## Reproduce

Run from this directory. No network access, extra Python packages, or GPU needed. The full check uses C++17 and a 64-bit integer type.

```sh
python3 replay.py
g++ -std=c++17 -O3 parity.cpp -o parity
./parity
```

Compare to replay.txt and full.txt. The C++ columns count locked positions from the right, surviving states with any ordering, and surviving states with the specified order. The program checks every nonzero state below 2^31−1. It only reconstructs the selected card at each step by tracing back through earlier swaps. A mismatch terminates the current candidate. All nine targets are distinct and swaps cannot select the same card twice.

The Python check compares two community transcriptions at all 1,036 positions. The header of each row is counted in the opening test only. On each body step the decoder reorders the current deck by a fixed permutation, then moves the target card to the top via a single swap. Its previous slot in that reordered deck is the required input class. This follows the [minimal GAK reduction](https://github.com/lamia-zamia/Noita_eyes/blob/2604f75f02741516b4d25ab7cfbe38e0bff11aeb/gak_attack.py) and [handoff](https://github.com/lamia-zamia/Noita_eyes/tree/2604f75f02741516b4d25ab7cfbe38e0bff11aeb/noita_research_handoff). Let P denote the opening permutation. The eight settings combine P or its inverse as the per-step permutation, identity or P as the starting deck, and either skipping or consuming the header. Consumed headers update state but are excluded from slot counts. Every message restarts independently. The script runs 50 synthetic round trips and re-encodes the observed data.

A separate test starts from P, pulls each requested card and reinserts it at fixed depth, preserving the order of the others. Both header conventions require at least 82 slots over all 83 depths. See the [previous fixed-reinsertion research](https://github.com/1485878771/noita-eye-messages).

These are exact counts for specified mechanisms. Neither round-trip consistency nor a match to known headers identifies the intended cipher. Many shuffle variants were considered in the original research. Uniqueness within this one rule does not determine the probability of a chance discovery across that larger search. The number is a PRNG state. No relationship to a playable world seed has been verified. Header-only use, a different alphabet, homophones, and additional state transitions remain possible.

## Inputs and credit

- [raw.csv](https://github.com/ngraham20/NoitaCryptographyResearch/blob/HEAD/eye/reference/noita_eye_data_trigrams.csv) from ngraham20. Git blob be416cbdbbb67979930a78492bac25fbe2903cab.
- [second.json](https://github.com/Neontree0720/lumencrypt-research/blob/HEAD/noita/data/seq.json) from Team Lumencrypt. Git blob 6d9c396c10540731e8aee2f4b7028843f0f33248.
- [Lymm's notes on message starts](https://github.com/Lymm37/eye-messages/wiki/Message-Starts) give community background. The opening hypothesis and its original verification belong to the linked researchers. The included scripts are new implementations written with AI assistance. The MIT license applies to these scripts and notes only. Third-party data retain their original rights.
