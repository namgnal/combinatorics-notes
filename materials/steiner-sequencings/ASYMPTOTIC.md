# The optimal limiting cyclic goodness of Steiner triple systems is 5/18

Let $L_{\rm cyc}(v)$ be the largest $\ell$ for which **some** Steiner triple system on $v$ points has a circular ordering in which no $\ell$ consecutive positions contain a block. Use admissible orders $v\equiv1,3\pmod6$. Then

$$\limsup_{v\to\infty}\frac{L_{\rm cyc}(v)}v=\frac5{18}.$$

In addition, the finite equality $L_{\rm cyc}(18x+7)=5x+3$ holds for every integer $x\ge0$. Its proof below includes the hooked Skolem cases.

This answers Blackburn and Etzion’s Question 5, which explicitly uses the upper limit. Their previous bounds were $1/4$ and $0.329$. They already used cyclic development and Skolem-type pairings in their lower bound. The upper bound here uses a distance weight that is nonnegative on each admissible triple in total. The construction attains the matching proportion by arranging two families of difference triples. [Question 5, last section, preprint p. 36](https://arxiv.org/pdf/2001.09103#page=36) · [Previous lower and upper bounds, Theorems 12–13](https://arxiv.org/pdf/2001.09103#page=22)

## Upper bound for every ordering

Suppose the claimed upper bound fails. Choose a fixed real $s$ strictly between $5/18$ and $1/3$ such that infinitely many orders admit a cyclically $\ell$-good ordering with $\ell\ge sv$. Normalize the circumference to 1. An edge is short when its shorter circular length is $x<s$. Define

$$q=\frac13-s,\qquad t=\frac{5s}{3}-\frac29,\qquad r=\frac{3t+q}{2}=2s-\frac16.$$

Here $0<q<t$, $q<s<r<1/2$. Give an edge of length $x$ the weight
$$
f(x)=
\begin{cases}
\max(x,q)-t,&0\le x<s,\\
\max(2t-x,(t-q)/2),&s\le x\le1/2.
\end{cases}
$$

No permitted triple can have three short edges. If all three clockwise gaps are at most half the circle then they are the three shorter edge lengths, and their sum is 1. If a gap exceeds half the circle, the complementary arc spans the other two gaps and has length equal to the shorter distance between its endpoints. When this length is less than $s$, the triple spans fewer than $sv\le\ell$ edges, hence fits in $\ell$ consecutive positions.

With two short edges of lengths $a,b$ and a long edge of length $c$, the total weight is at least $(a-t)+(b-t)+(2t-c)\ge0$ by the triangle inequality. With one short edge and two long edges the total is at least $(q-t)+2(t-q)/2=0$. Three long edges have positive weight. Consequently a system covering every pair exactly once must have nonnegative total edge weight.

There are exactly $v$ unordered pairs at each distance $j/v$, $1\le j\le(v-1)/2$. The total weight divided by $v^2$ therefore tends to the following integral. Split it at $q,s,r$, where the four successive formulas are $q-t, x-t,2t-x,(t-q)/2$. This gives
$$
\int_0^{1/2} f(x)\,dx
=q(q-t)+\frac{s^2-q^2}{2}-t(s-q)+2t(r-s)-\frac{r^2-s^2}{2}+(1/2-r)\frac{t-q}{2}
=-\frac{(6s-1)(18s-5)}{72}<0 .
$$
This contradiction proves the upper bound.

## Cyclic systems attaining the proportion

A Skolem pairing of order $x$ partitions $1,\ldots,2x$ into pairs whose positive differences are $1,\ldots,x$, each once. For any such $x$, take
$$v=18x+7,\qquad y=2x+1,\qquad \ell=5x+3.$$
We give starter blocks on $\mathbb Z/v$ whose translations form a Steiner triple system. The ordinary order of the residues around the circle will be cyclically $\ell$-good.

1. Translate the Skolem pairing to the interval $[7x+4,9x+3]$. For each pair $p<q'$ use the starter $\{0,p,q'\}$. Its three shorter circular distances are $p,q',q'-p$. Collectively these use every distance in $[1,x]$ and $[7x+4,9x+3]$ once.
2. For $i=0,\ldots,2x$ put
   $$a=x+1+i,\qquad b=x+y+1+[i+x]_y,\qquad c=a+b,$$
   where the brackets give the least nonnegative residue. Use the starter $\{0,a,c\}$. Its distances are $a,b,c$. The $a$'s and $b$'s fill the two halves of $[x+1,5x+2]$. The values $i+[i+x]_y$ are $x,x+2,\ldots,3x$ for $i\le x$ and $x+1,x+3,\ldots,3x-1$ for $i>x$. Hence the $c$'s fill $[5x+3,7x+3]$ exactly once.

Together the starters use each distance $1,\ldots,9x+3=(v-1)/2$ exactly once. For odd $v$ the translations of an edge at distance $d$ give all $v$ edges at that distance, without repetition. Thus the translated starters cover every pair exactly once. In either type of starter all points lie in an arc from 0 to the last point, strictly shorter than half the circumference. Its complement is the longest gap, so the minimum arc spanning the three points has as many edges as the last point’s label. That label is at least $5x+3$. A window of $5x+3$ positions spans only $5x+2$ edges. This proves the required cyclic goodness.

The following elementary pairing recurrence suffices for the upper limit. Its new pairs are the reversal of the extremal Langford words already given by Bubear and Hall (2018), Theorems 3.5–3.6. [Their formulas and the exact correspondence](ASYMPTOTIC-SOURCES.md) Start with $(1,2)$ at order $h=1$. Given a pairing of order $h$, keep its pairs. For $i=0,\ldots,2h$ add the pair
$$
(4h+1-i,\ 4h+2+[i+h]_{2h+1}).
$$
The first and second coordinates cover disjoint adjacent intervals above $2h$. Their differences $1+i+[i+h]_{2h+1}$ cover $h+1,\ldots,3h+1$ by the same parity calculation. The new order is $3h+1$. Thus orders $x=1,4,13,40,\ldots$ suffice. The ratio $(5x+3)/(18x+7)$ tends to $5/18$.

## The exact value for every order $18x+7$

For $x\equiv0,1\pmod4$, ordinary Skolem pairings exist. For $x\equiv2,3\pmod4$, hooked pairings use $[1,2x-1]\cup\{2x+1\}$ in place of $[1,2x]$ with the same differences $1,\ldots,x$. In the high interval of the construction the omitted residue is $h=(v-1)/2$ and the new endpoint is $h+1$. Its circular distance from zero is $h$, so the required distance list stays complete. The starter reaching $h+1$ has no clockwise gap greater than $h$, and its shortest containing arc is even longer than required. Thus the lower construction works for every $x\ge1$. The cyclic Skolem development and the existence of the component pairings are classical. [Skolem (1957)](https://doi.org/10.7146/math.scand.a-10490) · [O’Keefe (1961)](https://doi.org/10.7146/math.scand.a-10624) · [Construction and prior work](PRIOR-AND-FAMILY.md)

Here is a direct finite upper bound without estimating the integral. Suppose that a window of $5x+4$ positions is good, with $x\ge1$. Call integer distances $d\le5x+3$ short. As $3(5x+3)<18x+7$, a permitted triple cannot have three short edges. Use the integer weights
$$W(d)=\begin{cases}
3\max(d,x)-13x-6,&d\le5x+3,\\
\max(26x+12-3d,5x+3),&d\ge5x+4 .
\end{cases}$$
With short distances $a,b$ and long distance $c$, the total is at least $3(a+b-c)\ge0$. One short edge weighs at least $-10x-6$, and two long edges weigh at least $2(5x+3)$. The case of three long edges is immediate. Nevertheless $\sum_{d=1}^{9x+3}W(d)=-9x$. This follows by summing the four arithmetic progressions on $[1,x]$, $[x+1,5x+3]$, $[5x+4,7x+3]$, and $[7x+4,9x+3]$. Since each distance occurs equally often, no system can have such an ordering.

For $x=0$, the starter $\{0,1,3\}$ modulo 7 gives a cyclically 3-good system. In a hypothetical 4-good order, the adjacent pair $i,i+1$ has exactly one admissible third point, $i+4$ modulo 7. The seven forced blocks use fourteen edges at distance 3, but only seven such edges exist. This proves the formula also at order seven.

The [finite checks](verify_skolem_family.py) develop all blocks and check every pair for $x=0,\ldots,12$. An independent [integer checker](verify_family_weights.py) tests the arithmetic used in the direct finite upper bound. The [general finite bound](CYCLIC-BOUND.md) and [rational checker](verify_cyclic_bound.py) apply beyond this progression.

The [all-orders construction](ALL-ADMISSIBLE.md) also proves convergence to $5/18$ through all admissible orders, with at most two consecutive candidate values at every admissible $v\ge13$. Four of the six order classes have exact formulas. For every $x\ge1$ a second exact infinite family is $L_{\rm cyc}(18x+3)=5x+1$. [Construction and finite upper bound](FAMILY-18x3.md)

The upper limit settles Question 5. Question 4 concerns ordinary linear orderings and has a different quantifier on windows. The proof above does not determine that upper limit. The order-21 nonexistence proof and its published 6-good example are given [separately](README.md). External peer review and publication priority remain unconfirmed.
