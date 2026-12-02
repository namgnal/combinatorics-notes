# Exact total queen domination when n = 2·13ᵃ + 1

For every positive integer a, put m=2·13ᵃ and n=m+1. Then

**γ<sub>×3n−4,t</sub>(Q<sub>n</sub>) = n²−(n−1)/2.**

Burchett's Theorem 4.11 gives the lower bound on the number of occupied cells. We construct the matching (n−1)/2 empty squares. Coordinates range from 0 to m. A hole is an empty square. [Burchett, *Utilitas Mathematica* 124 (2025)](https://doi.org/10.61091/um124-04)

**Quarter-turn orbit.** For 0<r<c<m/2 consider the four holes (r,c), (c,m−r), (m−r,m−c), (m−c,r). Their vertical rays meet the top in columns c, m−r, m−c and r. The diagonals of the first hole meet the top in columns c−r and c+r, the second contributes m−(c+r), the third contributes none, and the fourth contributes m−(c−r). Thus the noncorner columns of the eight top endpoints are the actual representatives between 1 and m−1 of the residues

    ±r, ±c, ±(r−c), ±(r+c)   (mod m).

The same set occurs if r and c are swapped, by reflection of the orbit. Independently folding r and c by x ↦ min(x mod m, −x mod m) preserves the displayed multiset of signed residues. We shall use only cases where its eight elements are distinct and none equals 0 or m/2.

**Base board.** For m=26, take the quarter-turn orbits from the following pairs. The last column lists each top port up to sign, using representatives between 1 and 12.

| r | c | Top ports up to sign |
|---|---|---|
| 2 | 10 | 2, 10, 8, 12 |
| 3 | 4 | 3, 4, 1, 7 |
| 6 | 11 | 6, 11, 5, 9 |

These orbits use each residue modulo 26 except 0 and 13 exactly once on the top border. Their coordinates avoid residues 1 and −1 modulo 26. The central hole (13,13) sees the four corners and the midpoint of each side. Hence all perimeter squares have exactly one neighboring hole. Rotation verifies every side at once.

**Lifting the ports.** For m=2·13ᵃ the noncorner, nonmidpoint top ports belong to disjoint layers indexed by their 13-adic valuations v=0,…,a−1. On layer v the residue before multiplication by 13ᵛ lives modulo L=2·13ᵃ⁻ᵛ and is prime to 13. For every base pair (r₀,c₀), take each multiplier g=1+26t for 0≤t<L/26. Form the new seed pair

    r = 13ᵛ · min(g r₀ mod L, −g r₀ mod L),
    c = 13ᵛ · min(g c₀ mod L, −g c₀ mod L).

Take its quarter-turn orbit in the big board. Before folding, its port residues are the base ports multiplied by 13ᵛg. Folding and swapping leave the signed list intact. In particular the seed lies strictly inside, with positive, distinct coordinates below m/2, since the base port residues avoid both multiples of 13 modulo 26.

For each of the 24 signed base port residues q, multiplication by g produces each residue congruent to q modulo 26 in the residual modulus L exactly once. Indeed qg=q+26qt, and q is prime to L/26, a power of 13. Those 24 residue classes partition the residues prime to 13. Multiplication by 13ᵛ maps them bijectively onto the prescribed valuation layer modulo m. Thus, at the top, exactly one orbit ray reaches each port other than 0 and m/2 modulo m. The actual columns 0 and m are the two corners; neither occurs in these orbits. Rotation gives the identical property on the other three sides. Add the center hole (m/2,m/2) to cover just the four side midpoints and the four corners on the perimeter. All perimeter squares now have exactly one hole neighbor.

**Interior constraints.** At positive valuation all coordinates of added holes are divisible by 13. At valuation zero all row and column coordinates reduce modulo 26 to signed coordinates of the three base pairs. These are never ±1. The center is also outside the depth-one rows and columns. No two holes lie on the same row, column or diagonal, since if they did, a common endpoint on the perimeter would have two hole neighbors. A square at depth one therefore sees at most three holes, since one of its row or column is hole-free. Deeper squares see at most four. The permitted number at depth d is 1+2d by the degree formula in RESULTS.md. This proves feasibility at every square, occupied or empty.

Each interior hole sees eight perimeter squares and each of the 4m perimeter squares sees exactly one hole, so there are 4m/8=m/2 holes. This attains the upper bound for h(n) and proves the formula. The Python program perfect.py verifies the actual integer ray endpoints, uniqueness of every row/column/diagonal, the depth-one exclusions and cardinality. It checks orders 27, 339, 4,395 and 57,123 in one run.

```sh
python3 perfect.py 4
```

## Mixed products of 13 and 17

In fact the same optimum holds with m=2·13ᵃ·17ᵇ for any nonnegative integers a,b with a+b>0.

For modulus 34 use these four seeds. As before, the last column records top ports up to sign.

| r | c | Top ports up to sign modulo 34 |
|---|---|---|
| 3 | 4 | 3, 4, 1, 7 |
| 12 | 14 | 12, 14, 2, 8 |
| 9 | 15 | 9, 15, 6, 10 |
| 5 | 16 | 5, 16, 11, 13 |

The sixteen entries partition 1 through 16. Neither the rows nor the columns reduce to ±1 modulo 34.

More generally, write m=2pt with p=13 or 17 and choose a signed-port template modulo 2p. Suppose the actual integer coefficients r,c,r−c,r+c for each seed are coprime to t. For each seed use the t multipliers 1+2pj, 0≤j<t, with coordinates folded modulo m. Each signed coefficient u gives the progression u+2puj and so reaches every residue congruent to u modulo 2p exactly once. The template therefore covers precisely the ports that are not divisible by p. The remaining top ports, including the corners and side midpoint, are the scaled ports of the board of order 2t+1. Scale the holes of a perfect construction for that board by p and add them. Dilation scales each ray endpoint by p, so this fills exactly the remaining ports. The center-only pattern at m=2 starts the induction. It hits each of its eight perimeter squares once. In every nontrivial construction, lifted coordinates avoid ±1 modulo 2p and every coordinate in the scaled subboard is divisible by p. Thus the first interior rows and columns stay free of holes. The boundary and deeper-square argument above applies without alteration.

When a>0, use p=13 and lift the modulus-26 template with integer representatives (2,10),(3,4),(32,11). The last pair reduces to (6,11) modulo 26. Its four absolute integer coefficients are 32,11,21,43, all coprime to 13 and 17. The coefficients of the other two pairs are 2,10,8,12 and 3,4,1,7 and have the same property. Strip all 13 factors in this way. When only 17 factors remain, the four modulus-34 pairs can be lifted because no coefficient of this template is divisible by 17. The process terminates at m=2. Every finite board produced has exactly m/2 holes and meets Burchett's bound.

Run `python3 perfect.py 2 2` to check all eight nontrivial exponent pairs in that rectangle. In particular n=97,683 yields 48,841 holes, with each of the 390,728 perimeter squares hit exactly once.
