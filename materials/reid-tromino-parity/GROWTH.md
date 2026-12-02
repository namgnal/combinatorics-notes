# Growth rates for stretched L-tromino tilings

Let $L_{m,n}$ be a $2m$-by-$2n$ rectangle with its lower-right $m$-by-$n$ quadrant removed. All tiles are unit L trominoes. Write $T(m,n)$ for its number of tilings, $R(n)=T(n,n)$, and $S(n)$ for the number of tilings of $L_{n,n}$ fixed by reflection in its diagonal. Let $B(a,b)$ count tilings of an $a$-by-$b$ rectangle, and set

$$
h=\sup_{6\mid k,\ k>0}\frac{\log B(k,k)}{k^2}.
$$

**Theorem.** With natural logarithms and with both dimensions tending to infinity independently,

$$
\lim_{\min(m,n)\to\infty}\frac{\log T(m,n)}{mn}
=\lim_{n\to\infty}\frac{\log R(n)}{n^2}=3h,
\qquad
\lim_{n\to\infty}\frac{\log S(n)}{n^2}=\frac{3h}{2}.
$$

Reid asked about both existence and exact values after Proposition 3.20 on pp. 128–129. The theorem establishes existence and identifies all three limits in terms of one rectangular counting constant. An independent exact evaluation of $h$ remains open here. [Reid, *Parity and tiling by trominoes*, pp. 128–129](https://ajc.maths.uq.edu.au/pdf/40/ajc_v40_p115.pdf#page=14)

Earlier work on angular trimers studied this same tile on rectangular strips. Froböse, Bonnemeier and Jäckle (1996) reported the extrapolated bulk value 0.27693150 and included fixed-boundary strip data. Moore (1999) gave rectangle generating functions and rigorous entropy bounds. Reid already supplied the forced diagonal and the extension used below. The contribution here is the joint stretched-L limit and its exact relation to the symmetric limit. A targeted search on 2026-12-02 found no earlier proof of these specific relations. The numerical bulk estimate has not been identified with $h$ by this proof. [Froböse, Bonnemeier and Jäckle (1996)](https://doi.org/10.1088/0305-4470/29/3/005) · [Moore, §5](https://arxiv.org/abs/math/9905012) · [Source and verification notes](REVIEW.md)

## Rectangles give an upper bound

A $2$-by-$3$ rectangle admits two tilings. Thus $h\geq(\log 2)/6>0$. Looking at the first uncovered cell in row-major order gives at most four possible placements, and every tiling of a square uses $k^2/3$ tiles. Consequently $h\leq(\log 4)/3$.

For any tileable $a$-by-$b$ rectangle, choose a common multiple $K$ of $6,a,b$. Tile a $K$-by-$K$ square by congruent copies of the rectangle and choose a tiling of each copy independently. Then

$$
\frac{\log B(a,b)}{ab}\leq\frac{\log B(K,K)}{K^2}\leq h.
$$

Two copies of $L_{m,n}$, with one rotated by $180^\circ$, form a $3m$-by-$2n$ rectangle. This follows by stretching a tiling of a $3$-by-$2$ rectangle by two unit L trominoes. Independent choices inside the two copies give $T(m,n)^2\leq B(3m,2n)$. For all sufficiently large dimensions $T(m,n)>0$ by Reid’s Proposition 3.20, so

$$
\frac{\log T(m,n)}{mn}\leq 3h.
$$

## Packing squares into the L gives the matching lower bound

Fix a positive multiple $k$ of six. For sufficiently large $m,n$, write
$m=qk+r$ and $n=pk+s$, with $4\leq r,s\leq k+3$. Split each of the three $m$-by-$n$ quadrants using column widths $k,\dots,k,r$ and row heights $k,\dots,k,s$. In each quadrant, put the residual $r$ columns and $s$ rows next to the common reentrant corner. The three residual $r$-by-$s$ rectangles together form a copy of $L_{r,s}$. Their union is tileable by Reid’s Proposition 3.20. The remaining pieces are:

- $3pq$ squares of side $k$.
- Rectangles of dimensions $k$ by $s$ and $r$ by $k$.

Every integer $d\geq 2$ is a sum of twos and threes. As $k$ is divisible by both, a $k$-by-$d$ strip can be tiled by $2$-by-$3$ rectangles in either orientation, and hence by L trominoes. Fix fillings of the strips and the residual L region. Independent fillings in the large squares give

$$
T(m,n)\geq B(k,k)^{3pq}.
$$

For fixed $k$, $q/m\to 1/k$ and $p/n\to 1/k$ as $\min(m,n)\to\infty$. Thus the lower limit is at least $3\log B(k,k)/k^2$. Taking the supremum proves the claimed limit for $T$. The assertion for $R$ follows by setting $m=n$.

## Symmetric tilings have half the exponential rate

Label the diagonal cells $(i,i)$ for $0\leq i<t$. In a reflection-fixed tiling of $L_{t,t}$, the tile containing $(i,i)$ must itself be reflection-fixed. Its other two cells are either $(i-1,i),(i,i-1)$ or $(i+1,i),(i,i+1)$. The first option is outside at $i=0$ and overlaps its predecessor for each later $i$. Hence every diagonal tile is forced, including the final one at the notch. Removing these $t$ tiles separates the two sides of the diagonal: any edge-connected path of cells from $x<y$ to $x>y$ would have to visit a diagonal cell. There is one tile shape in each of four orientations, and distinct tilings of one side give distinct reflected completions on the entire L. Keeping the forced tiles, the two sides can also be filled independently, giving

$$
S(t)^2\leq R(t).
$$

For the reverse exponential bound, fix $k\geq 5$ with $\gcd(k,6)=1$. Reid’s Proposition 3.17 gives a symmetric tiling at every size at least five. Take one symmetric tiling at size $t\geq 5$ as a coarse template. Among its $t^2$ tiles, exactly $t$ are fixed by the reflection: a fixed set of three cells must contain a fixed cell, and every diagonal cell has its own forced tile. The others occur in $(t^2-t)/2$ pairs. Inflate the template by a factor of $k$. For each pair choose any of the $R(k)$ tilings of the first enlarged tile and reflect it into its mate. Fill each of the $t$ enlarged fixed tiles with a symmetric $k$-tiling, transported by its grid isometry. Independent choices give distinct tilings, so

$$
S(tk)\geq R(k)^{(t^2-t)/2}.
$$

For every large $n$, choose the largest $t\leq n/k$ satisfying $tk\equiv n\pmod 6$. Such a $t$ exists since $k$ is coprime to six, with $0\leq n/k-t<6$. The extension pictured in Reid’s Proposition 3.17 gives $S(u+6)\geq S(u)$ for $u\geq 5$. Apply it repeatedly to get $S(n)\geq S(tk)$. For each fixed $k$ this yields

$$
\liminf_{n\to\infty}\frac{\log S(n)}{n^2}\geq\frac{\log R(k)}{2k^2}.
$$

Taking $k\to\infty$ through integers congruent to one modulo six gives the lower bound $3h/2$ from the result for $R$. The inequality $S(n)^2\le R(n)$ gives the same upper bound.
