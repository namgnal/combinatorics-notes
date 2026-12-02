# Cyclic avoidance of binary abelian fourth powers at every length through 1,000

For every $1\le n\le1000$, a binary word of length $n$ cyclically avoiding abelian fourth powers exists exactly when $n\ne8$. There are 999 explicit witnesses in the attached archive. Peltomäki and Whiteland posed the corresponding all-length question in §6 and reported no counterexample for $n<150$. A cyclic violation is four consecutive blocks of equal length $p<n$ in the periodic repetition of the word, all having the same number of ones. This permits a factor longer than a single circumference. [Witnesses](words-through-1000.txt.gz) · [2020 paper, §6](https://arxiv.org/pdf/2006.06307#page=15) · [OEIS A334831](https://oeis.org/A334831)

## Reproduction

From this directory, with a C++17 compiler and gzip, run

```sh
c++ -O3 -std=c++17 verify_every_period.cpp -o /tmp/verify-cyclic-fourths
gzip -cd words-through-1000.txt.gz | /tmp/verify-cyclic-fourths
c++ -O3 -std=c++17 verify_fixed_point.cpp -o /tmp/verify-25-factors
/tmp/verify-25-factors
```

The first checker reads rows of the form `length binary_word`. It rejects duplicates and omissions and examines every starting position and period $1\le p<n$, using prefix counts on five copies. It also checks all 256 words at length eight. The AI-assisted search grew short linearly avoiding words, tested closure, took factors and splices of two linearly avoiding words, and applied the two substitutions in the adjacent counting proof. To reach a specified length, the search used blocks of output lengths 3 and 4 and looked for a shorter input with that substituted length. Verification uses only the final strings. [Direct checker](verify_every_period.cpp) · [Substitutions and the definition of cyclic avoidance](../README.md)

## Why the branching substitutions do not give an arithmetic progression

Consider constructions that start from finitely many cyclic seeds and repeatedly apply either of the two multivalued substitutions $\theta_0,\theta_1$ in Currie–Mol–Rampersad–Shallit. Each letter has image length at least three. All choices for that letter have the same Parikh vector, so a fixed schedule of $k$ substitutions gives exactly one length per seed, however many words it produces. Up to length $X$ there are at most $O(2^{\log_3 X})=O(X^{\log_3 2})$ different lengths: this set has density zero and cannot contain any infinite arithmetic progression of positive difference. Global input/output complements do not alter this conclusion; an input complement interchanges the two substitutions, and a final complement preserves length. [Linear growth result and its actual substitutions, §4](https://arxiv.org/pdf/2111.07857#page=9)

Adding the single complementary $25$-uniform substitution discussed below still gives only $O(X^{4/5})$ possible lengths. For $s=4/5$, the one-step sum $2\cdot3^{-s}+25^{-s}$ is less than 1, since $3^{4/5}>12/5$ and $25^{4/5}>12$. Summing the products of inverse lower expansion factors to the $s$-th power over *all* schedules gives a convergent geometric series. Each schedule producing a length at most $X$ contributes at least $X^{-s}$. This barrier concerns these whole-image schedules; arbitrary cutting and splicing add possibilities for which a preservation proof would be needed.

## A fixed-point test and a decidable class of candidates

Aberkane and Currie's morphism $\mu$ is given by $\mu(0)=0010001011101000101100010$ and $\mu(1)=\overline{\mu(0)}$. It has a binary abelian-fourth-power-free fixed point $x$ starting in 0. The term “cyclic morphism” in this prior paper describes how its letter images are related by a cyclic alphabet permutation. [Aberkane–Currie (2009)](https://doi.org/10.1016/j.tcs.2008.09.027)

Exactly **114** of the lengths from 1 through 625 admit a cyclically avoiding factor of this particular $x$. The missing multiples of 25 are 200, 225, 400, 550, 575. To exhaust all candidates let $u=\mu^2(0)$, of length 625. Any factor of length at most 625 starts in one level-two block and meets at most one more. All binary digrams occur in $x$, so up to complementation the candidates are exactly the windows starting in the first block of $uu$ and $u\bar u$. The checker first confirms linear avoidance for both full hosts and then checks every possible violation crossing the splice in a candidate factor, using the complement-period reduction to $p\le n/2$. Exhaustion in this fixed point only concerns that source of witnesses. [Factor checker](verify_fixed_point.cpp)

There is a finite-automaton reduction for this particular fixed point. Write $D(n)$ for the number of zeros minus the number of ones in its prefix of length $n$, $s(n)=1$ for letter 0 and $-1$ for letter 1, and $d(r)=D(r)$ for $0\le r<25$. Counting inside the last incomplete image gives
$$
D(25n+r)=5D(n)+s(n)d(r),\qquad s(25n+r)=s(n)s(r).
$$
For any fixed list of integer coefficients $c_j$, the synchronous base-25 predicate $\sum_j c_jD(t_j)=0$ is regular. In a most-significant-digit scan the signs are finite states; the running sum $S$ is updated to $5S+e$ with $|e|\le C=\max_r|d(r)|\sum_j|c_j|$. As soon as $|S|>C/4$, it cannot return to zero. The signs, the remaining finite interval of $S$ and a reject state therefore suffice. Leading zeros preserve the initial state.

In particular the set of lengths of cyclically avoiding factors of $x$ is effectively 25-automatic. For a candidate factor starting at $h$ of length $n$, a violation of period $p\le n/2$ at position $i<n$ uses boundary offsets $a_j$ and wrap counts $q_j$ specified by $i+jp=a_j+q_j n$, with $0\le a_j<n$, $0\le q_j\le2$ and $j=0,\ldots,4$. Enumerate the finitely many possibilities for the $q_j$; the index equations then use only addition and constant multiplication. The signed prefix counts at the five boundaries are $D(h+a_j)-D(h)+q_j(D(h+n)-D(h))$. Equality of the four block weights is exactly vanishing of the three consecutive second differences of these expressions. Every resulting predicate has the regular form just proved; synchronous addition, Boolean operations and projection preserve regularity. Thus existentially selecting $i,p$ detects a violation, and complementing followed by existential projection of $h$ detects an admissible factor. This establishes effective regularity for the restricted source. The complete projected automaton and its infinite residue-class coverage have not been computed.

A targeted search for cyclic abelian fourth-power-free binary words, all-length constructions, A334831 and graph-colouring formulations found the original open question, the older substitutions and later work on linear morphism avoidance, including the May 2026 preprint on box progressions. The accessed sources did not give an infinite arithmetic progression of guaranteed binary cyclic lengths. The finite extension and the automaticity reduction leave the all-length and arithmetic-progression construction problems open here. [Later work on linear avoidance](https://arxiv.org/abs/2605.20504)
