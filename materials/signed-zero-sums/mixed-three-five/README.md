# The four predictions in Perez-Lavin’s Conjecture 4.2.11

Let D±(G) denote the least length forcing a nonempty signed zero-sum subsequence. A sequence is dissociated when all its subset sums are distinct. Its length is then a lower bound for D±(G)−1, and counting gives D±(G)≤⌊log₂|G|⌋+1.

| Group | Predicted D± | Proven D± | Evidence |
|---|---:|---:|---|
| C₃³ ⊕ C₅ | 7 | 7 | Six-term construction and elementary fibre bound, [small group proof](../THREE-SMALL-GROUPS.md) |
| C₃ ⊕ C₅³ | 8 | 8 | Seven-term construction and exact finite upper-bound enumeration, [order-375 proof](ORDER375.md) |
| C₃⁴ ⊕ C₅⁵ | 17 | **18** | Seventeen-term construction and order bound |
| C₃⁴ ⊕ C₅⁸ | 23 | **24 or 25** | Two distinct constructions of 23 terms and order bound |

The conjecture appears on printed p. 92 (PDF p. 103). Its description of the last two predictions as attaining the basic upper bound conflicts with the group orders 253,125 and 31,640,625, which give upper bounds 18 and 25. [Perez-Lavin, The Plus-Minus Davenport Constant of Finite Abelian Groups, Conjecture 4.2.11](https://uknowledge.uky.edu/math_etds/79/)

## Compact certificates for the two counterexamples

Let A=C₃ ⊕ C₅⁴, B=C₃³ ⊕ C₅³ and C=C₃⁴ ⊕ C₅⁴. The raw coordinates are in [the coordinate file](rank-blocks.json), in the field order specified in these direct sums. They give sequences of lengths 10, 11 and 15 in A, B and C, with 1,024, 2,048 and 32,768 distinct subset sums. In an additional C₅ use 1 and 2, giving four distinct subset sums. The cardinality bound shows D±(A)=11, D±(B)=12 and D±(C)=16.

A direct sum of dissociated sequences in disjoint factors is dissociated, since its subset-sum set is the Cartesian product of the component subset-sum sets. The C sequence together with a single extra C₅ pair gives 17 dissociated terms in C₃⁴ ⊕ C₅⁵. The product has 131,072 distinct subset sums, while the group order is less than 2¹⁸. Hence D±=18.

For C₃⁴ ⊕ C₅⁸, the A and B sequences plus one C₅ pair give 23 terms. Alternatively use the C sequence and four independent C₅ pairs. Each construction gives exactly 8,388,608 distinct subset sums, establishing D±≥24. The order bound gives D±≤25. More generally the C sequence and extra pairs give D±(C₃⁴ ⊕ C₅ˢ)≥2s+8 for every s≥4.

Run `python3 verify_rank_blocks.py` to independently enumerate every binary selection in each of the three blocks and the C₅ pair, and verify the three direct-sum identities. The script uses the Python standard library. The files [order-375 proof](ORDER375.md) and verify_order375.cpp give the normalization argument and full deterministic upper-bound check for the second row.

A second checker embeds every block in the full group, splits the resulting 17 or 23 columns in half, and computes the complete signed-sum set of each half. It verifies that the halves share only zero and that neither half has an internal nonempty signed zero sum. Run `python3 verify_signed.py`. These results have no external peer review or established publication priority.

[Remaining case and its connection to the Shannon capacity of the 15-cycle](REMAINING.md)
