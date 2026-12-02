# A certified interval for rectangular L-tromino entropy

Write $B(w,t)$ for the number of tilings of a $w$-by-$t$ rectangle by unit L trominoes in all four orientations. A closed rectangle permits no tile to extend outside it. With natural logarithms per lattice site, let $h=\sup_{6\mid K,\ K>0}\log B(K,K)/K^2$. The width-22 certificates give
$$
\frac{\log(2^{24}\,4456079583/4267151850)}{66}
\ \le h\le\
\frac{\log(58162192/67600)}{22}.
$$
In particular $0.25270<h<0.30716$. The rectangular constant gives growth rates $3h$ and $3h/2$ for the stretched and symmetric regions. [Growth theorem](../GROWTH.md)

## Lower bound from closed rectangles

For a strip of width $w$, a mask specifies which of the $w$ cells of the current column are already occupied from the preceding column. Let $M_{ji}$ count ways to fill the remaining cells and arrive at mask $j$ in the next column from incoming mask $i$. Vectors are column vectors. Then $(M^t e_0)_0=B(w,t)$, because both ends have the empty mask.

The verifier starts with $2^{48}e_0$. After each of $3r$ transfers it rounds the vector down by a common power-of-two shift. Thus the final nonnegative integer vector $v$ satisfies $v\le 2^{48} M^{3r}e_0$. It explicitly checks $v_0>0$. It makes three more transfers, always rounding down, and retains the sum $s$ of the three shifts. The resulting vector $u$ satisfies $2^s u\le M^3v$. With zero coordinates of $v$ omitted from the minimum,
$$c=2^s\min_{i:v_i>0}\frac{u_i}{v_i}\quad\Longrightarrow\quad M^3v\ge cv.$$
Iterating this componentwise inequality yields $B(w,3r+3j)\ge(v_0/2^{48})c^j$. For each positive closed count $B(w,t)$, copies of that rectangle tile a square whose side is a common multiple of $6,w,t$. Independent choices in the copies imply $h\ge\log B(w,t)/(wt)$. Sending $j$ to infinity gives $h\ge\log c/(3w)$. For $w=22,r=24$ the three final shifts sum to 24 and the minimum ratio is $4456079583/4267151850$.

## Upper bound from cut rectangles

Cut a fully tiled square horizontally into strips of width $w\ge2$. Each tile crossing a cut leaves a singleton on one side and a horizontal dimer on the other. No tile reaches two cuts. Mark fragments and their locations. These data recover every original tile: the cell directly across a cut from a singleton belongs to its unique partner dimer. Independently allowing fragments on the top and bottom edges of every strip, including the exterior ones, enlarges the collection of configurations.

Give each singleton weight $p/q$ and each dimer weight $q/p$. A configuration induced by an original tiling has total weight one across all strips. Let $C$ be the resulting single-column integer transfer, scaled by $(pq)^2$. At each of the two edges and at each step, the integer factor is $pq$ if no new fragment starts, $p^2$ for a singleton, and $q^2$ for a dimer. The latter occupies both the current edge cell and the next-column edge cell. The ordinary tile transfer is applied between reserving the current cells and checking that the outgoing tile bits do not clash with the dimer tips. Finite strip sums with closed left and right ends are $(C^t e_0)_0/(pq)^{2t}$.

The warmup produces a strictly positive integer vector $v$, after which a full exact step gives $b=\max_i\lceil(Cv)_i/v_i\rceil$. Thus each length-$t$ strip has total weight at most $v_0(b/(pq)^2)^t$ by iteration, since $e_0\le v$. For any fixed $6\mid k$, take a square of side $K$ running through multiples of $k$ and $w$. Independent $k$-squares give the lower count $B(k,k)^{K^2/k^2}$. Independent cut strips give the upper count $[v_0(b/(pq)^2)^K]^{K/w}$. Divide logarithms by $K^2$ and let $K\to\infty$, then take the supremum over $k$. This proves $h\le\log(b/(pq)^2)/w$. For $w=22,p=13,q=20$, a twenty-step warmup gives $b=58162192$ and $(pq)^2=67600$.

## Integer and geometry verification

Run the following command from this directory with Python 3.11 or newer and a C++17 compiler supporting unsigned 128-bit integers. The program compiles in a temporary directory and runs the width-22 certificates. The optional flag `--geometry-only` runs the small-matrix checks.

~~~sh
python3 verify.py
~~~

The geometric check enumerates unit L tiles one at a time by selecting the first unfilled current cell, trying both adjacent rows and all allowed tips, and testing overlaps. It independently constructs every entry of the closed and weighted-cut matrices for widths 2 through 7 at three weight ratios. The optimized transfer instead uses blocks spanning one, two, or three consecutive rows, with weight two on the $2$-by-$3$ rectangle filled by two tiles. This is Reid's row-profile calculation rotated by a quarter turn. [Reid, *Parity and tiling by trominoes*](https://ajc.maths.uq.edu.au/pdf/40/ajc_v40_p115.pdf)

To see that the block list covers all widths, put an edge between two adjacent row indices for each new L tile. Two tiles cannot occupy the same pair of rows, as each uses three of its four cells. Two consecutive edges can share a row only if both tiles use a single cell there, one in each column. Each of their other rows is then filled in both columns and cannot meet a further edge. The component is the full three-row block in one of its two orientations. An isolated edge gives exactly one of the four L shapes, and an isolated row must have an occupied incoming cell and an empty outgoing cell. Reading these disjoint components in row order is unique.

For a fixed output profile, each partial parse uniquely determines its input bits on processed rows; the remaining bits are copied. The prefix options comprise a skip, four one-tile blocks and two fillings of the three-row block. At each processed length the possible words are prefix-free over these seven options, since every option advances at least one row. Hence a step, including its intermediate prefix accumulators, increases the largest entry by a factor at most $7^w$. The two weighted edge operators together add a factor at most $(p^2+pq+q^2)^2$ after summing over both edges and dimer choices. The lower calculation stays below $2^{48}7^{22}$ per transfer, and its ratio cross-products stay below $2^{96}$. The upper calculation stays below $2^{42}7^{22}(24^2+24^2+24^2)^2<2^{126}$, also leaving room for the ceiling division. Thus the 128-bit arithmetic is exact. The outward five-place decimals are additionally checked using rational Taylor series bounds for the exponential.

## Comparison with published estimates

Moore's Section 5 gives $h\ge0.1676508\ldots$ from the width-five right-tromino strip and $h\le(\log4)/3\approx0.46210$ from the four orientations. The two width-22 bounds improve both numbers printed there. Froböse, Bonnemeier and Jäckle report fixed-edge strip values through width 16, including 0.2325368 at width 12 and 0.2436270 at width 16. Their periodic widths through 18 give the bulk estimate $0.27693150\pm0.00000005$. In their Eq. (2.5) they estimate this uncertainty from the variation among the last five widths. The estimate lies inside the certified interval and supplies much greater empirical precision. No proof of the extrapolation error, of equality with this particular closed-square limit, or of a worldwide best certificate is asserted here. [Moore, Section 5](https://arxiv.org/abs/math/9905012) · [Froböse, Bonnemeier and Jäckle, Table 1 and Eq. (2.5)](https://doi.org/10.1088/0305-4470/29/3/005) · [Stilck, Serra and Dantas, Table II](https://arxiv.org/abs/2302.13725)
