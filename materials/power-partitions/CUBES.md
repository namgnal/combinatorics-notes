# Complete cubic comparison with both arguments at least eight

For $8\le m\le n$, precisely 16 unordered pairs satisfy $P_3(m)P_3(n)<P_3(m+n)$ and precisely 37 give equality. Every other unordered pair in the range gives strict $>$. The columns in this table list the corresponding values of $n$. An omitted row has no exception.

| $m$ | $<$ | $=$ |
|---:|---|---|
| 9 | — | 15, 23 |
| 10 | — | 14, 15, 22, 23 |
| 11 | — | 13, 14, 15, 21, 22, 23 |
| 12 | 15, 23 | 12, 13, 14, 20, 21, 22 |
| 13 | 14, 15, 22, 23 | 13, 19, 20, 21 |
| 14 | 14, 15, 21, 22, 23 | 18, 19, 20, 26 |
| 15 | 15, 20, 21, 22, 23 | 17, 18, 19, 25, 26 |
| 20 | — | 23 |
| 21 | — | 22, 23 |
| 22 | — | 22, 23 |
| 23 | — | 23 |

**Proof.** The sharp threshold result in [the threshold theorem](SHARP-THRESHOLDS.md) already handles $24\le m\le n$. On rows $8\le m\le15$ the value of $P_3(m)$ is 2; on rows $16\le m\le23$ it is 3. Monotonicity of $P_3$, by adjoining ones, thus allows us to prove two tail inequalities, $2P_3(n)>P_3(n+15)$ for $n\ge27$ and $3P_3(n)>P_3(n+23)$ for $n\ge24$.

Let $h(t)$ count partitions using $1,8,27$, with $h(t)=0$ for $t<0$. The count is the sum of $1+\lfloor(t-27j)/8\rfloor$ for $0\le j\le\lfloor t/27\rfloor$. Subtracting the formulas for $h(t+216)$ and $h(t)$ gives
$$h(t+216)-h(t)=\sum_{j=0}^7(1+\lfloor(t+216-27j)/8\rfloor)=t+126.$$
The eight floor remainders run once over $0,\ldots,7$. For $e(t)=ch(t-s)-h(t)$ one therefore has
$$e(t+216)-e(t)=(c-1)(t+126)-cs>0\quad(t\ge s)$$
for both $(c,s)$ under consideration. The following exact bounds are certified by one full period where needed:

| $(c,s)$ | $\min_{0\le t\le38}e(t)$ | $e(t)$ on $39\le t<T$ | $e(t)$ on $t\ge T$ | $e(t)$ on $t\ge64$ | $T$ |
|---|---:|---:|---:|---:|---:|
| (2,15) | $-2$ | $\ge0$ | $\ge1$ | $\ge4$ | 42 |
| (3,23) | $-3$ | $\ge0$ | $\ge2$ | $\ge8$ | 47 |

For each finite multiset $L$ of cubes at least 64, write $w(L)$ for the sum of its parts. Splitting a partition into its small and large parts gives the finite expansion
$$cP_3(n)-P_3(n+s)=\sum_{w(L)\le n+s}e(n+s-w(L)).$$
For $n+s\ge T$, the empty multiset gives a positive term. For a negative term of residual $t=n+s-w(L)$ one has $0\le t\le38$, so $L$ is nonempty. Remove its smallest cube $R$ to obtain $L'$, with residual $t+R\ge64$. This assignment is injective on the negative terms: given $L'$, a potential $R$ has to lie in an interval of length 38, whereas consecutive cubes from 64 onward differ by at least 61. Each image has a positive value strictly greater than the magnitude of its unique assigned negative term. Pairing these terms leaves a strictly positive total, including when the empty term serves as an image.

It remains to check $m\le n\le26$ for $8\le m\le15$, and $m\le n\le23$ for $16\le m\le23$. Counting in those finite ranges gives the displayed exception table. The standard-library program [cubic_all.py](cubic_all.py) computes the periodic bounds and recomputes all comparisons.
