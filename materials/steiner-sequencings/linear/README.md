# Ordinary block-avoiding Steiner sequencings

Let $L(v)$ be the largest $\ell$ such that some Steiner triple system of order $v$ admits a linear ordering in which every $\ell$ consecutive positions contain no block. For the upper limit over admissible orders we obtain
$$\frac{28}{97}\;\le\;\limsup_{v\to\infty}\frac{L(v)}v\;\le\;\frac3{10}.$$
The lower bound comes from a positive rational template and the Lamken–Wilson decomposition theorem. The upper bound improves the published $1/3$. The exact value requested in Blackburn and Etzion's Question 4 remains open. [Lower bound and exact certificate](FRACTIONAL-LIFT.md) · [Original Question 4](https://arxiv.org/html/2001.09103#S8)

## Integer certificate for the upper bound

Let $m=90$. Partition $[0,1)$ into the half-open cells $I_i=[i/m,(i+1)/m)$ for $0\le i<m$. Give each pair in cells $I_i,I_j$ weight $W_{ij}$ from the supplied symmetric integer matrix. This rule includes two different positions in the same cell. The certificate has the following two properties:
$$\sum_{i,j=0}^{m-1}W_{ij}=-12,\qquad
W_{ij}+W_{ik}+W_{jk}\ge0\quad(0\le i\le j\le k<m,\ k-i\ge27).$$
All entries and all allowed bin triples are checked with exact integer arithmetic. [Pair weights](pair_weights_90.txt) · [Standard-library checker](verify_pair_weights.py)

Put the position numbered $h$ at $h/v$, for $0\le h<v$. If an order is $\ell$-good, the difference of the last and first position of every block is at least $\ell$: an inclusive interval of $\ell$ positions has span $\ell-1$. Suppose $\ell/v\ge 3/10=27/90$. If the first and last occupied cells of a block were at index difference at most 26, the distance between those positions would be strictly less than $27/90$, because the cells are half-open. Thus every block has nonnegative weight.

Write $n_i$ for the number of positions in cell $I_i$. Since $n_i=v/90+O(1)$ with a fixed number of cells, the sum of weights over all unordered pairs of distinct positions is
$$\frac12\left(\sum_{i,j}n_i n_j W_{ij}-\sum_i n_i W_{ii}\right)
=\frac{-12}{2\cdot90^2}\,v^2+O(v).$$
The diagonal subtraction removes identical vertices. Every pair of distinct vertices lies in exactly one block, so the sum over pairs must be nonnegative. Its strictly negative quadratic coefficient rules out $\ell/v\ge3/10$ for all sufficiently large $v$.

Run `python3 verify_pair_weights.py` from this directory to check the certificate. Linear programming was used to find the weights. A separate argument using three classes gives the weaker upper bound $0.314645$ with a short analytic proof. [Three-class argument](THREE-PART.md)
