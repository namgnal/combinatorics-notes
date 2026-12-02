# Plus-minus Davenport constants for finite abelian groups of order at most 200

Of the 389 isomorphism types in this range, 381 attain the counting bound $D_{\pm}(G)=1+\lfloor\log_2 |G|\rfloor$. The other eight are listed below. Here $(m_1,\ldots,m_r)$ denotes the direct sum of cyclic groups of orders $m_1,\ldots,m_r$. The trivial group is included and has constant 1.

| Order | Invariant factors | $D_{\pm}(G)$ | Counting bound |
|---:|---|---:|---:|
| 9 | (3, 3) | 3 | 4 |
| 27 | (3, 3, 3) | 4 | 5 |
| 75 | (5, 15) | 6 | 7 |
| 81 | (3, 3, 3, 3) | 5 | 7 |
| 81 | (3, 3, 9) | 6 | 7 |
| 135 | (3, 3, 15) | 7 | 8 |
| 135 | (3, 45) | 7 | 8 |
| 162 | (3, 3, 3, 6) | 7 | 8 |

| Inclusive orders | Isomorphism types | Counting bound attained | Below the bound |
|---|---:|---:|---:|
| 1–100 | 185 | 180 | 5 |
| 101–200 | 204 | 201 | 3 |

Every row of the complete table gives the group order, its invariant factors, its value `Dpm`, and an explicit sequence of `Dpm − 1` elements. The coordinates of each element are residues in the cyclic factors, in the order listed. [Table with all 389 witnesses](witnesses-200.json)

## Counting bound and lower certificates

A dissociated sequence admits no nonzero relation with coefficients in $\{-1,0,1\}$. Such a relation is equivalent to equality between two distinct ordinary subset sums, by subtracting the sums or by collecting the positive and negative coefficients. Hence a dissociated sequence of length $k$ has $2^k$ distinct sums, giving $2^k\le |G|$. The largest dissociated length is $D_{\pm}(G)-1$ by definition.

In a cyclic factor of order $m$, the $\lfloor\log_2 m\rfloor$ successive powers of two starting at 1 have distinct subset sums by binary expansion. Taking these sequences in separate direct factors preserves this property. Trying all cyclic direct-product presentations yields the counting bound for 168 types of orders 1–100 and 182 types of orders 101–200. A further 12 and 19 types respectively attain the bound using the explicit table witnesses. The table also gives matching lower certificates for all eight exceptions.

## Upper bounds for the exceptions

**Elementary ternary groups.** In $C_3^r$, every coefficient in the field $\mathbb F_3$ has a representative in $\{-1,0,1\}$. Dissociation is exactly linear independence, giving $D_{\pm}(C_3^r)=r+1$ for the three elementary ternary exceptions.

**Orders 75 and 81 with factors $(5,15)$ and $(3,3,9)$.** The finite search checks that no six terms have distinct subset sums. It starts at the singleton subset-sum set $S=\{0\}$. For each possible next term $g$, its extension is valid exactly when $S$ and $S+g$ are disjoint, in which case the new set is their union. A dissociated sequence avoids zero and contains at most one term from each pair $\{g,-g\}$. Replacing any term by its negative translates the whole collection of subset sums, so one representative of each pair suffices. Enumerating these representatives in increasing order reaches every possibility up to permutation and sign. The numbers of visited nodes at depths 0 through 6, after excluding prefixes with too few remaining candidates, are $1,32,528,5651,36346,73705,0$ and $1,35,630,7368,52179,88884,0$ respectively. Independent source proofs give the same values. [Finite search](negative_audit.py) · [Perez-Lavin, Theorem A.5, printed p. 98](https://uknowledge.uky.edu/cgi/viewcontent.cgi?article=1081&context=math_etds#page=109) · [Marchan–Ordaz–Schmid, Theorem 5.3](https://arxiv.org/pdf/1308.3316v1#page=12)

**Both noncyclic groups of order 135.** Each surjects onto $Q=\mathbb F_3^2$ with fibres of size 15. Suppose seven terms are dissociated. For each of the four lines $L$ through zero in $Q$, let $h$ be the number of terms projecting into $L$. Each of the three fibres over $Q/L$ has size 45. The number of subsets giving a sum in any such fibre is a multiple of $2^h$, since the $h$ terms may independently be included or omitted. If $h\ge3$, each fibre holds at most 40 of the distinct sums. This leaves room for at most 120 of the 128 subsets. Thus each line contains at most two projections.

Each nonzero projection lies on one line, and zero lies on all four. Even one zero would give at least ten incidences, exceeding the capacity of eight. The four line multiplicities must therefore be $2,2,2,1$. A change of linear coordinates puts the singleton on the span of $(1,2)$. Negating any one projected term translates all projected subset multiplicities. We can consequently take two copies each of $(1,0),(0,1),(1,1)$ and one copy of $(1,2)$. The coefficients of $(1+X)^2(1+Y)^2(1+XY)^2(1+XY^2)$ modulo $X^3-1,Y^3-1$, indexed by exponents 0, 1, 2, are

```
14  16  14
12  14  14
14  14  16
```

The two entries of 16 exceed the fibre size 15. This excludes length seven in both groups. The checker also computes these nine integers by explicitly evaluating every binary subset. [Calculation](negative_audit.py)

**Order 162.** Use $C_3^4\oplus C_2\cong C_3^3\oplus C_6$. If seven terms were dissociated, their ternary coordinate map $\mathbb F_3^7\to\mathbb F_3^4$ would have a kernel $K$ of size at least 27. Write $J$ for the indices whose binary labels are nonzero. For distinct $x,y\in K$, give each coordinate of $x-y$ its signed representative. Its ternary projection sums to zero, so its binary sum must be 1. This means that the restrictions of $x,y$ to $J$ have odd Hamming distance.

Over $\mathbb F_2$ the matrix indexed by $K$ with entries $1+\sum_{i\in J}\mathbf1_{x_i\ne y_i}$ is then the identity. Every single-coordinate inequality matrix has rank at most two, since it comes from restricting and repeating rows and columns of the ternary alphabet's $3\times3$ off-diagonal matrix, of rank two in characteristic two. The all-ones matrix has rank one. The identity on at least 27 words would consequently have rank at most $1+2|J|\le15$, a contradiction. The numerical value 7 is recorded in Baginski's 2014 slides and in Perez-Lavin's dissertation. [Baginski, *New Developments for the Plus-Minus Davenport Constant*](https://imsc.uni-graz.at/ideals2014/slides/baginski.pdf) · [Perez-Lavin, Theorem 4.3.3](https://uknowledge.uky.edu/cgi/viewcontent.cgi?article=1081&context=math_etds#page=108)

## Relation to the earlier tables

Darleen S. Perez-Lavin's 2021 dissertation, Conjecture 4.3.2, predicts $D_{\pm}(C_3^3\oplus C_p)=7$ at both $p=5$ and $p=7$. The values are **7 and 8** respectively. The latter gives an affirmative example $H=C_7$ for her Question 4.3.4. Theorem 4.3.3 also gives the interval 7–8 for $C_3\oplus C_7^2$, which has value **8**. The theorem's general formula outside its listed cases omits the exceptional group $C_3\oplus C_{45}$, for which the order-135 proof above gives **7**. Her stated values for $C_5^3$ and $C_2\oplus C_3^4$ agree with the table. Printed pages 96–97 are PDF pages 107–108. [Dissertation DOI](https://doi.org/10.13023/etd.2021.059) · [Conjecture and theorem](https://uknowledge.uky.edu/cgi/viewcontent.cgi?article=1081&context=math_etds#page=107) · [Short witnesses for orders 135, 147 and 189](../THREE-SMALL-GROUPS.md)

For orders at most 100, the exception list in Marchan, Ordaz and Schmid's accessible author preprint, Theorem 6.1, omits $C_3^4$. Their earlier Theorem 5.1 already gives its value 5, and the proof of Theorem 6.1 invokes that result for elementary ternary groups. Their discussion on p. 16 identifies $n=15$ as the first case of $C_3\oplus C_{3n}$ outside their stated general bounds. Perez-Lavin supplied the remaining order-75 value in Appendix A. Thus the five numerical values below the counting bound for orders through 100 follow from earlier results. The wording of Theorem 6.1 quoted here was checked in the author preprint. The journal version was bibliographically identified only. These source comparisons establish the changes relative to the two cited tables. [Author preprint, Theorem 6.1](https://arxiv.org/pdf/1308.3316v1#page=16) · [Theorem 5.1](https://arxiv.org/pdf/1308.3316v1#page=11) · [Journal DOI](https://doi.org/10.1142/S1793042114500225) · [Dissertation, Appendix A](https://uknowledge.uky.edu/cgi/viewcontent.cgi?article=1081&context=math_etds#page=109)

## Reproduction

Run these commands from this directory with Python 3 and its standard library.

```sh
python3 verify_table.py
python3 primary_audit.py
python3 negative_audit.py
```

The first checker enumerates invariant-factor chains and verifies each table witness by successive disjoint translations. The second generates an independent group list by separately partitioning the exponent of each prime in the group order. It constructs every multiplicative partition of the order, identifies the primary type of its cyclic presentation, and checks that both lists agree with the archive. It evaluates every binary mask directly on every coordinate of each supplied witness. It additionally constructs and checks the coordinatewise powers-of-two sequences for the 350 types they certify at the counting bound. The third program verifies the two finite exclusions and the order-135 profile. Together with the elementary ternary and rank arguments above, these checks establish all 389 values.
