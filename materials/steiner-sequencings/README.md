# No Steiner triple system on 21 points has a cyclically 7-good sequencing

A Steiner triple system is a set of triples on points in which each pair of points belongs to exactly one triple. A circular ordering is *cyclically ℓ-good* if no ℓ consecutive positions, including windows across the end of the ordering, contain a full triple.

Erskine and Griggs asked whether any system on 21 points admits a cyclically 7-good ordering. They checked the seven cyclic systems, six known 4-chromatic systems, and 1,000 randomly generated systems. **No such system exists.** Their published examples attain 6, so the maximum over all systems on 21 points is exactly 6. Their article also exhibits ordinary 7-good orders when windows do not wrap around. [Original question and order-six examples, §4, p. 438](https://ajc.maths.uq.edu.au/pdf/84/ajc_v84_p431.pdf#page=8)

## Proof

Place the positions on a 21-point circle. Give an edge the following weight according to its shorter circular distance $d$.

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Weight | −5 | −4 | −3 | −2 | −1 | 0 | 5 | 4 | 3 | 3 |

Call distances at most 6 short. A triple with three short edges cannot be used. Indeed if one clockwise gap between successive points is greater than half the circumference, the other two gaps together span at most six edges and its three points are contained in seven consecutive positions. Otherwise the three gaps are the shorter distances and would add to at most 18, although the circumference is 21.

Every allowed triple has nonnegative total weight.

- With two short distances $a,b$ and a long distance $c$, the two short edges weigh $a+b-12$. The long edge weighs at least $12-c$. The triangle inequality gives total weight at least $a+b-c\ge0$. If $c=10$ the long edge weighs 3, strictly greater than $12-c=2$.
- With at most one short edge, the total is at least $-5+3+3=1$.

There are exactly 21 pairs of each distance, so the sum of the weights over all pairs is $21(-5-4-3-2-1+0+5+4+3+3)=0$. A Steiner system would split all pairs into the edges of its triples. Every pair at distance 10 would lie in a triple of strictly positive weight. All other triples would contribute nonnegative weight. Their positive total contradicts the computed zero.

## Verification and scope

Run `python3 verify_21.py`. It computes window membership directly for all 1,330 possible triples, rechecks the weight argument, and tests the published 6-good example from its starter blocks. The upper bound uses only the defining property of a Steiner triple system and applies to every possible system and circular ordering on 21 points. The example cited for the lower bound was already known.

Blackburn and Etzion proved an asymptotic bound for cyclically good orderings; it does not on its own resolve the finite question at 21. A targeted search did not locate an earlier explicit resolution, and publication priority and external peer review remain unconfirmed. [Blackburn and Etzion, Theorem 13](https://arxiv.org/abs/2001.09103)

An independent [integer certificate](GAP-CERTIFICATE.md) has strictly negative total weight and verifies admissibility by the clockwise gaps. [Source audit and independent reproduction](SOURCES.md)

The [general asymptotic theorem](ASYMPTOTIC.md) determines the optimal upper limit for arbitrary orders and gives a separate infinite family of exact finite values.
