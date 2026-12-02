# Sharp multiplicative thresholds for partitions into powers

For a set of allowed parts $A$ containing 1, let $p_A(n)$ count unrestricted partitions using $A$. Write $T(A)$ for the least positive integer such that $p_A(m)p_A(n)>p_A(m+n)$ whenever both arguments are at least $T(A)$. For the positive $k$th powers the exact answer is

| Exponent | Sharp threshold |
|---|---:|
| $k=2$ | $8$ |
| $k=3$ | $24$ |
| $k\ge4$ | $2^{k+1}$ |

The quadratic entry follows from the project's small-argument proof for Roy’s conjecture. Gajdzica previously proved strictness for both arguments at least $3^k$ when $k\ge3$, and at least 12 when $k=2$. The sharp cubic and higher-power thresholds follow from his auxiliary injection with new estimates for the small arguments. [Gajdzica, Theorems 3.1 and 5.2 in the preprint](https://arxiv.org/abs/2401.16267) · [Published article](https://doi.org/10.1007/s11139-025-01048-z) · [Roy, Conjecture 3.2](https://doi.org/10.1007/s00026-026-00847-5)

## A result for sparse sets of parts

Suppose the first three members of $A$ are $1,a,b$, with $a\ge2$ and $b\ge3a$. Suppose any two consecutive allowed parts from $b$ onward differ by at least $b$. The set may be finite. Then

$$
T(A)=
\begin{cases}
3a,&3a\le b\le 4a-2,\\
2a,&b\ge4a-1.
\end{cases}
$$

Write $P=p_A$ and let $Q$ count partitions omitting the part $a$. Removing one copy of $a$ from a partition containing it gives $P(t)=P(t-a)+Q(t)$ for $t\ge a$. Gajdzica's Theorem 3.1 gives the other ingredient,

$$ Q(n+m)\le Q(n)P(m)\qquad(n\ge b+1,\ m\ge 2a). $$

It follows that for any $T\ge2a$ one need only check $T\le m\le n\le H=\max(b,T+a-1)$. Indeed, if $n>H$ then $n-a\ge T$. Induction on the sum of the arguments gives
$$P(n+m)=P(n-a+m)+Q(n+m)<P(n-a)P(m)+Q(n)P(m)=P(n)P(m).$$

### The range $b\ge4a-1$

Take $T=2a$, so $H=b$. Assume $2a\le m\le n\le b$, and set $x=\lfloor n/a\rfloor$, $y=\lfloor m/a\rfloor$. For $m+n<2b$, there is room for at most one part $b$ and no greater part. The partitions omitting $b$ number at most $x+y+2$. Those using $b$ number at most $y+1$ because $n+m-b\le m$. Thus $P(m+n)\le x+2y+3$, whereas $P(m)P(n)\ge(x+1)(y+1)$. For $x\ge3$ the difference of these bounds is $y(x-1)-2>0$.

If $x=y=2$ then $m+n\le6a-2$ and $m+n-b\le2a-1$. There are at most six partitions omitting $b$ and two using it, so $P(m+n)\le8<9\le P(m)P(n)$. The only remaining case is $m=n=b$. Here $P(b)=x+2$. At weight $2b$, there are at most $2x+2$ partitions using no part of size $b$ or more, $x+1$ using one $b$ and only smaller remaining parts, one using two copies of $b$, and one using a single part $2b$ if it is allowed. The total is at most $3x+5<(x+2)^2$.

For sharpness choose $m=n=2a-1$. Then $2m=4a-2<b$, so $P(m)=2$ and $P(2m)=4$.

### The range $3a\le b\le4a-2$

Take $T=3a$, so $H=4a-1$. In the base region each factor $P(m),P(n)$ is at least four. At sum $s=m+n\le8a-2$, the partitions using only $1,a,b$ with zero, one or two copies of $b$ number at most $8,5,2$, respectively. Three copies of $b$ exceed $s$. A fourth allowed part has size at least $2b$ and a fifth has size at least $3b$. A partition using the fourth part leaves less than $2a$ for its other parts, giving at most two further possibilities. Thus $P(s)\le17$.

When either argument reaches $b$, the corresponding factor is at least five, so the product is at least $20>17$. Otherwise $s<2b$, so the terms with two $b$'s or with a larger part disappear. This leaves at most $8+5=13<16$.

For sharpness, $m=n=3a-1<b$ has $P(m)=3$. At weight $2m=6a-2$, there are six partitions into $1,a$ alone and at least three using one $b$, since $6a-2-b\ge2a$. Thus strictness fails.

## Application to powers

For $k\ge3$, take $a=2^k$ and $b=3^k$. The gaps between consecutive $k$th powers increase, and the first relevant gap $4^k-3^k$ is at least $3^k$. At $k=3$ we have $a=8,b=27$, with $24\le27\le30$, and the obstruction is the equality $P_3(23)^2=P_3(46)=9$. For $k\ge4$, the ratio $(3/2)^k$ exceeds four, so the second branch gives $T=2^{k+1}$.

The proof uses Gajdzica’s injection and the same induction on the larger argument used in his finite criterion. The new ingredient is moving its starting point below $b$, then identifying the last failure in terms of the first three allowed parts. A search through 2 December 2026 under the author, exact paper title, additive–multiplicative inequality, power partitions, cube partitions, and sharp restricted-partition thresholds found no earlier statement of this threshold formula. Priority and independent human review remain unconfirmed.
