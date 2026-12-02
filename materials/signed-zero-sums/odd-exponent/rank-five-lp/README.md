# Symmetrized MacWilliams LP for a hypothetical length-13 dissociated sequence in C₇⁵

The real linear program admits a rational weight distribution of size $7^8=5,764,801$. Its maximum possible total inner distribution, rounded down to an integer, is **5,887,605**. Exact certificates put the real optimum between 5,887,605 and 5,887,605.328. The basic odd-cycle Lovász bound for the same number is approximately 5,899,655.625. These relaxations leave both candidate Davenport constants, 13 and 14, possible.

## Linear program and transform

A hypothetical linear map from $\mathbb F_7^{13}$ onto $\mathbb F_7^5$ has an eight-dimensional kernel $C$. Distinct binary subset sums prohibit a nonzero kernel vector with coordinates all in $\{0,1,-1\}$. Invariance of $C$ under nonzero scalar multiplication prohibits every vector whose nonzero entries have a common absolute residue (one of 1, 2 or 3 modulo signs). The coordinate composition is $(a,b,c)$, recording the multiplicities of the three absolute residues, with $13-a-b-c$ zeros. Scalar multiplication induces cyclic permutations of the three counts. Coordinate permutations and independent signs preserve the constraints, so the 190 orbits under those operations index the inner distribution $A$.

For the whole orbit $S$ and a representative $x$ of orbit $R$, put $K_{RS}=\sum_{y\in S}\zeta_7^{x\cdot y}$. The sums for all six nonzero exponents are equal by scalar invariance of $S$, giving an integer. Let $v_S=K_{0S}$. Using character orthogonality and $C=C^{\perp\perp}$ gives
$$A_0=1,\qquad A_R\ge0,\qquad A_R=0\text{ on forbidden types},\qquad (AK)_S=|C|B_S\ge0,$$
where $B$ is the corresponding distribution of $C^\perp$. Maximizing $\sum_R A_R$ gives the LP. The program matrix.cpp generates $K$ using integer arithmetic in the group ring of cyclic order seven. Its row sums at the origin and the exact identity $K^2=7^{13}I$ are checked separately.

The lower certificate near-optimum.txt gives a rational feasible distribution of size 5,887,605. For the upper certificate, upper.txt gives $\lambda_S\ge0$ with $\lambda_0=0$ and $\sum_S K_{RS}\lambda_S\le-1$ for each allowed nonzero type. Summing the nonnegative MacWilliams inequalities against these weights yields $\sum_R A_R\le1+\sum_Sv_S\lambda_S<5,887,605.328$.

## Extra restrictions from flats and integer orbit sizes

The stronger rational witness in cuts-feasible.txt still has total $7^8$. The checker verifies the following restrictions simultaneously.

- Rank-$r$ flats contain at most $0,1,3,6,9,13$ columns at ranks $0$ through 5, as supplied by separate local obstructions. This package checks the resulting moment bounds, conditionally on these six rank caps. In particular, the kernel has distance at least three and the dual has distance at least four.
- For all 14 subset sizes $0\le s\le13$, the binomial moments obey the shortening bounds. Write $\ell_s$ for the smallest rank whose flat bound is at least $s$, and $u_s=\min(s,5)$. The total number of kernel words supported in all coordinate sets of size $s$, counted with multiplicity, is $\sum_R A_R\binom{13-w(R)}{s-w(R)}$. On each set of $s$ columns this number is $7^{s-\mathrm{rank}}$, so the total is between $\binom{13}{s}7^{s-u_s}$ and $\binom{13}{s}7^{s-\ell_s}$.
- A nonzero word of the dual projects the binary subset sums into seven fibers, each of capacity $7^4$. Every coordinate on which this word vanishes doubles each fiber's count. Computing the counts by residues excludes every dual type exceeding the capacity.
- Every nonempty orbit's count in a linear code is at least six when it is present, since a nonzero word has six distinct scalar multiples. Hence any dual orbit with $6\cdot7^8\lambda_S>1+\sum_Tv_T\lambda_T-7^8$ must be absent. The exact upper certificate excludes 44 orbits by this test. These overlap the geometric exclusions. In total 45 of the 189 nonzero dual orbits have been forced absent.
- A further conditional constraint forces zero on the kernel orbit with coordinates proportional, up to signs and permutation, to $(1,1,3)$. This extra zero was imposed conditionally; the LP test does not need a proof of it to show feasibility.

The final witness has positive rational entries in 175 primal and 145 dual orbits, counting the zero orbit in both. It is a feasible point of the relaxation. In particular, its nonzero orbit counts need not be positive integer multiples of six. An actual code would have to realize all its primal and dual orbit counts simultaneously as integers divisible by six away from zero. The rational witness leaves that arithmetic realization question open.

## Reproduction

With Python 3 and a C++17 compiler named c++, run the following from this directory.

    python3 -B verify.py

The verifier builds matrix.cpp in a temporary directory, generates the exact integer transform and checks its square, orbit valencies, and all three certificates. Its only Python dependencies are standard-library modules. Each certificate's first line is a common positive denominator. Subsequent lines give an orbit index and a nonzero numerator. Indices are zero-based and use lexicographic order of the least cyclic rotations of the triples. The three files encode the near-optimal primal solution, the upper bound, and the rational distribution meeting the additional constraints. OpenAI Codex agents produced and checked these calculations within the project. External review remains pending.
