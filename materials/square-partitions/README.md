# The small arguments in Roy’s square-partition conjecture

Let $P(n)$ count partitions of $n$ into positive squares with unrestricted multiplicities, with $P(0)=1$. Roy’s Conjecture 3.2 specifies the sign of $P(m)P(n)-P(m+n)$ for every pair $1\le m\le n$. Gajdzica’s Theorem 5.2 proves strict positivity for $m,n\ge12$. The argument below supplies the remaining eleven rows and completes the conjectured classification. [Roy, Conjecture 3.2 and Table 2](https://doi.org/10.1007/s00026-026-00847-5) · [Gajdzica, Theorem 5.2](https://arxiv.org/abs/2401.16267)

| Smaller argument $m$ | Larger arguments $n$ giving equality | Larger arguments $n$ giving a negative difference |
|---:|---|---|
| 1 | 1, 2, 4, 5, 6, 9, 10, 13, 14, 18, 22 | All remaining $n\ge1$ |
| 2 | 4, 5, 9, 13 | All remaining $n\ge2$ |
| 3 | 4 | All remaining $n\ge3$ |
| 4 | 5, 6, 7 | None |
| 5 | 5, 6, 8, 11, 15 | 7 |
| 6 | 8, 10, 12, 14 | 6, 7, 11, 15 |
| 7 | 8, 9, 12, 13, 19 | 7, 10, 11, 14, 15 |
| At least 8 | None | None |

Every unlisted pair gives a positive difference.

## Three fixed shifts

For each pair $(s,c)=(7,2),(8,3),(11,4)$, we prove $cP(n)>P(n+s)$ when $n+s\ge49$. These shifts suffice for $4\le m\le11$ because $P$ is nondecreasing, $P(4)=\cdots=P(7)=2$, $P(8)=3$, and $P(9)=P(10)=P(11)=4$.

Write $e(t)$ for the coefficient at degree $t$ in

$$
(cq^s-1)\prod_{j=1}^{6}(1-q^{j^2})^{-1}.
$$

Let $D=\sum_{t=0}^{48}\max(0,-e(t))$. The last column gives a uniform bound for the infinite tail.

| $s,c$ | $D$ | Lower bound for $e(t)$ at every $t\ge49$ |
|---|---:|---:|
| 7, 2 | 26 | 29 |
| 8, 3 | 15 | 83 |
| 11, 4 | 31 | 97 |

For a finite certificate, let $e_j$ use the product only through $j$, with $e_0(t)=c\mathbf1_{t=s}-\mathbf1_{t=0}$ and negative indices zero. Upon adjoining $w=j^2$, the recurrence is $e_j(t)=e_{j-1}(t)+e_j(t-w)$. Once $e_{j-1}(t)\ge0$ for $t\ge49$, the minimum of $e_j$ on $49,\ldots,49+w-1$ bounds every later value by induction along each residue modulo $w$. The six interval minima, in order of increasing square, are

- $1,9,22,29,31,29$ for $s=7$,
- $2,20,52,75,83,83$ for $s=8$,
- $3,27,68,93,99,97$ for $s=11$.

The same finite recurrence through degree 48 gives $D$. All calculations require degrees at most 84.

## Including all larger squares

Fix $N=n+s\ge49$. Multiplication by the factors for all squares from $7^2$ onward expresses $cP(n)-P(n+s)$ as a sum of $e(t)$ over all pairs $(t,\lambda)$ with $t\ge0$ and $t+|\lambda|=N$, where every part of $\lambda$ is a square at least 49. Negative terms have $t<49$, hence $\lambda$ is nonempty. For each such pair, take the smallest part $w$ of $\lambda$. Remove one copy of $w$ and increase the index to $u=t+w$. The receiving pair $(u,\mu)$ has the same total degree and $u\ge49$.

For a fixed receiving pair and a given old index $t$, the removed part must have size $u-t$. Adding that part back to $\mu$ determines the old partition uniquely. Thus the combined absolute weight assigned to any one pair is at most $D$. The bound $e(u)>D$ absorbs this entire weight. The pair $(N,\varnothing)$ itself has at least one positive unit left, so the whole sum is strictly positive. This argument works for any fixed choice of additional allowed part sizes at least 49.

For $4\le m\le11$, select the largest of the three shifts having $P(s)=P(m)$. The argument proves strictness whenever $n+s\ge49$, since $m\le s$. The remaining cases have $m+n\le48$. For $m=1,2,3$, $P(m)=1$. Appending a 1 shows $P(n+1)\ge P(n)$. For $n\ge24$ there is also a partition of $n+1$ into 4s and 9s alone, since 24, 25, 26, 27 each have such a partition and one may add fours. This gives $P(n+m)>P(n)$. The ordinary square-partition recurrence through 48 gives the table in every remaining case.

Run `python3 -B verify.py` for the finite calculations. A second implementation, `python3 -B verify_period3600.py`, derives the restricted coefficients by polynomial division, checks forward differences along all 3,600 residue classes and verifies the same exception table. Gajdzica's result for both arguments at least 12 appears in print as well as in his preprint. OpenAI Codex agents developed and independently checked the small-argument proof within this project. The work awaits independent human review. Searches for the named conjecture, power partitions and Bessenrodt–Ono inequalities did not identify an earlier proof of all the small rows. Priority remains unconfirmed. [Gajdzica, journal article](https://doi.org/10.1007/s11139-025-01048-z)
