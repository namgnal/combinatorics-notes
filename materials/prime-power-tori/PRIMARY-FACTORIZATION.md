# Removing a sufficiently tall prime-power component exactly

Write $\tau(m,n)$ for the toric no-three-in-line maximum. Let $p$ be prime, $a\ge1$, $w\ge2$, and $p\nmid wN$. Define
$$
d(p,a)=\begin{cases}2a-2,&p=2,\\3a-2,&p\text{ odd}.\end{cases}
$$
If $s=\tau(w,N)$, then
$$
\boxed{\quad\tau(p^aw,p^bN)=p^a s\qquad
(b\ge d(p,a)+\lceil\log_p s\rceil).\quad}
$$
The other torus may have height $N=1$. Its size is at least 2 because $w\ge2$, hence $s\ge2$. A sufficiently tall component therefore contributes its full horizontal size as a multiplicative factor even if the other components have short second coordinates.

Skotnica’s 2016 bachelor’s thesis, introduction, printed p. 4, explicitly asks whether the upper bound $2z$ is attained at every width and asks for the first height attaining it. The factorization below answers the existence question affirmatively. The first attaining height is a divisor of the explicit $L(z)$ below and can be computed by finite enumeration. We give no closed formula for that first height. [Thesis, introduction, p. 4](https://dspace.cuni.cz/bitstream/handle/20.500.11956/83781/BPTX_2015_1_11320_0_410101_0_174164.pdf?sequence=1#page=8)

## A local graph with controlled difference valuations

There is a graph $H=\{(x,h(x)):x\in\mathbb Z_{p^a}\}$ in $\mathbb Z_{p^a}\times\mathbb Z_{p^{d(p,a)}}$ with no collinear triple and
$$v_p(h(x')-h(x))\ge v_p(x'-x)\qquad(x'\ne x),$$
with zero valuation recorded as $+\infty$. For odd $p$, use $h(x)=\sum_j p^{3j}([x_j^2]_p+px_j)$ where the $x_j$ are base-$p$ digits. Multiplying the second coordinate by $p$ embeds this graph as the zero layer in the [prime-power construction](README.md); the valuation property follows from its first-difference formula.

For $p=2$ use $h(x)=\sum_{j=0}^{a-2}2^{2j}x_j\pmod{2^{2a-2}}$, the empty sum for $a=1$. The difference from a pair first differing at digit $j$ has vertical valuation $2j$ for $j<a-1$ and is zero for $j=a-1$. In any triple choose two points agreeing at the first digit $j$ where all three are not identical; this pair differs first at some $k>j$. From one of this pair, the displacement to the singleton has horizontal valuation $j$, and the displacement to its partner has valuation $k$. If they generated a cyclic group, the second displacement would have to be a multiple of the first, by a scalar of valuation $k-j$. The product's vertical valuation would be $2j+k-j=j+k<2k$ and $j+k<2a-2$, contradicting the partner difference in both cases. The graph is therefore a cap.

## Upper bound and construction

Use CRT to write the torus as $G_0\times G_p$ where $G_0=\mathbb Z_w\times\mathbb Z_N$ has order coprime to $p$ and $G_p=\mathbb Z_{p^a}\times\mathbb Z_{p^b}$. In any fixed local horizontal fiber $x\bmod p^a$, the projections to $G_p$ all lie on a vertical cyclic subgroup coset. If the fiber contains at least three points, its projection to $G_0$ has distinct points: a repeated projection together with any third point lies on a cyclic subgroup coset in $G_0$, and the product with the local cyclic group stays cyclic by coprimality. The same reasoning rules out three collinear points in the projected set. Thus the fiber has at most $s$ points. Fibers of size at most two obey this bound as $s\ge2$. Summing proves $\tau(p^aw,p^bN)\le p^a s$ without any assumption on $b$. The corresponding coprime product upper bound for square tori already appears in Kurz, Lemma 4.1. The rectangular estimate uses the same fiber argument; the matching construction at a prescribed vertical threshold supplies the equality here. [Kurz, *Caps in $\mathbb Z_n^2$* (2009)](https://doi.org/10.55630/sjc.2009.3.159-178)

For the reverse inequality take a cap $B$ of size $s$ in $G_0$, put $M=\lceil\log_p s\rceil$, and give each $u\in B$ a different tag $t_u\in[0,p^M-1]$. It suffices to construct at $b=M+d(p,a)$ and apply monotonicity of $\tau$ with height under divisibility at larger $b$. Use the following $p^a s$ points in the product:
$$
\bigl(u,(x,t_u+p^M h(x))\bigr)\qquad(u\in B,\ x\in\mathbb Z_{p^a}).
$$
Three different $u$ already violate collinearity in $G_0$. Three points with the same $u$ form a translated copy of a triple of the locally embedded graph $H$. In the remaining case, base at a point whose tag is repeated. Let $U$ be the displacement to the other point with this same tag and $V$ that to the third point, considering their local components. With $j=v_p(U_x)<a$, one has $v_p(U_y)\ge M+j$ or $U_y=0$, while $v_p(V_y)<M$. Hence $V$ cannot be a multiple of $U$. If $U=cV$, then $v_p(c)\ge j+1$, contradicting the horizontal coordinate when $U_y\ne0$. When $U_y=0$ the condition on $c$ instead is $v_p(c)\ge b-v_p(V_y)\ge d(p,a)+1\ge a$, again impossible. The last inequality includes $a=1,p=2$. Thus the local anchored differences generate a noncyclic group, as needed.

The same two-tag construction with the base a pair of labels and no $G_0$ proves $\tau(p^a,p^{d(p,a)+1})=2p^a$. A triple in this two-tag case can only have two equal tags or three equal tags, precisely the cases handled above. Skotnica already proved the full binary specialization $\tau(2^a,2^{2a-1})=2^{a+1}$ in Theorem 3.20 of his 2016 thesis and listed it again in his October 24, 2019 seminar. [Thesis, Theorem 3.20](https://dspace.cuni.cz/bitstream/handle/20.500.11956/83781/BPTX_2015_1_11320_0_410101_0_174164.pdf?sequence=1#page=32) The local binary graph above gives a proof and supplies the valuation property required in the mixed-primary argument. [Author’s handout, p. 2](https://kam.mff.cuni.cz/~dsemweb/1920/skotnica.handout.pdf#page=2) · [Author’s seminar slides](https://kam.mff.cuni.cz/~dsemweb/1920/skotnica.slides.pdf) For odd $p$ the exponent is $3a-1$. The sharp column bound itself is classical. [Skotnica's Theorem 3 and Table 1](https://arxiv.org/pdf/1901.09012#page=2) · [Misiak et al., Theorem 1.1](https://doi.org/10.1016/j.disc.2015.08.006)

## An explicit smaller period and full saturation at every width

For $z\ge2$ put
$$
L(z)=\prod_{p^a\parallel z}p^{d(p,a)+\lceil\log_p(2z/p^a)\rceil}.
$$
Then $\tau(z,n)=\tau(z,\gcd(n,L(z)))$ for every $n$, and $\tau(z,L(z))=2z$. For example, $L(6)=216$ before separately exploiting knowledge of the smaller exact period 108. At $z=2p$ with $p\ge5$ prime, the exhibited successive construction can already use height $2p^2$: the binary seed on $2\times2$ consists of all four points, so adding the odd prime takes $M=1$. In particular $\tau(2p,2p^2)=4p$.

To prove the period identity, first discard primes of $n$ not dividing $z$ by Skotnica's Lemma 11. For a prime $p\mid z$ with $z/p^a\ge2$, changing its vertical exponent from above the displayed threshold to exactly that threshold preserves $\tau$: the other torus has capacity $s\le 2z/p^a$ by vertical fibers and the factorization applies at both heights. Successively truncate all coordinates. If $z$ itself is a prime power, the threshold gives maximal size $2z$ by the two-tag construction, which also persists at larger heights. For saturation at $n=L(z)$, remove one prime at a time by the factorization. At each later step the remaining width only decreases, so the original other prime exponents continue to exceed their required thresholds. The last prime-power width attains its two-per-column maximum. Thus the result also supplies a constructive full cap at every width, and on every positive multiple of such a height. If $n_{\min}$ is the first attaining height, the period identity gives $\tau(z,\gcd(n_{\min},L(z)))=2z$. Minimality therefore implies $n_{\min}\mid L(z)$.

Skotnica's general periodicity argument was existential; his explicit saturation theorem applies to prime-power widths. The source audit found no earlier all-width primary factorization in this rectangular projected-line setting. The [independent digit compression argument](ALL-WIDTH-PERIOD.md) gives another effective period and preserves the whole collinearity structure of an arbitrary finite list, a stronger structural assertion of a different kind. [Original paper](https://doi.org/10.1016/j.disc.2019.111611) · [Fowler et al., toric line definition](https://arxiv.org/abs/1203.6604) · [Multiprime construction checker](verify_saturation.py)

## The first attaining height for an infinite family of composite widths

Suppose $z=p_1\cdots p_r$ is squarefree and its primes are ordered so that
$$p_i\ge 2\prod_{j<i}p_j\qquad (2\le i\le r).$$
Define $H(z)=\prod_{p\mid z,\ p\text{ odd}}p^2$, with one further factor of 2 when $z$ is even. Then
$$\tau(z,n)=2z\quad\Longleftrightarrow\quad H(z)\mid n.$$
In particular the **least** attaining height is exactly $H(z)$. It is $2p^2$ for every width $2p$, $p\ge5$ prime, and $p^2q^2$ for every pair of distinct odd primes $p,q$ with $q\ge2p$. There are such widths with arbitrarily many prime factors, by recursively taking the next prime large enough.

For necessity, the universal bound $\tau(z,n)\le2\gcd(z,n)$ forces $z\mid n$. If $p\mid z$ is odd and $v_p(n)=1$, fix the horizontal coordinate outside the $p$-primary factor. Within any such fiber the other primary factors have joint projection to a vertical cyclic coset, of order coprime to $p$. Thus each fiber has at most $\tau(p,p)=p+1$ points by the same repeated-projection argument as above. This gives $\tau(z,n)\le(z/p)(p+1)<2z$, a contradiction. Hence every odd prime divisor needs vertical exponent at least 2. This necessary divisibility holds for all squarefree widths regardless of the growth condition. [Classical square-prime value](https://doi.org/10.1016/j.disc.2015.08.006)

For sufficiency, begin at width $p_1$. The odd prime case attains $2p_1$ at height $p_1^2$, whereas the binary seed consists of all four points at height 2. At each later stage the existing cap has exactly $2\prod_{j<i}p_j\le p_i$ points. Distinct tags fit in one base-$p_i$ digit, so $M=1$ and the new odd prime, with $d(p_i,1)=1$, needs vertical exponent exactly two. The product construction reaches $2z$ at $H(z)$. Monotonicity under divisibility gives the claim at every multiple.

For any width, the same slice argument gives a necessary condition at each primary factor. If $p^a\parallel z$ and $p^b\parallel n$, global saturation forces $\tau(p^a,p^b)=2p^a$. For $b=a$ Skotnica's square-torus upper bound in Theorem 3.10 of the thesis is strictly below $2p^a$ except for $p^a=2$. Combined with $z\mid n$, this forces $b\ge a+1$ for every primary factor except $2^1$. [Skotnica 2016, Theorem 3.10](https://dspace.cuni.cz/handle/20.500.11956/83781)

The squarefree earliest-height family, including the divisibility bound, has a separate [independent audit](SATURATION-AUDIT.md).
