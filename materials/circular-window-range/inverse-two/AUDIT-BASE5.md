# Independent audit of the five-window seeds and inverse-two lifts

Both parity classes now have sharp centered seeds. Let $n=5q+c$ with $q\ge1$ and $c\in\{2,3\}$. For odd $n$, the residue-based monotone order in FIVE-SEED.md has discrepancy at most 2. For even $n$, the three-region construction in that note has discrepancy at most $3/2$. Independently certifying both constructions yields the following results in the normalized domain $n\ge2k$, $k\ge5$, $k\equiv1\bmod4$, $2n\equiv\pm1\bmod k$.

| Parity of $n$ | Minimum range | Minimum absolute discrepancy | Minimum upper excess |
|---|---:|---:|---:|
| Odd | $(k+3)/2$ | $(k+3)/4$ | $(k+3)/4$ |
| Even | $(k+1)/2$ | $(k+1)/4$ | $(k+1)/4$ |

## Lower bound and lift

Write $k=5+4j$ and $hk=2n+e$ with $e=\pm1$. The integer $h$ is odd and at least 5. Then $n_0=(5h-e)/2=n-2hj$ has the same parity as $n$, is at least 12, and is $2$ or $3$ modulo 5. Moving from $(n_0,5)$ to $(n,k)$ uses $j$ Bézout lifts, increasing the centered bound by at most $j$.

Write $\mu=k(n+1)/2$. The exact interval of $h$-window totals has endpoints $h\mu\pm(n-1)/2$. The mean of the $h$ summands at each endpoint forces a $k$-sum on either side of $\mu$ by at least $(n-1)/(2h)=j+d_0$, where
$$d_0=(n_0-1)/(2h)=(5h-e-2)/(4h)\in(1,5/4).$$
For odd $n$, the mean is integral and outward rounding forces both deviations to be at least $j+2$. For even $n$, the mean is half-integral and forces both to be at least $j+3/2$. The centered seed and the lift meet the bounds on both sides in the same permutation. The separate upper-excess optimum therefore follows as well. The small five-window orders $n=7,8$ are outside the normalized domain and have respective discrepancies 1 and $3/2$ by complementary windows of length 2 or 3.

## Independent symbolic certificates

Both checkers perform integer affine arithmetic. A symbol $(c,u,v)$ means $c+ux+vy$ for all independent nonnegative integers $x,y$. Every branch comparison proves a constant sign from its three coefficients. Every floor division checks that the two variable coefficients are divisible by the divisor. A zero pair of variable coefficients at the end proves that a twice-centered sum takes one constant value on the entire parameter region.

The [first checker](audit_base5.py) handles the residue order and the 2002 AFG order. Split a usual starting position as $5a+r$, take $q=a+b$ with $a,b\ge0$, $0\le r<5$ and require $r<c$ if $b=0$. The five step-order ranks are
$$a+\varepsilon (2q+1)(r+d)\pmod n,\qquad 0\le d<5,$$
where $\varepsilon=1$ for $c=2$ and $-1$ for $c=3$. Each of $a,b$ is one of the singletons $0,\ldots,11$ or one of the six progressions $12+s+6\mathbb Z_{\ge0}$ for $0\le s<6$. This partitions the entire parameter domain. The increasing residue order selects labels $0,2\bmod5$ and puts the rest in decreasing order. For independent verification of the old AFG order, put $d=\lfloor(c-1)/2\rfloor$ and write the step-rank value as
$$
\sigma_i=\begin{cases}
1+3i & i\le q,\\
3q+1+2(i-q)&q<i\le2q+d,\\
5q+2-2(i-2q-d-1)&2q+d<i\le3q+d+1,\\
3q-\lfloor3(i-3q-d-2)/2\rfloor&i>3q+d+1.
\end{cases}
$$
These are the increasing-by-three, increasing-by-two, descending-by-two, and leftover low labels in the construction of AFG Theorem 13. Each order passed 3,145 affine cases. For $\;X=2s_i-5(n+1)$ the universal computed enclosures are

| Seed | Odd $n$ | Even $n$, $c=2$ | Even $n$, $c=3$ |
|---|---|---|---|
| AFG 2002 | $[-4,4]$ | $[-3,5]$ | $[-5,3]$ |
| Increasing $0,2\bmod5$, others decreasing | $[-4,4]$ | $[-5,5]$ | $[-5,5]$ |

The [second checker](audit_even5.py) independently encodes the stronger even seed through its six sections. For $n=10t+C$, $C=2,8$, take $\ell=3t+\mathbf1_{C=8}$. Select the labels specified in the three-region construction. Their order is the selected left, middle, and right regions traversed in increasing value, then the unselected right, middle, and left regions traversed in decreasing value. In an end segment the ascending selected labels use a single residue modulo 3. The ascending unselected labels use the remaining two residues. In the middle segment the two lists consist of even and odd labels. Mirroring $x\mapsto n+1-x$ gives the right-end formulas from the left-end formulas. The checker recovers the labels directly from these six ranks and their segment lengths.

To cover all rows, put $t=a+b$ and take ordinary row $a$ or $t+a$, with the additional last row $2t+1$ when $C=8$. The tail has $C\bmod5$ starts. Each $a,b$ ranges over the singletons $0,\ldots,11$ or one of the twelve arithmetic progressions starting at $12,\ldots,23$ with step 12. Overlaps at row $t$ do not leave gaps. This yields 11,513 explicitly checked affine window classes, each proving $-3\le X\le3$, including at $n=8$. Run both scripts in the same directory. The second imports the affine arithmetic from the first.

## Priority

The odd-order result is a sharp evaluation of the existing AFG permutation. The formula also explains why the old order settles the one-sided optimum for even orders after reflecting the values when needed, whereas its centered discrepancy can be $5/2$. For example, at $n=12$ its five-window interval is $[31,35]$ around the mean $65/2$. The new three-region construction supplies the missing simultaneous bound. Along the inverse-two lift, the AFG parameter $\lfloor n/k\rfloor=(h-1)/2$ is constant. Thus the old AFG permutation retains its odd-order centered and even-order one-sided bounds at every stage via the two peak-splice orientations proved in AUDIT.md. [Anstee, Ferguson and Griggs, 2002, Theorems 11 and 13](https://people.math.sc.edu/griggs/disc.pdf)

Higashitani and Kurimoto, Corollary 2.6(c), list the lower bound $5/4$ for discrepancy in the $\pm2\bmod5$ classes. Corollary 1.5(c) lists the one-sided lower bounds $3/2$ for $n=2,8\bmod10$ and 2 for $n=3,7\bmod10$. The theorem above sharpens these to exact values in their normalized range. Bogdanović et al. give individual finite computations and report earlier small-order work. Searches by the five-window discrepancy, maximal five-consecutive sums and half-residue classes did not locate the general three-region construction or the simultaneous even-order equality. Some individual instances, and the monotone-loop principle itself, have older priority. [Higashitani and Kurimoto, 2019](https://arxiv.org/abs/1801.00416) · [Bogdanović et al., 2017](https://doi.org/10.2298/YJOR160104005B)
