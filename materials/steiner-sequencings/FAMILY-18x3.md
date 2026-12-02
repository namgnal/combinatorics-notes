# Exact maximum cyclic goodness at every order $18x+3$

For every integer $x\ge1$,
$$L_{\rm cyc}(18x+3)=5x+1.$$
Here $L_{\rm cyc}(v)$ is the largest window length attainable by some circular ordering of some Steiner triple system on $v$ points, with no block inside any window of that many consecutive positions. For the degenerate parameter $x=0$ there is one block on three points, so $L_{\rm cyc}(3)=2$. The case $x=1$ recovers the optimum 6 at order 21.

## Construction

Write $v=18x+3$, $h=(v-1)/2=9x+1$, $q=v/3=6x+1$ and $k=5x+1$. Develop triples by addition in $\mathbb Z_v$. A full orbit with three distinct undirected distances covers every pair of each of those distances once. Reserve the distance $q$ for the single short orbit of $\{0,q,2q\}$. Its blocks are the cosets of $\{0,q,2q\}$ and together cover precisely the pairs at distance $q$. This short-orbit ingredient in cyclic triple systems of order $6m+3$ is classical. [Rosa, 1966](https://dml.cz/handle/10338.dmlcz/126614)

Take the alternating permutation $(w_1,\dots,w_x)=(0,x-1,1,x-2,\dots)$ of $0,\dots,x-1$, understood as the order of successive endpoints of the shrinking interval. Its consecutive absolute differences are $x-1,x-2,\dots,1$. On $0,\dots,2x-1$, let $\sigma$ be the successor permutation around the cycle
$$
w_1,\ldots,w_x,\;w_x+x,w_{x-1}+x,\ldots,w_1+x.
$$
The two copies of the path are traversed in opposite directions and the bridges have differences $x$ and $-x$. Hence the list $i-\sigma(i)$, for all $0\le i<2x$, consists exactly of $-x,\dots,-1,1,\dots,x$.

For each such $i$ set
$$
a_i=x+1+i,\quad b_i=5x-\sigma(i),\quad c_i=a_i+b_i=q+i-\sigma(i).
$$
Use the starters $\{0,a_i,c_i\}$. Their respective distance sets across the family are $[x+1,3x]$, $[3x+1,5x]$ and $[5x+1,7x+1]\setminus\{q\}$. In particular $c_i\le h$, and each starter's shortest covering arc has $c_i\ge k$ edges.

For $x\equiv0,1\pmod4$ take a Skolem pairing with differences $1,\ldots,x$ on $[1,2x]$. For $x\equiv2,3\pmod4$ take a hooked Skolem pairing with those differences on $[1,2x-1]\cup\{2x+1\}$. For each pair $p<p'$ use the starter $\{0,7x+1+p,7x+1+p'\}$. Its within-pair distance is $p'-p$. The other two distances together run once through $[7x+2,h]$. In the hooked case the coordinate $h+1$ has undirected distance $v-(h+1)=h$ and replaces the omitted $h$. A starter whose largest coordinate is at most $h$ has that coordinate as its shortest covering span. When its largest coordinate is $h+1$, the three gaps are at most $h$, so its shortest covering span is at least $h+1$. Both spans are greater than $k$. [Skolem, 1957](https://doi.org/10.7146/math.scand.a-10490) · [O’Keefe, 1961](https://doi.org/10.7146/math.scand.a-10624)

The ordinary starters use each distance in $[1,h]\setminus\{q\}$ exactly once. Developing them and the short orbit therefore covers every unordered pair exactly once. The short-orbit block has shortest span $2q$, also at least $k$. A window of $k$ consecutive positions occupies $k-1$ edges and contains no block.

## Upper bound for every ordering

Assume there is a good ordering of length $k+1=5x+2$. For an edge of shorter circular distance $d$ assign the integer weight
$$
W(d)=\begin{cases}
3\max(d,x)-(13x+4), &d\le5x+1,\\
\max(26x+8-3d,\,5x+2),&d\ge5x+2.
\end{cases}
$$
Call the first range short. A block cannot have three short edges. Each clockwise gap is either its associated short distance or its complement. A complementary gap would leave a covering arc of at most $5x+1$ edges, contrary to the assumed goodness. If every gap were short, their sum would be at most $3(5x+1)<v$.

If two edges are short, of lengths $a,b$, and the other has length $c$, the total weight is at least $3(a+b-c)\ge0$ by the triangle inequality. If just one edge is short, it weighs at least $-(10x+4)$ and the two long ones weigh at least $5x+2$ each. All-long triples also have positive weight. Thus the sum of weights over all pairs in an STS must be nonnegative.

The total over one copy of the distance interval is negative. The four partial sums are

| Distances | Sum |
|---|---:|
| $1,\ldots,x$ | $-10x^2-4x$ |
| $x+1,\ldots,5x+1$ | $-16x^2-8x-1$ |
| $5x+2,\ldots,7x+2$ | $16x^2+12x+2$ |
| $7x+3,\ldots,9x+1$ | $10x^2-x-2$ |

They add to $-x-1$. Since every undirected distance occurs in exactly $v$ pairs, the total weight is $-v(x+1)<0$, a contradiction.

## Reproduction

Run `python3 -B verify_18x3.py`. For $1\le x\le12$ the program finds ordinary or hooked Skolem pairings independently, develops all blocks including the short orbit, counts all pairs, measures the actual minimum covering span and checks the weight of every admissible triple up to translation. It also checks the successor displacements and the total edge weight for $1\le x\le512$. The upper proof and the two pairing existence theorems supply the unbounded result.


## Relation to prior work

Blackburn and Etzion's Theorem 12 develops hooked Skolem pairs to obtain a cyclic window of length $(v+3)/4$ on an infinite progression with $v\equiv1\pmod6$. Their Question 5 asks for the asymptotic upper limit across all admissible orders. Rosa's cyclic triple systems and the literature on (hooked) Rosa sequences already handle the distinguished short orbit and cyclic pair coverage for orders $6m+3$. The objective here is the exact block-free window length. A targeted search of these papers and of cyclically good sequencings, the constant $5/18$, and orders 39 and 57 located no earlier statement of this exact progression. The established ingredients have their own prior attributions. [Blackburn and Etzion, Theorem 12 and Question 5](https://arxiv.org/abs/2001.09103) · [Rosa, 1966](https://dml.cz/handle/10338.dmlcz/126614) · [Indecomposable Skolem and Rosa sequences](https://ajc.maths.uq.edu.au/pdf/21/ocr-ajc-v21-p3.pdf#page=7)
