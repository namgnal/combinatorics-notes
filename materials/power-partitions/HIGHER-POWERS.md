# All comparisons for partitions into fourth and higher powers

Fix $k\ge4$. Write $A=2^k$, $B=3^k$, $C=5^k$ and let $P$ count partitions into positive $k$th powers. For positive integers $m\le n$, the sign of $P(m)P(n)-P(m+n)$ is as follows.

- If $m\ge A$, the sign is positive except for equality when $m,n<2A$ and $m+n\ge3A$.
- If $m<A$, the sign is negative exactly when $(n,n+m]$ contains a member of $\langle A,B,C\rangle$. Otherwise there is equality. Here $\langle A,B,C\rangle=\{Ax+By+Cz:x,y,z\ge0\}$ with integer coefficients.

In particular $2A$ is the least uniform lower bound on both arguments guaranteeing strict positivity. The pair $m=n=2A-1$ gives equality.

## Arguments from $A$ through $2A-1$

The only parts below $B$ are 1 and $A$, so $P(t)=h(t)=1+\lfloor t/A\rfloor$ for $0\le t<B$. If $m+n<B$ and $m\ge A$, put $x=\lfloor m/A\rfloor$, $y=\lfloor n/A\rfloor$ and let $\epsilon$ be the carry when the two residues are added modulo $A$. Then the difference is $xy-\epsilon$. It is zero exactly under the stated equality conditions.

Now fix $A\le m<2A$ and assume $m+n\ge B$. Since $P(m)=2$, $P$ is nondecreasing, and $s=2A-1\ge m$, it suffices to prove $2P(n)>P(n+s)$ when $n+s\ge B$. Put $h(t)=0$ at negative arguments, and $e(t)=2h(t-s)-h(t)$ for $t\ge0$. At $0\le t<s$, $e(t)=-h(t)$. For $t\ge s$, direct division by $A$ gives
$$e(t)=\lfloor t/A\rfloor-3+2\,\mathbf1_{\,t\equiv A-1\ (\mathrm{mod}\ A)}.$$
Thus every negative value has index at most $3A-2$ and magnitude at most 2. Also $e(t)\ge2$ at $t\ge5A$ and $e(t)\ge3$ at $t\ge6A$.

Let $N=n+s\ge B$. The coefficient $2P(n)-P(n+s)$ is the sum of $e(t)$ over pairs $(t,\lambda)$ with $t+|\lambda|=N$, where all parts of $\lambda$ are $k$th powers at least $B$. Every pair of negative weight has a nonempty $\lambda$, since $B\ge5A$. Remove its smallest part $w$, leave the remaining partition $\mu$, and increase the index to $u=t+w$.

For a fixed destination $(u,\mu)$, the removed part belongs to $[u-(3A-2),u]$. The gaps between allowed large parts are greater than $3A-2$. Indeed $4^k-3^k\ge3^k=B\ge5A$, and each subsequent gap is larger. Thus there is at most one choice for $w$, which determines both $t$ and $\lambda$. At $u\ge6A$, its magnitude at most 2 is strictly less than $e(u)$. For $B\le u<6A$, the old index is at most $u-B<A$, so its magnitude is 1, again strictly less than $e(u)$. Each receiving pair therefore has positive residual weight. In particular the positive empty-tail pair $(N,\varnothing)$ retains at least one unit, whether or not it receives a negative weight. The claimed strict inequality follows.

## Both arguments at least $2A$

We include this step to make explicit how Gajdzica's injection enters. Write $Q(t)$ for partitions omitting $A$. Theorem 3.1 of Gajdzica's preprint gives $Q(n+m)\le Q(n)P(m)$ when $n\ge B+1$ and $m\ge2A$. Its spacing hypothesis holds because $4^k-3^k\ge B$. Also $P(t)=P(t-A)+Q(t)$ when $t\ge A$. Hence for $n>B$, assuming the strict inequality at the smaller sum $n-A+m$ gives
$$P(n+m)<P(n-A)P(m)+Q(n)P(m)=P(n)P(m).$$
Both arguments in the induction hypothesis are at least $2A$ since $B\ge5A$. This leaves only $2A\le m\le n\le B$ to check. [Gajdzica, Theorem 3.1](https://arxiv.org/abs/2401.16267) · [Published paper](https://doi.org/10.1007/s11139-025-01048-z)

Put $x=\lfloor n/A\rfloor$ and $y=\lfloor m/A\rfloor$. When $m+n<2B$ there can be at most one part $B$ and none larger. At most $x+y+2$ partitions omit $B$ and at most $y+1$ contain it, since $m+n-B\le m$. If $x\ge3$, then $(x+1)(y+1)-(x+2y+3)=y(x-1)-2>0$. When $x=y=2$, the sum is at most $6A-2$ and $B\ge5A$, so at most one partition contains $B$ and at most six omit it. The product is at least 9. At $m=n=B$, $P(B)=x+2$ and $P(2B)\le(2x+2)+(x+1)+1=3x+4<(x+2)^2$ by splitting according to the number of parts $B$; $4^k>2B$. This completes the induction.

## Arguments below $A$

Here $P(m)=1$. Appending a 1 gives an injection from partitions of $t-1$ to partitions of $t$, leaving exactly the partitions with no 1. Thus $P(n+m)>P(n)$ exactly when some integer $t$ in $(n,n+m]$ can be represented using permitted parts other than 1.

The least two such parts are $A$ and $B$, which are coprime. Every integer at least $(A-1)(B-1)$ is a nonnegative combination of $A,B$. For example, take $0\le y<A$ with $yB\equiv t\bmod A$. For $t\ge(A-1)(B-1)$ one has $t-yB\ge1-A$; being divisible by $A$, it is nonnegative. The power $4^k=A^2$ is already in this semigroup; all $j^k$ for $j\ge6$ are at least $6^k=AB$. Hence the entire set of possible weights without 1 is precisely $\langle A,B,C\rangle$.

An explicit finite test is available for the interval condition. For each residue $r\bmod A$, set
$$h_r=\min_{0\le z<A}\left(zC+B[(r-zC)B^{-1}]_A\right),$$
where $[\,]_A$ gives the least nonnegative residue. This is the smallest member of $\langle A,B,C\rangle$ in that class: at a minimum one can remove any summand $A$ and multiples of $A$ copies of $B$ or $C$, preserving the residue. An integer $t\ge0$ belongs to the semigroup exactly when $t\ge h_{t\bmod A}$.

This argument uses the existing injection only in the range $m,n\ge2A$. Project-internal checks cover the new fixed-shift argument and the equality classification. Independent human review and literature priority remain unconfirmed.
