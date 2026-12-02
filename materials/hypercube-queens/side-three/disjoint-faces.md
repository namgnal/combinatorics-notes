# A constant-factor packing of disjoint cube faces with distinct directions

For $0\le k\le n$, define $M(n,k)$ as the largest number of pairwise vertex-disjoint $k$-faces of the binary $n$-cube, no two having the same set of free coordinates. There is an absolute constant $c>0$ such that for all $n,k$,
$$
 c\min\!\left\{\binom nk,2^{n-k}\right\}
 \le M(n,k)\le \min\!\left\{\binom nk,2^{n-k}\right\}.
$$
The two upper bounds count possible direction sets and available vertices, respectively.

## Random decision-tree proof

Put $m=n-k$. At each internal node of a full binary tree of depth $m$, independently given the choices at its ancestors, choose a uniformly random coordinate that has not been queried on the path to that node. Label the two outgoing edges 0 and 1. The leaves specify $2^m$ disjoint $k$-faces partitioning the binary cube. Their direction sets need not all differ.

Fix one leaf. For $0\le j<m$ there are $2^j$ other leaves whose paths take opposite answers at a node with exactly $j$ subsequent queries. Condition on all queries down to and including the separating node. There are $k+j$ coordinates remaining. On the two paths the final direction sets are independent uniform $k$-subsets of this same set, since the descendant subtrees are independent. Hence their probability of equality is $1/\binom{k+j}{k}$, also for $j=0$. The expected number of other leaves with the same direction set as the fixed leaf is exactly
$$
 S_{k,m}=\sum_{j=0}^{m-1}T_j,\qquad T_j=\frac{2^j}{\binom{k+j}{k}}.
$$

Write $b_F$ for the multiplicity of direction set $F$ among the leaves. The sum of $b_F^2$ counts ordered pairs of leaves sharing a direction set, allowing equal leaves. Some realization has $\sum_F b_F^2\le 2^m(1+S_{k,m})$, its expectation. Cauchy–Schwarz gives at least $2^m/(1+S_{k,m})$ distinct direction sets. Keep a single representative of each. This yields the explicit finite lower bound
$$
 M(n,k)\ \ge\ \left\lceil\frac{2^m}{1+\sum_{j=0}^{m-1}2^j/\binom{k+j}k}\right\rceil .
$$

**Uniform estimate for the sum.** For $k\ge1$, the consecutive ratios $T_j/T_{j-1}=2j/(k+j)$ increase in $j$. Until $a=\lfloor k/2\rfloor$ they are at most $2/3$, so $\sum_{j=0}^a T_j\le3$ and $T_a\le(2/3)^a$. Between $a$ and $2k$ every term is bounded by the larger of the endpoint terms (the sequence first decreases and then increases). The other endpoint is
$$
 T_{2k}=\frac{4^k}{\binom{3k}{k}}=O\!\left(\sqrt{k}\,(16/27)^k\right)
$$
by Stirling's formula. Consequently the sum over that entire middle range is bounded by an absolute constant, even when the sum is cut short at $m-1$. For $j\ge2k$ the ratios are at least $4/3$; summing backwards from $m$ bounds any remaining tail by $3T_m$. This proves $1+S_{k,m}=O(1+T_m)$ with an absolute implied constant. The cases $k=0$ and $m=0$ have exact answer one. Since $T_m=2^m/\binom nk$, the theorem follows.

## Consequence for queens

Let $Q_3(n)$ be the largest nonattacking placement on the ordinary $n$-dimensional board of side three. Interpret ternary 1 as a wildcard, 0 as a fixed binary 0, and 2 as a fixed binary 1. A pair of points has a coordinate difference of absolute value 1 exactly when their wildcard sets differ, and a difference of absolute value 2 exactly when their binary faces are disjoint. These two conditions are equivalent to nonattack. Van der Plancke already recorded the face translation and the upper bound $U(n)$ obtained by treating each distinct wildcard mask of cardinality $k$ as an item of volume $2^k$ in a budget of $2^n$. [A115992](https://oeis.org/A115992) · [A115993](https://oeis.org/A115993)

Take $k$ to be the first integer for which $\binom nk\ge2^{n-k}$. Put $m=n-k$. Then $Q_3(n)\ge M(n,k)\ge c2^m$. Let $p$ be the unique root in $(0,1/2)$ of $H(p)=1-p$, with $H$ the base-two binary entropy. The entropy bound and Stirling's formula imply $k/n\to p$, by evaluating $\log_2\binom n{\lfloor un\rfloor}-(n-\lfloor un\rfloor)$ on either side of $p$ and noting that the expression is increasing below $n/2$. The lower mask levels have total cardinality $\sum_{j<k}\binom nj=O(\binom n{k-1})=O(2^m)$; here the ratios of successive terms when moving down from $k-1$ are bounded away from 1 since $p<1/2$. At levels $j\ge k$ the volume bound permits at most $2^m$ items. Consequently
$$
                 Q_3(n)=\Theta(U(n))=\Theta(2^{n-k}).
$$
This proves constant-factor agreement for the full sequence. Exact equality in every dimension remains open. The nine-dimensional certificate in this archive establishes equality in the first dimension beyond the OEIS table.

More precisely, put $R=1-p$ and $\beta=1/(2(1+H'(p)))$. Since the crossing ratio of adjacent terms is bounded above and below by positive constants near $pn$, at the first crossing $\log_2\binom nk-(n-k)=O(1)$. Uniform Stirling estimates near $p$ and the mean-value theorem first imply $k-pn=O(\log n)$. A Taylor expansion then gives
$$
 k=pn+\beta\log_2 n+O(1),\qquad
 \log_2 Q_3(n)= Rn-\beta\log_2 n+O(1).
$$
The sign of the correction reflects the fact that the number of available directions at level $pn$ is smaller than $2^{n(1-p)}$ by a factor of order $\sqrt n$. Numerically $p\approx0.22709219521934818721$, $R\approx0.77290780478065181279$, $2^R\approx1.70871028340514135966$, and $\beta\approx0.18069993109089317756$. The decimal values can be reproduced with `python3 check_disjoint_faces.py` using bisection and the derivative $H'(p)=\log_2((1-p)/p)$.

## Prior results and limits

The exponential rate alone is a consequence of the classical Shannon-capacity theorem for a family of graphs, specialized to the single-edge graph $0\!-\!2$ and the path $0\!-\!1\!-\!2$. Vanroose and van der Meulen’s 1992 binary deterministic relay channel II also gives the same rate $0.77291$ using causal codes, which induce disjoint faces having distinct masks. These precedents concern the leading rate. Our search has not identified a prior primary source for the stated uniform finite lower bound or the logarithmic correction. Priority for those estimates remains open to further checking. [1992 relay-channel paper, §V-B](https://doi.org/10.1109/18.144701) · [1994 graph-family theorem](https://doi.org/10.1016/0097-3165(94)90108-2) · [Theorem 2.1 in Korándi’s notation](https://korandi.org/docs/rainbowsat2.pdf)
