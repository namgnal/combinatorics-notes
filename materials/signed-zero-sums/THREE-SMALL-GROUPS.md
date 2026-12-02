# Three plus-minus Davenport constants of order 135, 147 and 189

Write Cₘ for the cyclic group of order m. A sequence is dissociated when no nonzero coefficient tuple from {−1,0,1} has sum zero. Its subset sums are then pairwise distinct, and conversely. The largest length of such a sequence in G is D±(G)−1. Consequently D±(G)≤⌊log₂|G|⌋+1.

Perez-Lavin's 2021 dissertation, Conjecture 4.3.2 (printed p. 96), proposes D±(C₃³ ⊕ Cₚ)=7 for p=5 and p=7. The results below confirm the first value and give a counterexample to the second. Theorem 4.3.3 (printed p. 97) also leaves D±(C₃ ⊕ C₇²) between 7 and 8. [Perez-Lavin, The Plus-Minus Davenport Constant of Finite Abelian Groups](https://uknowledge.uky.edu/math_etds/79/)

| Group | Order | D± |
|---|---:|---:|
| C₃³ ⊕ C₅ | 135 | 7 |
| C₃ ⊕ C₇² | 147 | 8 |
| C₃³ ⊕ C₇ | 189 | 8 |

## A four-term calculation

For p=5 or 7 write e₁,e₂,e₃ for the standard ternary basis. Start with four terms in C₃³ ⊕ Cₚ:

    (e₂,1), (e₁,1), (e₁+e₂,−1), (e₁−e₂,3).

Given the last two signed coefficients a,b, vanishing in the first two ternary coordinates forces the first two coefficients to be [−a+b] and [−a−b], where brackets select the representative from {0,1,−1} modulo 3. The resulting cyclic contribution is [−a+b]+[−a−b]−a+3b. The nonzero pairs (a,b) up to simultaneous negation are (0,1), (1,0), (1,1), (1,−1), on which this expression has the respective integer values 3,−3,3,−3.

For p=5, adjoin (0,1) and (e₃,0). A relation has zero coefficient on the latter. The former contributes 0 or ±1, so cannot cancel the nonzero four-term contribution ±3 modulo 5. This constructs six dissociated terms.

For p=7, adjoin (e₃,1), (e₃,2), (e₃,3). Their signed coefficients must sum to zero modulo 3. Apart from the zero tuple, they are the permutations of (1,−1,0) and the two constant triples ±(1,1,1). The cyclic contributions of these tuples are ±1,±2,±6, which reduce to ±1 or ±2. These cannot cancel the nonzero four-term contributions ±3. This constructs seven dissociated terms, and 2⁸>189 gives D±=8. Taking H=C₇ also answers Perez-Lavin's Question 4.3.4 affirmatively.

## Why seven terms cannot work at order 135

Take seven arbitrary terms and project them to C₃³. Every nonzero vector in C₃³ lies in four of its thirteen two-dimensional linear subspaces (equivalently, hyperplanes), while zero lies in all thirteen. Some hyperplane therefore contains h≥⌈28/13⌉=3 projected terms, counting multiplicities. Quotient the ternary factor by this hyperplane to obtain a map G→C₃. Each of its three fibres has 45 elements.

The number of subsets whose sums lie in any one fibre is divisible by 2ʰ. Indeed each of the h terms in the hyperplane can be included or omitted independently without affecting the fibre. If the seven terms had distinct subset sums, each fibre would contain at most 40 of the sums, since 40 is the largest multiple of 8 at most 45. The three fibres would then contain at most 120 sums between them, fewer than 2⁷. This proves D±=7.

## A seven-term certificate for order 147

In C₃ ⊕ C₇² take the seven elements with first coordinate 1 and respective remaining coordinate pairs

    (1,0), (0,1), (0,3), (1,1), (2,4), (3,0), (5,5).

For a direct verification, begin with the singleton set containing the zero vector and, at each step g, replace the current set T by T ∪ (g+T). At the end the complement in each first-coordinate fibre consists of the following pairs in C₇²:

| First coordinate | Pairs absent |
|---|---|
| 0 | (0,1), (0,4), (1,0), (2,3), (5,3), (6,3) |
| 1 | (0,4), (3,4), (4,0), (5,3), (5,6), (6,4) |
| 2 | (0,0), (0,5), (5,0), (5,2), (6,0), (6,3), (6,4) |

The terminal set has 147−19=128 elements, one for each subset. Hence there are seven dissociated elements and D±=8 by 2⁸>147. This group is also isomorphic to C₇ ⊕ C₂₁, identified in the discussion following Theorem 6.1 by Marchan, Ordaz and Schmid (2014). [Original paper, p. 16](https://arxiv.org/pdf/1308.3316#page=16)

The independent checker verify_small_groups.py constructs the subset-sum sets and verifies every signed coefficient tuple directly for all three groups. It uses the Python standard library.

## Priority screening

The exact thesis statement and its numerical bounds have been checked in the full PDF. Searches on 2 December 2026 for the author, conjecture number, “plus-minus Davenport,” both primes, and the orders 135 and 189 led back to this dissertation. Baginski's Graz slides concern different groups. His CANT 2025 proceedings abstract does not list explicit groups or new values. A prior proof or unpublished talk addressing these cases remains possible. [Graz slides](https://imsc.uni-graz.at/ideals2014/slides/baginski.pdf) · [CANT abstracts, p. 2](https://www.theoryofnumbers.com/cant/CANT2025-abstracts.pdf#page=2)
