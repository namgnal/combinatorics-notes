# Fifteen columns are necessary and sufficient in ternary kernel dimension five

With two binary labels, the minimum $g(5)$ in [the two-coordinate theorem](TWO_BINARY.md) is **15**. The 15 columns in [the 15-column seed](seed_5_15.txt) attain this value. The parity and counting inequalities in [the two-coordinate theorem](TWO_BINARY.md) imply that every feasible active support size is odd and at least 13. We exclude 13 using only integer checks in [the certificate checker](verify_five_obstruction.py).

Let the three color sizes of a putative support of size 13 be $(n_1,n_2,n_3)$ in decreasing order, and write $V=\mathbb F_3^5$. There are 121 projective points in $V$. The colored convolution identity in [the two-coordinate theorem](TWO_BINARY.md) gives a multiset on these projective points, each with odd multiplicity. Its total size is $13+2\sum_{i<j}n_i n_j$. Write each multiplicity as $1+2d_P$. The total $e=\sum_P d_P$ is at most two. The only profiles surviving the counting bound are

| Color sizes | $e$ |
|---|---:|
| (6,4,3) | 0 |
| (5,5,3) | 1 |
| (5,4,4) | 2 |

**Restriction from complex characters.** Replace each projective point by both nonzero representatives. Let $S_i$ be the signed set of representatives of color $i$ and let $1_{S_i}$ denote its indicator. Over the integers, the multiset of signed convolution frequencies has multiplicity function
$$M=\sum_i1_{S_i}+\sum_{i<j}1_{S_i}*1_{S_j}
 =1_{V\setminus\{0\}}+2\sum_P d_P1_{\{v_P,-v_P\}}.$$
Take its unnormalized character sum at a nonzero $x\in V$ using a complex primitive third root of unity. Let $w_i=\#\{P\text{ of color }i:x\cdot v_P\ne0\}$. The sum on $S_i$ is $h_i=2n_i-3w_i$. Consequently
$$\sum_i h_i+\sum_{i<j}h_i h_j\in\{-1+4e-6j:0\le j\le e\}.$$
The additional parity requirement is that $w_1,w_2,w_3$ do not all have the same parity, because the three distinct colors in $\mathbb F_2^2$ sum to zero. Together these two conditions leave, respectively, 12, 16 and 26 possible split weights for the nonzero words.

**Positive character sums.** The matrix of the 13 chosen columns generates a ternary linear code $C$ of dimension five. Indeed the columns must span $V$, since a nonzero vector orthogonal to them all would have zero parity label. Its dual $C^\perp$ has no nonzero word of weight at most two, since the columns are nonzero and pairwise projectively distinct. Partition the coordinates of $C$ into the three color classes.

For a ternary split weight $w$ and an index triple $z$, set $P_z(w)=\prod_{i=1}^3K_{z_i}^{(n_i)}(w_i)$, with
$$K_j^{(n)}(a)=\sum_b(-1)^b2^{j-b}{a\choose b}{n-a\choose j-b}.$$
The binomial sum follows by expanding the sum of all complex characters whose frequency has Hamming weight $j$ on a block: each chosen nonzero coordinate contributes $-1$ when the evaluation coordinate is nonzero, and $2$ otherwise. Character orthogonality on the subspace $C$ now gives
$$\sum_{c\in C} P_z(w(c))=243\cdot\#\{d\in C^\perp:w(d)=z\}.$$
In particular the sum is zero when $1\le\sum_i z_i\le2$ and nonnegative for all other indices.

For each color profile, the program supplies an explicit integral polynomial $P=\sum_z\lambda_z P_z$ whose coefficients are nonnegative whenever $\sum_i z_i\ge3$. It checks $P(w)\le0$ for every allowed nonzero split weight and verifies $243\lambda_{000}-P(0)>0$. The preceding identity therefore gives
$$243\lambda_{000}\le\sum_{c\in C}P(w(c))\le P(0)<243\lambda_{000},$$
a contradiction. The margins $243\lambda_{000}-P(0)$ are 486, 1,404 and 676,512 in the order of the table. The highest polynomial degree needed is four. The certificate checker uses exact integer arithmetic and needs no optimization solver.

It follows that no kernel subspace of dimension five can occur in a signed-zero-sum-free sequence of length at most 14 when its binary component has rank two. Together with the eight-column dimension-four construction and the 15-column dimension-five construction, this gives $D_{\pm}(C_2^2\oplus C_3^r)=r+5$ for $4\le r\le9$ and $r+6$ for $10\le r\le17$. With the previous small-rank cases the exact answer is now obtained for every $0\le r\le17$.

~~~sh
python3 verify_five_obstruction.py
python3 lift_two_binary.py
~~~
