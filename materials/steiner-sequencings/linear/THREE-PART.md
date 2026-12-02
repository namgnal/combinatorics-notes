# An upper bound for ordinary block-avoiding Steiner triple sequencings

For an admissible order $v$, write $L(v)$ for the largest $\ell$ permitting an ordering of an STS in which every interval of $\ell$ consecutive points contains no triple. The previously published upper coefficient for the noncyclic problem was $1/3$. [Blackburn and Etzion, Question 4](https://arxiv.org/html/2001.09103#S8)

**Theorem.** If $\rho$ is the unique positive zero of $1/8-2\rho-4\rho^2-5\rho^3/3$, then
$$\limsup_{v\to\infty}\frac{L(v)}v\le\frac{1-\rho}3=0.31464457399\ldots.$$

Write $q=\lfloor v/3\rfloor$. Then $v=3q$ or $3q+1$. Replace $\ell$ by $\min(\ell,q)$ if necessary. By the Stinson–Veitch bound $\ell\le(v+2)/3$, this loses at most one point and leaves the asymptotic upper bound unaffected. Keep the first $3q$ points and partition them into three consecutive equal classes $A,B,C$, with coordinates $0,\ldots,q-1$ inside each. If a final point was discarded, its triples leave $3q/2$ uncovered pairs, a matching, in the remaining complete graph. Ignoring the missing pairs changes counts by $O(q)$ and weighted counts by $O(q^2)$.

Let $h=q-\ell$ and $\delta=h/q$. In the induced partial STS let $M,R$ count the monochromatic and rainbow triples, respectively. A monochromatic triple has span at least $\ell$. Its extreme pair is unique to the triple, so $M\le3h(h+1)/2$. The number of all triples minus the number of covered within-class pairs is $R-2M$: each two-coloured triple contributes zero to that difference. Subtracting the explicit complete-system counts and allowing the matching gives $R=2M+O(q)$.

For an adjacent interclass pair, let $z$ be the coordinate of its right-class point minus that of its left-class point. Assign the weight
$$\psi(z)=\begin{cases}T-z,&z<-h,\\ \min(z-T,0),&z\ge-h,\end{cases}\qquad T=q/2.$$
Write $D$ for the sum of these weights over the $2q^2$ adjacent interclass pairs and $U$ for the sum of all within-class coordinate distances. In a two-coloured adjacent triple, at least one of its cross differences is at least $-h$, since its span is $q+\max(z_1,z_2)$. When both are at least $-h$ the cross weights are nonpositive. Otherwise the sum of their weights is at most $|z_1-z_2|$, the distance of the within-class pair. A nonadjacent two-coloured triple uses no adjacent weight. In a rainbow triple with both cross differences below $-h$, their sum telescopes to the difference of the outer coordinates and the total weight is at most $q+2T=2q$. If at most one difference is below $-h$, the bound is $q+T$. Each monochromatic triple consumes at least $2\ell$ in within-class distances. Thus
$$D\le U+(q+2T)R-2\ell M+O(q^2)
\le q^3\bigl(1/2+3\delta^2+3\delta^3\bigr)+O(q^2),$$
using $U=(q^3-q)/2$.

A fixed difference $z$ occurs $q-|z|$ times per adjacent class pair. For $T=q$ the adjacent sum divided by $q^3$ is $-2+4\int_\delta^1(1-x^2)\,dx+O(1/q)$. In decreasing the cutoff by $uq$ with $u=1/2$, the change in this normalized sum is $2u(2\delta-\delta^2)-u^3/3+O(1/q)$. The term $2u(2\delta-\delta^2)$ counts the lower and upper branches shifted by $-uq,+uq$, respectively. The truncation at zero for $z>T$ costs $2\int_{1-u}^1(z-1+u)(1-z)\,dz=u^3/3$. Thus
$$D/q^3=2/3-4\delta+4\delta^3/3+2\delta-\delta^2-1/24+O(1/q).$$
Combining the last two displays gives $1/8-2\delta-4\delta^2-5\delta^3/3\le O(1/q)$. The polynomial decreases strictly for $\delta\ge0$, completing the proof.
