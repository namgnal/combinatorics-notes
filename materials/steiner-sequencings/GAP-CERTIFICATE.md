# The maximum cyclic goodness at order 21 is six

Erskine and Griggs ask in the final paragraph of §4 whether there is a Steiner triple system of order 21 with a cyclically 7-good sequencing. They exhibit cyclically 6-good sequencings, including one on the system labeled C1. Here cyclically $k$-good means that every circular interval of $k$ successive points contains no complete block. [Original article, final paragraph of §4, printed p. 438](https://ajc.maths.uq.edu.au/pdf/84/ajc_v84_p431.pdf#page=8)

**Theorem.** No Steiner triple system of order 21 has a cyclically 7-good sequencing.

Identify consecutive positions with the residue classes modulo 21. Give each unordered pair at circular distance $d$ the indicated integer weight.

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $w_d$ | −8 | −7 | −5 | −3 | −1 | 1 | 8 | 6 | 4 | 4 |

A triple has positive clockwise gaps $a,b,c$ adding to 21. Its shortest circular interval contains $22-\max(a,b,c)$ points. It is admissible if and only if $\max(a,b,c)\le14$. Its weight is the sum of the three $w_{\min(x,21-x)}$ for $x\in\{a,b,c\}$, with multiplicity. To check every possible weight by hand, sort $a\le b\le c$. The full check takes $a=1,\ldots,7$, $\max(a,7-a)\le b\le\lfloor(21-a)/2\rfloor$, and $c=21-a-b$. Minimum weights for each $a$ appear below.

| Smallest gap $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Least admissible weight | 0 | 0 | 0 | 0 | 2 | 6 | 24 |

There are 21 pairs of each distance. Since $\sum_d w_d=-1$, all pairs together weigh $-21$. In a Steiner triple system every pair lies in exactly one block. Thus some block has negative weight and lies inside a circular interval of seven points. Together with the published six-good example this proves the optimum.

The checker also reconstructs the C1 design, verifies every pair, and tests its published cyclic order. [Integer checker](verify_gap_weights.py)
