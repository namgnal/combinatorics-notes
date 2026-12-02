# Exponential lower bounds for the cyclic count of binary words avoiding abelian fourth powers

Let $a(n)$ be the number of binary strings $w$ of length $n$ for which $w^\omega$ contains no four consecutive abelian-equivalent blocks of common length $p$ with $1\le p<n$. Strings have a distinguished first position, as in OEIS A334831. Write
$$
r=\frac{3\sqrt6+5}{13\sqrt6+22},\qquad B=2^r=1.17229900243886\ldots.
$$
For every $0<\varepsilon<B-1$ and all sufficiently large integers $N$, there is an $n\in[(1-\varepsilon)N,N]$ with $a(n)\ge(B-\varepsilon)^n$. In particular,
$$
\limsup_{n\to\infty} a(n)^{1/n}\ge B,
\qquad
\liminf_{N\to\infty}\left(\sum_{n\le N}a(n)\right)^{1/N}\ge B.
$$
This gives a lower bound in every sufficiently large window of fixed relative width. Existence at each exact length apart from 8 remains open in the cited work. [Peltomäki–Whiteland, §6, printed preprint pp. 15–16](https://arxiv.org/pdf/2006.06307#page=16) · [OEIS A334831](https://oeis.org/A334831)

## Periods and substitutions

A finite $w$ is cyclically abelian-fourth-power-free in the stated sense if and only if $w^3$ is abelian-fourth-power-free as a linear word. For one direction, any abelian fourth power fitting in $w^3$ has period at most $3|w|/4<|w|$. For the other, let $n=|w|$ and suppose $w^\omega$ has four consecutive blocks of the same Parikh vector and common length $p<n$. If $p>n/2$, consider their five boundary positions modulo $n$ in reverse order. Four successive clockwise arcs of length $n-p$ then connect them. Each complementary block has Parikh vector equal to that of $w$ minus that of one original block, and all four vectors agree. Thus there is a violation of period at most $n/2$. Its length is at most $2n$ and a translate starting in the first copy of $w$ fits in $w^3$. This is also the fourth-power specialization of the complement-period reduction in Lemma 2.7 of Peltomäki and Whiteland. [Lemma 2.7 and Proposition 3.3](https://arxiv.org/pdf/2006.06307#page=4)

Currie's abelian-fourth-power-free substitution has images $\theta_0(0)=\{0001\}$ and $\theta_0(1)=\{011,101\}$. This means **every** choice of images of a linearly abelian-fourth-power-free word is linearly abelian-fourth-power-free. Let $\theta_1$ interchange the two input letters before applying $\theta_0$. If $U\in\theta_i(w)$, then $U^3\in\theta_i(w^3)$ by repeating the same choices in each copy. The preceding characterization shows that both multivalued substitutions preserve cyclic avoidance for every permitted choice. [Currie, Example 2 and Theorem 1](https://doi.org/10.1016/j.tcs.2004.02.005)

All three codewords form a prefix code, and each codeword determines the originating letter under either fixed substitution. Therefore images from distinct inputs or different choice lists are distinct. Begin with a family of $2^e$ strings each having $z$ zeros and $o$ ones. One substitution step updates these parameters exactly by
$$
T_0(z,o,e)=(3z+o,z+2o,e+o),\qquad
T_1(z,o,e)=(z+3o,2z+o,e+z).
$$

## One sequence of lengths

Start from the single-letter word $0$, which qualifies because there is no positive period below 1. Perform $k$ steps of $T_1$, followed in order by $T_0,T_1$. Let $N_k$ and $E_k$ be the final length and third parameter. This yields $a(N_k)\ge2^{E_k}$ for every $k\ge0$.

The upper $2\times2$ block of $T_1$ has eigenvalues $1\pm\sqrt6$ and right Perron vector $(\sqrt6,2)$. The leading eigenvector of the full matrix $T_1$ is $(\sqrt6,2,1)$, since the third coordinate transforms as $e+z$. The initial nonnegative vector has nonzero projection on that eigendirection. The two final steps send it to
$$
(3\sqrt6+2,\sqrt6+4,3)
\quad\hbox{and then}\quad
(6\sqrt6+14,7\sqrt6+8,3\sqrt6+5),
$$
respectively. Therefore $E_k/N_k\to r$. The first few code generations can also be counted without matrices. [Independent integer and enumeration checker](verify_cyclic_fourths.py)

## Lengths in a moving window

First take the single cyclic word $h_0^m(0)$, choosing the deterministic images $h_0(0)=0001$, $h_0(1)=011$ from $\theta_0$. Its zero/one vector is $M_0^m(1,0)^{\mathsf T}$ for $M_0=\left(\begin{smallmatrix}3&1\\1&2\end{smallmatrix}\right)$. From this seed perform $T_1^k$ and the same two final steps. Denote the output length and exponent by $N_{m,k},E_{m,k}$. Put $\lambda_0=(5+\sqrt5)/2$ and $\lambda_1=1+\sqrt6$. There is a constant $c>0$, independent of $m,k$, such that
$$
N_{m,k}=c\lambda_0^m\lambda_1^k(1+o(1)),
\qquad E_{m,k}/N_{m,k}=r+o(1)
\quad(\min(m,k)\to\infty).
$$
Indeed the normalized powers of $M_0$ converge to a positive rank-one projection. The normalized powers of $T_1$ converge to the projection onto $(\sqrt6,2,1)$ because the two remaining eigenvalues $1-\sqrt6,1$ are smaller in modulus than $\lambda_1$. The projection's coefficient on every nonzero nonnegative zero/one input is positive by positivity of the upper $2\times2$ block. Multiplying the convergent matrix powers and then applying the fixed final steps proves both limits uniformly for all sufficiently large $m,k$.

The ratio $\log\lambda_0/\log\lambda_1$ is irrational. Otherwise positive powers of $\lambda_0,\lambda_1$ would be the same number in $\mathbb Q(\sqrt5)\cap\mathbb Q(\sqrt6)=\mathbb Q$. No positive power of either is rational, as its real quadratic conjugate has strictly smaller absolute value. To see the consequence, fix a positive tolerance $\delta$. The residues of $m\log\lambda_0$ modulo $\log\lambda_1$ are dense for $m$ beyond any given bound. Finitely many of those $m$ thus form a $\delta$-net. For all sufficiently large $N$, some such $m$ and a sufficiently large integer $k$ make $\log(c\lambda_0^m\lambda_1^k)$ within $\delta$ of $\log N-3\delta$. Starting both exponents sufficiently far out bounds the error in $\log N_{m,k}$ by $\delta$. We obtain $e^{-5\delta}N\le N_{m,k}\le N$. By first taking $\delta$ small and the exponent cutoffs large, this is the claimed interval, and $E_{m,k}/N_{m,k}$ is sufficiently close to $r$ to give the stated lower count. Letting $\varepsilon\downarrow0$ gives the cumulative bound.

## Sources and scope

Peltomäki and Whiteland explicitly pose a quantitative lower-bound problem for these *cyclic* counts at the end of their 2020 paper. Their Proposition 3.3 gives cyclic preservation for single-valued morphisms; the $w^3$ test handles all the choices from a multivalued substitution here. Currie proved exponential growth of the ordinary linear avoidance language in 2004. Currie, Mol, Rampersad and Shallit later proved an all-length lower bound $\Omega(1.172^n)$ for the linear counts with the same two substitutions and optimized finite compositions. The growth mechanism and the approximate linear rate are therefore established prior work. The argument here transfers independent choices to periodic words and establishes a quantitative moving-window conclusion for A334831. A search for A334831, cyclic abelian fourth powers, exponential growth and the authors located the 2020 question and the cited results for linear words. An earlier cyclic estimate under other terminology remains possible. [Cyclic question](https://doi.org/10.1016/j.aam.2020.102095) · [Linear composition result, Theorem 2 and §4](https://arxiv.org/pdf/2111.07857#page=9) · [Currie’s substitution](https://doi.org/10.1016/j.tcs.2004.02.005)

Run `python3 -B verify_cyclic_fourths.py` with the standard library. It compares direct cyclic testing to the triple test for every binary string of lengths 1 through 14, checks the counts against A334831, expands three short substitution schedules with independent choices, and certifies $B>1.17229$ using exact integer powers.
