# Exact five-window discrepancy when n is congruent to 2 or 3 modulo 5

Let n=5q+c with c=2 or 3 and q≥1. The following permutation has discrepancy at most 2 if n is odd and at most 5/2 if n is even. For odd n≥13, this is optimal because the Anstee–Ferguson–Griggs lower bound gives disc(n,5)≥5/4 and discrepancy is integral. The sharper three-region construction below gives **disc(n,5)=3/2 for every even n≥8 with n≡±2 (mod 5)**. The same lower bound follows by rounding 5/4 to a half-integer when n≥12. Together the constructions settle both parities of these two residue classes. At n=7 the optimum is 1 by complementation with windows of length 2. At n=8 it is 3/2 by complementation with windows of length 3. [Anstee, Ferguson and Griggs (2002), Theorem 11 and Conjecture 14](https://doi.org/10.1006/jcta.2002.3304) · [Higashitani and Kurimoto (2019), Corollary 2.6(c)](https://doi.org/10.1016/j.disc.2019.05.031)

## A two-run construction for odd orders

**Construction.** List the numbers in [1,n] whose residues modulo 5 belong to {0,2} in increasing order, then list the remaining numbers in decreasing order. Denote this list by σ with zero-based indices. Assign π[(5j) mod n]=σ[j]. The transformation permutes positions since 5 is coprime to n.

**Verification.** Define U(j)=5 floor(j/2)+(2,5)[j mod 2] and D(j)=5 floor(j/3)+(1,3,4)[j mod 3], where square brackets index fixed lists from zero. These enumerate the increasing lists of selected and unselected positive labels. The first 2q+1 entries of σ are U(j), and the others are D(n−1−j). In ordinary position order, π consists of q full rows indexed a=0,…,q−1, followed by a tail.

| c | full row B(a) | tail |
|---|---|---|
| 2 | U(a), D(3q−a), D(q−1−a), U(q+1+a), D(2q−1−a) | U(q), D(2q) |
| 3 | U(a), D(2q−a), U(q+1+a), D(q−1−a), D(3q−a) | U(q), D(q), D(3q+1) |

Indeed 5(2q+1)=2n+1 when c=2, and 5(2q+1)=2n−1 when c=3. Thus the rank corresponding to ordinary position 5a+r is congruent to a±(2q+1)r modulo n; selecting the proper side of rank 2q+1 gives the stated rows and tails.

Use the twice-centered sum X=2S−5(n+1). For an interior window starting at column j of row a, use B(a)B(a+1), where 0≤a≤q−2 and 0≤j≤4. Each expression for X extends to all integral a,q by the displayed floor formulas. It has period six in a and q separately. For a→a+6 the two U entries each increase by 15 and the three D entries each decrease by 10, cancelling in every window. For q→q+6 the two U entries increase by 0 and 15, and the three D entries by 30,10,20 in some order. Each window therefore increases by 75, exactly the increase of 5(n+1)/2. For the remaining windows, start at any position of B(q−1) followed by the tail and B(0). There are 5+c possible starting positions. Every one of their X-expressions is affine in q on each residue class modulo 6: the arguments of all floors then change by multiples of their divisors. Substitution at adjacent representatives q and q+6 gives identical X in each case, so each expression is constant on that class. The following table lists the minimum and maximum X among the 30 unrestricted interior residue possibilities and among the 5+c boundary starts.

| c | q mod 6 | interior min,max | boundary min,max |
|---|---:|---|---|
| 2 | 0 | −5,5 | −5,3 |
| 2 | 1 | −4,4 | −4,4 |
| 2 | 2 | −5,5 | −3,3 |
| 2 | 3 | −4,4 | −4,4 |
| 2 | 4 | −5,5 | −5,3 |
| 2 | 5 | −4,4 | −4,2 |
| 3 | 0 | −4,4 | −2,4 |
| 3 | 1 | −5,5 | −5,3 |
| 3 | 2 | −4,4 | −4,4 |
| 3 | 3 | −5,5 | −3,3 |
| 3 | 4 | −4,4 | −4,4 |
| 3 | 5 | −5,5 | −5,3 |

The [standard-library certificate](odd_five.py) substitutes in every residue class and verifies both the affine boundary equalities and interior formulas, then independently checks the permutation definition and all windows at every q≤300. In actual permutations a is restricted to [0,q−2], so extending it in the interior check is harmless.

## A three-region construction for even orders

Write n=10t+c, c=2 or 8. For c=2 take t≥1; for c=8 take t≥0. Let l=3t for c=2 and l=3t+1 for c=8. The three consecutive regions are [1,l], [l+1,n−l] and [n+1−l,n]. Construct a set U of labels as follows.

* In the middle region select precisely the even labels.
* In the first region select x≡A (mod 3).
* In the last region select n+1−x≡B (mod 3).

| c | t parity | A | B |
|---:|---:|---:|---:|
| 2 | even | 2 | 1 |
| 2 | odd | 1 | 2 |
| 8 | even | 2 | 0 |
| 8 | odd | 0 | 2 |

As before, list U in increasing order, then its complement in decreasing order, and place the list along positions 0,5,10,… modulo n. Every five-window has twice-centered sum X in {−3,−1,1,3}.

**Arithmetic proof.** Fix c and write t=2s+e, e∈{0,1}. The rank list σ consists of six successive zones: the selected lower, middle and upper parts, followed by the unselected upper, middle and lower parts. When s increases by one, n grows by 20, and each end region gains six labels preserving the residues in its own lower or reflected coordinates. The middle region grows by eight, and both endpoints move by even amounts. Consequently the six rank-zone lengths grow by 2,4,2,4,4,4. Their seven cumulative boundaries are λs+b with λ in (0,2,6,8,12,16,20), and b obtained by counting at s=0. The formal instance n=2 at c=2,e=0 is used only to define these boundaries.

Within each rank zone, the label at local rank v is an affine function of s,v for fixed parity of v. Four zones are ordinary arithmetic progressions with steps of size 2 or 3. Each other zone enumerates two out of three residues and shifts by three when its local rank advances by two. The lower endpoints grow by six and the upper endpoints by 20 in ordinary coordinates, or six in the reflected boundary coordinates. This verifies the affine dependence.

For an ordinary window starting at position i=5a+r, 0≤r<5, the rank modulo n of its jth entry is

    a + floor((r+j)/5) + ρ[(r+j) mod 5]   (mod n),   j=0,…,4,

where for c=2 one has h=4t+1 and ρ=(0,h,2h,3h−n,4h−n), and for c=8 one has h=4t+3 and ρ=(0,n−h,n−2h,2n−3h,2n−4h). This follows by multiplying a position by the inverse of five modulo n. Each ρ entry is affine in s; its slope is, respectively, one entry of (0,8,16,4,12) or (0,12,4,16,8). The rank before reduction lies in the first two consecutive copies of the rank list for all admissible i.

For fixed r, mark the integer lines a=λs+b at which one of the five raw ranks crosses any of the seven zone boundaries in either copy. Also mark a=0 and a=floor((n−1−r)/5)+1, the lower and excluded upper endpoints of the admissible a interval. All line slopes are even. Let D be the difference of the largest and smallest intercepts over all these lines and residues, holding c,e fixed. For s≥D+6, lines of differing slopes are spaced at least six apart; lines of equal slope retain their separation. Thus all zone choices and parity strata of a stabilize in the resulting strips. Inside any one strip with fixed parity of a, X is an affine function of (s,a). Its extremes at fixed s occur at an admissible a at distance at most two from a bordering line. Each such candidate has the form λs+b+d, |d|≤2. Its parity is fixed, its membership in an admissible strip is fixed, and its X is affine in s. Checking equality of these X values at s₀=D+6 and s₀+1 proves they are constant for every s≥s₀. All data are small integers.

| c | e | last directly checked s | stabilized candidate checks |
|---:|---:|---:|---:|
| 2 | 0 | 14 | 90 |
| 2 | 1 | 42 | 90 |
| 8 | 0 | 31 | 115 |
| 8 | 1 | 59 | 115 |

The [exact checker](even_five.py) generates the lines by subtracting the ρ offsets from the zone boundaries, verifies all finite prefix windows and these 410 candidate identities. Its arithmetic uses only the Python standard library. A second [independent verifier](audit_even5.py) proves the same result via a separate subdivision.

**Scope and precedent.** These constructions yield the two sharp k=5 base families for steps satisfying 5h=2n±1, since h=2q+1 in both cases. The two-run step order is inspired by the earlier monotone-run method of Anstee–Ferguson–Griggs. The 2019 summary lists only the lower bound 5/4 when n≡±2 modulo 5. The 2017 MILP paper establishes individual finite optima and cites a 2010 Belgrade thesis with additional records. The 2026 paper of Yang and Zhang treats a range objective on n=2k+1 and n=k²+1. A December 2026 search did not locate a previous general proof of these general k=5 formulas. Numerical instances covered by previous tables should not be described as new. [Bogdanović et al.](https://doi.org/10.2298/YJOR160104005B) · [Yang and Zhang](https://doi.org/10.3390/math14081252)
