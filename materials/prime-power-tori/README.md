# Maximal caps on rectangular prime-power tori

For every prime $p$ and every integer $a\ge1$,
$$
\tau_{p^a,p^{3a-1}}=2p^a.
$$
Here a toric line is the projection of an integer lattice line with primitive direction, and $\tau_{m,n}$ is the largest number of points meeting each such line at most twice. Skotnica's Theorem 3 gives the same maximum when the second side is $p^{(a-1)p+2}$. The exponent here saves $(a-1)(p-3)$ for every $p\ge5$, $a\ge2$. By his Theorem 4 its application to $\tau_{p^a,n}$ supplies the period $p^{3a-1}$ and bounds its least period from above. The smaller of the two available exponents remains applicable when $p=2$ or $3$. The argument does not determine the least period in general. [Skotnica, *Discrete Mathematics* 342 (2019), 111611](https://doi.org/10.1016/j.disc.2019.111611) · [Statement of Theorems 3–4 in the preprint](https://arxiv.org/pdf/1901.09012#page=2)

## Construction

Put $b=3a-1$. Write $x=\sum_{j=0}^{a-1}d_jp^j$ with $0\le d_j<p$. Denote by $r(d)$ the representative of $d^2\bmod p$ in $[0,p-1]$, and set
$$
f(x)=\sum_{j=0}^{a-1}p^{3j+1}\big(r(d_j)+pd_j\big)\pmod{p^b}.
$$
Use the two points $(x,f(x))$ and $(x,1+f(x))$ for each $x\in\mathbb Z_{p^a}$. The marker $pd_{a-1}$ in the last summand can be retained because it vanishes in the modulus. Every cap has at most two points on each vertical line, so it suffices to prove no three constructed points are collinear.

In an abelian $p$-group, three points are collinear exactly when, based at any one of them, one of the two difference vectors is an integer multiple of the other. Indeed, subgroups of a cyclic $p$-group are nested. Conversely, if one difference is a multiple of the other, both are in the same cyclic subgroup, which lies on a projected primitive integer line after dividing an integer lift of its generator by its coordinate gcd. Thus it suffices to exclude both possible scalar relations at a convenient base point. [The equivalent definition using cyclic subgroups](https://arxiv.org/abs/1203.6604)

Give the zero residue valuation $+\infty$ and any nonzero residue its usual $p$-adic valuation below the exponent of the modulus. Within either layer, take a difference $U$ with $j=v_p(U_x)$, so $j$ is the first unequal input digit. If the two digit squares differ modulo $p$, then $v_p(U_y)=3j+1$. If they agree, the markers differ, giving $v_p(U_y)=3j+2$, except that for $j=a-1$ the resulting residue is zero. This follows because all higher digit contributions are multiples of $p^{3j+4}$. In either case $v_p(U_y)>j$.

Consider a triple within one layer. At the earliest digit position $j$ where the three inputs do not all agree, suppose first that their digits are all distinct. If $V=cU$ were a scalar relation between two differences from one of the three points, reducing the horizontal congruence after dividing by $p^j$ and the vertical congruence after dividing by $p^{3j+1}$ would give that same relation over $\mathbb F_p$ between the differences of the corresponding $(d,d^2)$. The three distinct points of this parabola have nonzero Vandermonde determinant. Both reductions are valid even at $j=a-1$, since $3j+1<b$.

Otherwise exactly two inputs agree at digit $j$. Base at one of these two. The difference $U$ to the third point has horizontal valuation $j$ and the difference $V$ to its matching neighbor has horizontal valuation $k>j$. Only $V=cU$ could hold, and its horizontal component forces $v_p(c)=k-j$. Since $j\le a-2$, the resulting vertical valuation is at most
$$
3j+2+(k-j)=2j+k+2\le3k<3k+1\le b-1.
$$
The vertical component of $V$ has valuation at least $3k+1$ or vanishes. This rules out the scalar relation.

Finally take two points in one layer and one in the other, and base at one of the first two. The cross-layer displacement $V$ has unit vertical component. The same-layer displacement $U$ has horizontal valuation $j$ and vertical valuation greater than $j$. Thus $V$ cannot be a multiple of $U$. If $U=cV$, then $c$ is divisible by $p^{j+1}$, even when $U_y=0$, contradicting $v_p(U_x)=j$. This proves the result.

## Verification and prior-work check

The checker uses modular linear congruences independent of the digit valuation argument. It tests every triple of the constructed set by solving both scalar-multiple systems for each anchored pair of differences. The tested cases include $(p,a)=(5,2),(5,3),(7,2),(11,2)$, producing maximum caps with 50, 250, 98 and 242 points on tori of respective side sizes $(25,3125),(125,390625),(49,16807),(121,161051)$. [Standard-library checker](verify_torus.py)

I searched the 2019 paper and its subsequent citations, rectangular no-three-in-line terminology, finite abelian group caps, prime-power periods, and related online AI claims. I found no prior uniform $3a-1$ exponent or equivalent bound for the rectangular tori. Finite affine Hjelmslev plane results examined concern equal side moduli. The same 2019 paper's different conjecture about width six already has a public slicing proof and supplies no novelty claim here. [Prior width-six solution record](https://probxiv.com/problems/no-three-in-line-problem-on-a-torus-periodicity) · [Earlier prime-gcd results of Misiak et al.](https://doi.org/10.1016/j.disc.2015.08.006)

An explicit sufficient period for every fixed width also follows by preserving selected digit intervals in each prime-primary factor. [All-width theorem](ALL-WIDTH-PERIOD.md) · [Independent review](ALL-WIDTH-AUDIT.md)

The maximum $2z$ can also be attained at every composite width $z$. The first attaining height at width $2p$ for primes $p\ge5$ is $2p^2$. [All-width construction and first-height results](PRIMARY-FACTORIZATION.md) · [Independent review](PRIMARY-FACTORIZATION-AUDIT.md)
