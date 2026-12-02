# Restrictions on thirteen dissociated columns in the 7-group of rank five

If thirteen vectors in $G=\mathbb F_7^5$ have distinct subset sums, every linear subspace of dimension $1,2,3,4$ contains at most **1, 3, 5, 9** of them, respectively. A three-column relation proportional up to permutation and sign to $(1,1,3)$ is also excluded. The known range is $13\le D_\pm(G)\le14$. An example with thirteen such vectors would establish the larger value. [Odd-exponent bound and twelve-vector construction](../README.md) · [Rank-five linear programming bounds](../rank-five-lp/README.md)

## Subspaces and quotients

Write $l_j$ for the maximum length with distinct subset sums in $\mathbb F_7^j$. In dimensions one through four these lengths are $2,5,7,10$. For the lower bounds, use $1,2$ in a single coordinate, and use $(1,0),(0,1),(1,-2),(1,2),(3,-2)$ for a two-coordinate block. Direct sums give lengths seven and ten in dimensions three and four. For the upper bounds the odd-cycle inequality gives $b^n\le 7^j$, where $b=1+\sec(\pi/7)$. The rational estimates $b>21/10$ and $(21/10)^{21}>7^8$ give $n<21j/8$ and hence the four stated maxima. [Proof and block checks](../README.md)

Suppose a $j$-dimensional subspace $H$ contains $l_j$ of the thirteen columns. Then the other $13-l_j$ columns project to $G/H\cong\mathbb F_7^{5-j}$. For $j=1,2,3,4$, respectively, those counts are $11,8,6,3$, all greater than the corresponding maxima $l_{5-j}=10,7,5,2$. Some nonempty signed sum of the outside columns therefore has projection zero. Its value $h$ lies in $H$ and is nonzero by dissociation. The original $l_j$ columns in $H$ together with $h$ remain dissociated. Indeed a signed dependence involving $h$ would expand to one on the original sequence, since the support defining $h$ consists solely of outside columns. This contradicts maximality of $l_j$. The four initial upper bounds are thus $1,4,6,9$. In particular ten vectors inside a hyperplane would leave three vectors in the one-dimensional quotient, forcing an eleventh dissociated vector inside the hyperplane.

## Local Fourier bound

Write $b=1+\sec(\pi/7)>2109/1000$. For a block $S$ of a putative 13-element dissociated sequence, let $\Delta$ be its set of signed sums, including zero. Consider a real nonnegative function $P$ on characters of the span of $S$, with Fourier support in $\Delta$ and constant Fourier coefficient 1. Extend it to characters of the full group by restriction. Multiply by the ordinary Lovász factors for the other $13-|S|$ terms, then average over all characters. Any signed sum of those remaining terms that cancels a nonzero frequency of $P$ would contradict dissociation. A nonempty signed zero among the remaining terms is also impossible. The average is therefore 1. Nonnegativity at all characters gives $P(0)b^{13-|S|}\le7^5$, with 0 denoting the trivial character.

**Three-term circuit.** No relation with three nonzero coefficients proportional, up to sign and permutation, to $(1,1,3)$ can occur. By the one-dimensional flat cap the first two columns are independent, and the relation makes the block $(1,0),(0,1),(2,2)$ in coordinates on its plane. The program supplies a polynomial with constant coefficient 1 and Fourier support its signed sums. Assign coefficients invariant under negation and coordinate swap, listed in the checker in units of $1/10000$. The program verifies the support and evaluates all 49 character values with rigorous rational lower bounds for $\cos(2k\pi/7)$. Those three distinct cosine values are the ordered roots of $8x^3+4x^2-4x-1$. It gives $P(0)=48989/5000$ and $P(\chi)\ge431913/500000000>0$ everywhere. Since $(48989/5000)(2109/1000)^{10}>7^5$, the displayed condition fails. Run `python3 odd_circuit_exact.py`.

**Four columns in a plane.** After an invertible change of basis two columns are $(1,0),(0,1)$. The other two may be enumerated up to sign and permutation. The earlier one-dimensional bound excludes proportional pairs. Of the resulting choices, exactly 61 give distinct subset sums. For each one the program finds a nonzero linear form $L$ such that every missing element of $\Delta$ maps to $1$ or $-1$. The 21 points $T=L^{-1}(\{0,2,4\})$ have $T-T\subseteq\Delta$, since the difference set of $\{0,2,4\}$ avoids $\pm1$ in $\mathbb F_7$. The function
$P(\chi)=|T|^{-1}\left|\sum_{t\in T}\chi(t)\right|^2$
is nonnegative, has constant coefficient 1 and satisfies $P(0)=21$. Thus $21(2109/1000)^9>7^5$ rules out every one of these configurations. Run `python3 odd_planar_exact.py`.


## Six columns in three dimensions

A putative 13-set cannot have six columns in any three-dimensional flat. Starting with a rank-three basis over $\mathbb F_7$, extend by each possible nonzero vector up to sign. Reject a signed zero relation, a proportional pair, a $(1,1,3)$ circuit, or a coplanar four-set, using the preceding results. For each surviving block, choose every ordered independent triple as its basis, change each basis sign and thereafter use one representative of each pair $\{v,-v\}$. Sorting columns and taking the lexicographically least representation gives coordinates invariant under invertible linear maps, column permutations and individual sign changes. One overall sign is redundant. Every admissible rank-three block has a basis and is reached by adding its other columns in some order. The numbers of classes at lengths four, five and six are respectively 6, 42 and 231. An independently implemented C++ enumeration gave the same lists.

For 229 of the six-column classes, a nonzero linear form $L$ sends all missing signed sums outside $\{0,1,-1\}$. The set $T=L^{-1}(\{0,1\})$ comprises two full parallel planes, so $|T|=98$ and $T-T\subseteq\Delta$. The clique polynomial above gives $P(0)=98$ and $98(2109/1000)^7>7^5$. For the other two classes, the accompanying JSON gives rational Fourier coefficients in units of $10^{-6}$ on each pair $\{v,-v\}$. Their constant coefficient is 1. The checker verifies support in $\Delta$, nonnegativity on all 343 characters, and $P(0)(2109/1000)^7>7^5$ using exact integer and rational arithmetic. It isolates the three cosines by bracketing the roots of the same cubic within intervals of width $10^{-9}$.

The two coefficient lists encode $(x,y,z)$ as $x+7y+49z$ with residues from 0 to 6. [Fourier certificates](odd_flat3_sizesix.json)


## Comparison with the linear programming certificate

For each coordinate-set size $s$, the rank bounds give an interval for the average number of kernel words supported in a set of size $s$. This number equals $7^{s-r}$ for a coordinate set spanning rank $r$. Replacing the three-dimensional flat bound 6 by 5 only tightens the $s=6$ interval. Such a set now has rank 4 or 5, so the mean must lie in $[7,49]$. For the rational distribution in the adjacent package the mean is
$$
\frac{639518823845841232409892724467772169}{27278174383917600000000000000000000}
=23.4443410634\ldots
$$
and it meets all 14 shortening-moment bounds for the capacities $0,1,3,5,9,13$. The same distribution already assigns zero to the prohibited three-column circuit orbit. The rank-five Davenport constant remains undetermined. [Rational distribution](../rank-five-lp/cuts-feasible.txt) · [Linear program and certificate format](../rank-five-lp/README.md)

## Reproduction

Run from this directory with Python 3 and the standard library.

```sh
python3 -B odd_circuit_exact.py
python3 -B odd_planar_exact.py
python3 -B odd_space_exact.py --check-lp
```

The third command verifies all 231 size-six classes and checks the 14 moment inequalities against the archived rational LP distribution. Running it without the flag verifies just the standalone geometric and Fourier certificates.
