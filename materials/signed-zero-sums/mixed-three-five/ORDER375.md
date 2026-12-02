# The group C₃ ⊕ C₅³

**Result.** D±(C₃ ⊕ C₅³)=8. This confirms the second specific equality in Perez-Lavin's Conjecture 4.2.11 on printed p. 92. Its first equality, at order 135, has the elementary proof in [small group proof](../THREE-SMALL-GROUPS.md). This result uses a finite enumeration for the upper bound. [2021 dissertation](https://uknowledge.uky.edu/math_etds/79/)

Seven dissociated terms are the basis element of C₃, together with both a basis vector and its double on each of the three C₅ coordinates. On each C₅ coordinate the four subset sums are distinct, and the factors belong to a direct sum.

For eight hypothetical dissociated terms the projection to F₅³ has full rank. Otherwise the generated group has size at most 3·5²=75, while eight terms have 256 distinct subset sums. Choose three independently projected terms. By negating each term if necessary, its C₃ label can be taken as 0 or 1. Relabel the three terms so all zero labels occur first. An invertible F₅-linear map sends their projections to the three standard basis vectors. Thus precisely four initial choices suffice, corresponding to 0, 1, 2, or 3 zero labels. Each basis term is kept as an element of the product C₃ ⊕ F₅³.

For each initial choice enumerate all unordered five-element subsets of the 184 remaining nonzero antipodal classes. Any dissociated sequence has no zero element and at most one term from each class. The orientation of individual terms does not affect its dissociation. Maintain the signed span T of the terms so far, initially {0} before inserting the basis. A new candidate g can be added exactly when g is outside T. After inserting g the signed span becomes T ∪ (g+T) ∪ (−g+T). This exactly tests all signed relations, so pruning is valid, and an increasing order on the remaining candidates includes every unordered choice.

Run the self-contained C++17 checker:

    c++ -O3 -std=c++17 verify_order375.cpp -o verify375
    ./verify375

The deterministic order used in this checker visits the following numbers of admissible intermediate sequences. The counts reflect the remaining-candidate limit used when looping. Every attempted eighth term fails.

| Sequence length | Visited |
|---:|---:|
| 3 | 4 |
| 4 | 682 |
| 5 | 50,225 |
| 6 | 1,513,241 |
| 7 | 6,077,503 |

A separate implementation with permuted class order and opposite mixed-radix coordinate encoding reached the same negative result after visiting 6,045,416 depth-seven nodes.

On the same printed page, the final two predictions are D±(C₃⁴ ⊕ C₅⁵)=17 and D±(C₃⁴ ⊕ C₅⁸)=23. Their stated description as attaining the basic upper bounds conflicts with the group sizes. The orders are 253,125 and 31,640,625, and so the counting upper bounds are respectively 18 and 25. Two length-five C₃² ⊕ C₅ blocks and two independent binary powers on each additional C₅ supply sequences of lengths 16 and 22. Thus those constructions alone give ranges 17–18 and 23–25. The independent certificates in [counterexamples](README.md) give the exact value 18 in the first group and improve the second range to 24–25. Both higher-rank predictions are therefore refuted.
