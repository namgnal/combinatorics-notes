# Exact bounds for two infinite prime-indexed families

Let h(n) be the largest number of unoccupied squares on an n by n board when every square, occupied or empty, has at least 3n−4 occupied neighbors in the queen graph. For every prime p in the indicated progression,

| Board order | Hypothesis | h(n) |
|---|---|---|
| n=p+1 | p≡1 mod 8 | (p−1)/2 |
| n=2p+1 | p≡1 mod 12 | p |

In both cases the occupancy minimum is n²−h(n). The upper bounds on h(n) are Burchett's Theorem 4.11. The proof here gives explicit templates in multiplicative cosets, a character-sum existence argument for large p, and finite verification below two stated cutoffs. [Burchett (2025)](https://doi.org/10.61091/um124-04)

Yuan’s splitter construction already supplies the modular data for infinitely many even-order instances. Watson's partitionable sets give a construction within four holes on odd orders associated to the stated prime progression. Buratti and Pasotti previously proved simultaneous coset-existence results, and Chang and collaborators used product lifts. Our conclusion concerns exactness across the complete progressions and the composite closure below. [Earlier constructions and what they imply](PRIOR.md) · [Reproduction record](REVIEW.md)

## Character lemma

Let d∈{4,6}, let p≡1 mod 2d be prime, and denote the index-d power subgroup of the multiplicative group of the field by H. Identify its cosets with integers modulo d using any generator of the quotient. The element −1 is in H. For any three prescribed cosets A,B,C, the number of s outside {0,1,−1} satisfying s∈A, 1+s∈B, 1−s∈C differs from (p−3)/d³ by at most 2√p+3.

Expand each of the three coset indicators on the restricted domain into powers of one fixed character of order d. Their product has d³ summands with coefficients of absolute value 1/d³. The all-zero powers contribute (p−3)/d³. A nonconstant summand is a constant of modulus one times the character of the polynomial xⁱ(x+1)ʲ(x−1)ᵏ, where 0≤i,j,k<d and at least one exponent is nonzero. This polynomial cannot be a constant times a d-th power, since the three roots are distinct. Its number of distinct roots is at most three. The multiplicative Weil bound gives an absolute value of at most 2√p for the complete character sum; removing three field elements costs at most three. This proves the estimate. In particular every prescribed triple occurs for d=4 and p>20,000 or d=6 and p>200,000. Substitution at the stated bounds gives a positive lower estimate, which increases thereafter. [Multiplicative Weil bound, Theorem 3.7](https://people.cs.uchicago.edu/~laci/papers/span1.pdf)

For any desired four labels a,b,c,e of r,c₀,r+c₀,r−c₀ modulo p, take r in class a, choose a slope s with classes b−a,c−a,e−a for s,1+s,1−s, then set c₀=rs. Thus the lemma realizes prescribed label patterns.

## Even orders

Put m=p and d=4. Choose a pair r,c with the four distinct class labels 1,2,0,3 for r,c,r+c,r−c. For each representative x of H up to sign, form the quarter-turn orbit from the independently folded residues xr, xc in the board of side m+1. The eight top-edge endpoints of an orbit are ±xr, ±xc, ±x(r+c), ±x(r−c). Across the orbits, each nonzero residue modulo p thus occurs exactly once. The actual four corners are unused. All four sides have the same coverage by rotation. No hole lies in a depth-one row or column, since the coordinate classes are 1 and 2 and the residues ±1 have class 0. The geometric verification in ODD-INFINITE.md shows that the occupied complement satisfies all total-domination inequalities. The four holes per orbit yield exactly (p−1)/2 holes.

For finite checks it suffices that the four classes be distinct in any order, since a common multiplicative shift changes all labels together and can place class 0 among the two diagonal classes.

## Odd orders

Put m=2p and d=6. A noncorner, nonmidpoint residue modulo 2p is specified by its parity E or O and its nonzero residue modulo p. Combine the parity with the coset label of that residue. There are twelve such labels. Use the following templates, whose entries are the labels of r,c,r+c,r−c in that order.

| Template | r | c | r+c | r−c |
|---|---|---|---|---|
| 1 | O1 | E0 | O0 | O2 |
| 2 | O3 | E1 | O4 | O5 |
| 3 | E2 | E3 | E4 | E5 |

Their twelve entries are all distinct. The character lemma realizes the four labels modulo p for each row. Choose representatives modulo 2p with the indicated parities of r and c, using the Chinese remainder theorem. The sums and differences acquire exactly the displayed parities.

For every representative x of H up to sign, use its odd representative modulo 2p. Multiply each template by x, fold both coordinates and place the four orbit holes. For each fixed label in the table the residues ±xz run through all elements modulo 2p with that parity and coset. Thus the orbits hit every noncorner, nonmidpoint top endpoint exactly once, and rotation gives the analogous fact on each side. Add a central hole at (p,p) to hit the four corners and four edge midpoints. No hole lies on a depth-one row or column, since the only label containing ±1 modulo 2p is O0 and it occurs as a diagonal, never as a coordinate. There are (p−1)/12 multipliers per template, hence 3·4·(p−1)/12+1=p holes. The interior feasibility again follows from unique line occupancy and the absent depth-one coordinates.

## Finite checks

The C++ sieve small_primes.cpp visits every prime in the two progressions up to the respective cutoffs. For each p it obtains a character by the map x ↦ x^((p−1)/d) and chooses a generator of its d possible output values. For the even family it tries every slope until the four labels are distinct. For the odd family it tests the three slope-class triples from the table above. The two diagonal labels may be interchanged since replacing s by −s preserves its own coset and switches the cosets of 1+s and 1−s. This last move never changes the required parities.

The sieve finds an appropriate slope template at 555 of the 556 primes tested in the even family. It succeeds at 4,457 of the 4,472 primes in the odd family. For the one even-family exception, p=17, use the two explicit orbit seeds (3,5) and (6,7). For every remaining odd-family prime, prime_exceptions.py supplies three explicit seeds. It expands them by the sixth-power subgroup using odd CRT representatives, includes the central hole and tests the actual geometric conditions. The exceptional odd primes are 13, 37, 61, 73, 97, 109, 193, 241, 277, 337, 349, 421, 433, 541 and 577. Direct ray tracing verifies all sixteen exceptional constructions and their cardinalities.

For an individual prime, `prime_patterns.py p 4` constructs the board of order $p+1$ when $p\equiv1\pmod8$, and `prime_patterns.py p 6` constructs the board of order $2p+1$ when $p\equiv1\pmod{12}$. It selects the quotient generator by the same rule as the sieve. At index four it shifts the four distinct labels so that $r+c$ has class zero. At index six it scans both slope signs. When the fixed slope test fails at a listed prime, it uses the explicit exception data from `prime_exceptions.py`. The direct four-orbit construction at modulus 34 lies outside the index-six congruence; `python3 perfect.py 0 1` reproduces that case.

```sh
c++ -O3 -std=c++20 small_primes.cpp -o /tmp/queens-small-primes
/tmp/queens-small-primes
python3 prime_exceptions.py
python3 prime_patterns.py 89 4
python3 prime_patterns.py 233 4
python3 prime_patterns.py 409 6
python3 prime_patterns.py 13 6
```

## Closure under multiplication

Write M for any integer greater than one. If every prime divisor of M is 1 modulo 8, then h(M+1)=(M−1)/2. If every prime divisor of M is 1 modulo 12 or is the prime 17, then h(2M+1)=M. The extra admitted prime 17 in the second assertion is supplied by the modulus-34 template in ODD-INFINITE.md.

To prove both assertions, strip off a prime factor p and put t=M/p. The board modulus is either pt (even order) or 2pt (odd order). Its base modulus L is respectively p or 2p. The prime constructions above give a collection of actual quarter-turn seed pairs on the base board whose top signed endpoint lists partition the residue classes modulo L not divisible by p. In the odd-order case omit the center when listing these seed pairs. No seed coordinate is ±1 modulo L.

Choose integer representatives A,B of each base pair a,b with the additional requirements A≡1 and B≡2 modulo every prime divisor q of t different from p. These requirements coexist by the Chinese remainder theorem, since every such q is an odd prime at least 5 and coprime to L. Consequently A,B,A+B,A−B are units modulo every such q, and they also are nonzero modulo p by the construction of the base ports. All four are therefore coprime to t.

In the full modulus Lt, multiply each seed pair A,B by 1+Lj for j=0,…,t−1, fold both coordinates and take its quarter-turn orbit. Each individual signed port coefficient u coprime to t traverses every lift of u modulo L exactly once, because u(1+Lj)=u+Luj. The union covers all ports not divisible by p. Ports divisible by p form a scaled copy of the cofactor board's ports. Scale its holes by p, including its center in the odd-order case, and add them. The two sets of boundary hits are disjoint. Lifted coordinates avoid ±1 modulo L, and scaled coordinates are divisible by p, so the first interior rows and columns remain hole-free. The induction can start with an empty modulus-1 pattern in the even-order case (no noncorner port) and a modulus-2 center-only pattern in the odd-order case (each perimeter cell hit once). These starting patterns are used only after dilation. The resulting assignments hit every perimeter cell in the odd-order case and every perimeter cell except the corners in the even-order case. Counting eight distinct perimeter neighbors per hole gives the stated formulas.
