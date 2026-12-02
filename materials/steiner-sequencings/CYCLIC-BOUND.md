# A cyclic window in a Steiner triple system has length at most 5v/18 + O(1)

Let a Steiner triple system on $v$ points have a cyclically $\ell$-good ordering. Set $s=\ell/v$. The Stinson–Veitch bound gives $s\le1/3$ for admissible orders $v\ge9$. It suffices to treat $5/18\le s\le1/3$. Define
$$q=1/3-s,\quad t=5s/3-2/9,\quad r=(3t+q)/2=2s-1/6.$$
For two points at normalized circular distance $x\in[0,1/2]$, assign weight
$$f(x)=\begin{cases}\max(q,x)-t,&x<s,\\ \max(2t-x,(t-q)/2),& x\ge s.\end{cases}$$
Here $0\le q<s\le r\le1/2$ and $q<t$. A block's three circular gaps sum to one, with largest at most $1-s$ by admissibility. If all pair distances were less than $s$, every gap would be either less than $s$ or greater than $1-s$. Only the first alternative is permitted, contradicting the sum because $s\le1/3$. For two short edges $a,b$ and a long edge $c$ the weight sum is at least $a+b-c\ge0$. For one short edge the bound is $q-t+2(t-q)/2=0$, and three long edges have nonnegative weight. Summing over blocks gives $\sum_{d=1}^{(v-1)/2} f(d/v)\ge0$.

The integral of $f$ over the half-circle is
$$I=q(q-t)+\int_q^s(x-t)\,dx+\int_s^r(2t-x)\,dx+(1/2-r)(t-q)/2=-\frac{(6s-1)(18s-5)}{72}.$$
The weight has uniformly bounded variation, so its sum over the distance grid is $vI+O(1)$. For $s\ge5/18$, $6s-1\ge2/3$. Nonnegativity therefore proves $\ell\le 5v/18+O(1)$. Blackburn and Etzion obtained the previous upper coefficient 0.329 in Theorem 13. [Blackburn and Etzion, §5.2](https://arxiv.org/abs/2001.09103)

## Exact finite form

For $5v/18\le\ell\le v/3$, every such sequencing satisfies
$$(6\ell-v)(18\ell-5v)\le204\ell-44v+c_v,\qquad c_v=\begin{cases}13,&v\equiv1\pmod6,\\9,&v\equiv3\pmod6.\end{cases}$$
In particular $\ell\le5v/18+19/18+O(1/v)$.

The right value at $s$ exceeds the left limit by $J=3t-2s$. Write $B(x)=\{x\}(1-\{x\})$. Applying the trapezoidal rule to the even periodic extension of $f$ gives the identity
$$\sum_{d=1}^{(v-1)/2} f(d/v)
=vI+\frac{J-f(0)}2+\frac{B(vq)+B(vr)}{2v}.$$
Indeed the jump occurs at a grid point. Counting its higher value at both mirrored grid points adds $J$ to the full-circle grid sum compared with trapezoids using the correct one-sided endpoint values. The rule integrates every linear segment exactly. In a cell containing a continuous slope increase of one, the trapezoidal overestimate, after multiplying by $v$, is $B(vx)/(2v)$ at its corner $x$. The corners $q,r$ and their reflections contribute the indicated term after halving. This argument includes coinciding corners by adding their slope changes. The zero node contributes $f(0)$ to the full sum, with each other distance counted twice. The slope change at $s$ causes no corner error because $vs$ is integral.

Now $J-f(0)=17s/3-11/9$. If $v\equiv1\pmod6$ the sum $B(vq)+B(vr)$ is $13/36$; if $v\equiv3\pmod6$ it is $1/4$. Multiplication by $72v$ gives the displayed inequality. With $\delta=\ell-5v/18$ this reads $12v\delta+108\delta^2\le (38/3)v+204\delta+c_v$. Boundedness of $\delta$ from the preceding argument gives the stated additive term. [Exact rational arithmetic check](verify_cyclic_bound.py)

## The edge-weight threshold is sharp for the continuous problem

Scale the circle to circumference 54. At window length 15 there is a probability distribution on admissible triples whose randomly selected edge has uniform undirected distance on $[0,27]$. To see this, partition either of the following source intervals into cells of length 3 and reflect a uniform random $X$ about the midpoint of its cell to get $Y$. Then $X$ and $Y$ are each uniform on the source interval and $X-Y$ is uniform on $[-3,3]$.

* With probability $2/3$, use $X$ uniform on $[3,15]$. Take the three points $0,a,a+b$ with $a=X$ and $b=18-Y$. The edge distances are $a,b,a+b$. The first two are individually uniform on $[3,15]$ and the last is uniform on $[15,21]$. The shortest covering arc has length $a+b\ge15$.
* With probability $1/3$, use $X$ uniform on $[21,27]$. Take the points $0,X,Y$. Two edge distances are individually uniform on $[21,27]$, and the third $|X-Y|$ is uniform on $[0,3]$. The largest gap is at most 33, so every covering arc has length at least 21.

The resulting edge density is $1/27$ on all four intervals. Thus any integrable edge weight depending on circular distance with nonnegative sum on every admissible triangle has nonnegative overall mean. A uniform random rotation and reflection makes the pair distribution uniform even for weights depending on both endpoints. This is optimality for the continuous fractional relaxation. [The matching discrete construction](PRIOR-AND-FAMILY.md) attains the same coefficient for actual Steiner triple systems along an infinite family of orders.
