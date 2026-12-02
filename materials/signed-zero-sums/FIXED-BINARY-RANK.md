# Signed zero sums with a fixed number of binary coordinates

Fix $s\ge1$. For $G=C_2^s\oplus C_3^r$, let $D_\pm(G)$ be the smallest length forcing a nonempty signed zero sum. As $r\to\infty$,
$$
D_\pm(G)=r+s\log_3 r+O_s(1).
$$
The constant implicit in the bounded error may depend on $s$. The argument gives an explicit finite constraint on the dimension of the ternary kernel. Perez-Lavin studied these mixed groups, including finite ranks and constructions that give the lower bound below. The complete formula when $s=1$ has already appeared. The upper bound here uses the finite-field character method; a closely related application to the ordinary Davenport constant with growing binary rank is due to Liu. The odd-distance representation and rank bound also have predecessors in graph capacity. [Perez-Lavin](https://doi.org/10.13023/etd.2021.059) · [Exact binary-rank-one precedent](RANK-ONE-PRIOR.md) · [Liu](https://arxiv.org/abs/2610.38447) · [Alon and Lubetzky](https://cims.nyu.edu/~eyal/papers/xor4.pdf)

## Finite upper bound

Suppose a sequence of length $n$ has no nonempty signed zero sum. Form the $r$-by-$n$ ternary coordinate matrix, and write $t$ for its nullity. Then $n-r\le t$. Choose a basis of its kernel as the rows of a $t$-by-$n$ matrix $M$; denote its columns by $v_i$. Each vector $x\in\mathbb F_3^t$ encodes one kernel word with entries $x\cdot v_i$. Each ternary entry has a unique representative in $\{0,1,-1\}$, so the binary coordinates of its signed sum are the parity flags
$$
f_j(x)=\sum_{i=1}^n b_{ji}\mathbf1_{\{x\cdot v_i\ne0\}}\quad(1\le j\le s).
$$
Here $b_{ji}$ is binary coordinate $j$ of sequence term $i$. The flags vanish simultaneously precisely at $x=0$.

Take the character values in $\mathbb F_4$ with a primitive cube root $\omega$. Put $\chi_v(x)=\omega^{v\cdot x}$. In characteristic two $\mathbf1_{\{x\cdot v\ne0\}}=\chi_v(x)+\chi_{-v}(x)$. Thus $\prod_{j=1}^s(1+f_j(x))=\delta_0(x)$ has character frequencies expressible as sums of at most $s$ of the signed $v_i$. Repeated indices can be combined into a single signed or zero coefficient over $\mathbb F_3$. On the other hand $\delta_0(x)=\sum_{v\in\mathbb F_3^t}\chi_v(x)$: for $x\ne0$ the character values cancel in equal triples, and at $x=0$ the sum is the odd integer $3^t$, hence one in this field. The characters are linearly independent by the same orthogonality identity. Consequently every vector of $\mathbb F_3^t$ has a representation using at most $s$ distinct columns of $M$, with coefficients $\pm1$. Counting all representations gives
$$
3^t\le\sum_{j=0}^{\min(n,s)}2^j\binom nj.
$$
In coding terminology this says that the linear code with parity-check matrix $M$ has covering radius at most $s$. The counting bound is the classical sphere-covering bound. [Covering codes and syndrome representations](https://sites.bu.edu/~mark/files/2018/02/78-covering-radius.pdf)

All $2^n$ subset sums of the sequence are different, so $n\le s+r\log_2 3$. For fixed $s$ the displayed volume is $O_s(n^s)$. Hence $n-r\le t\le s\log_3 r+O_s(1)$.

## Lower bound

In one binary coordinate and $u$ ternary coordinates the previously known simplex construction yields a sequence of length $u+k$ for every positive $k$ with $(3^k-1)/2-k\le u$. In particular this gives $u+\log_3 u-O(1)$ elements. Split the $r$ ternary coordinates as equally as possible among $s$ direct summands, each with a separate binary coordinate. Concatenate the sequences in the summands. A vanishing sum would vanish on every summand, so the concatenation is still free of signed zero sums. Its length is at least $r+s\log_3 r-O_s(1)$. Adding one to the maximum possible length yields the claimed asymptotic for $D_\pm$. [Construction and prior sources](RANK-ONE-PRIOR.md)

## Independent check of the cardinality bound

For each word $c$ of the ternary kernel take the binary-valued function
$$
P_c(y)=\prod_{j=1}^s\left(1+\sum_i b_{ji}\mathbf1_{y_i\ne c_i}\right).
$$
On the kernel these functions are the $3^t$ distinct point indicators, hence linearly independent. On the full ternary cube each function is a linear combination of products depending on at most $s$ coordinates. A single ternary coordinate has a basis consisting of the constant and two nonconstant indicators. Products of these bases show that the dimension of the relevant space is exactly $\sum_{j\le\min(n,s)}2^j\binom nj$. This proves the same finite inequality independently and explains the connection to rank bounds for graph products. The character proof additionally identifies the covering property of the actual code. [Haemers' rank method](https://doi.org/10.1109/TIT.1979.1056027)

The lower-bound construction and the Fourier and rank methods have earlier sources. The project has independently checked the two upper-bound derivations. The leading coefficient is a short consequence of those methods. Priority of this precise mixed-group consequence and external peer review remain unconfirmed. [Literature audit](FIXED-RANK-SOURCES.md)
