# An explicit period for toric no-three-in-line sets of every fixed width

For $z\ge2$ let $\tau(z,n)$ be the largest size of a set in $\mathbb Z_z\times\mathbb Z_n$ meeting every projected primitive integer line in at most two points. Then
$$
\boxed{\quad \tau(z,n)=\tau\bigl(z,\gcd(n,z^{2z-1})\bigr)\quad (n\ge1).\quad}
$$
Consequently $z^{2z-1}$ is a period for every width and the least period is computable. The period displayed here can be very far from minimal. Skotnica proved periodicity at every width, explicitly described his general proof as existential, and obtained an exponent bound at prime-power widths in Theorems 3–4. His Lemma 14 uses an infinite-subsequence contradiction to establish a common exponent with no bound in terms of $z$. The present digit bound makes that result effective for composite widths as well. [Original paper, discussion of Theorems 2–4](https://arxiv.org/pdf/1901.09012#page=2) · [Lemma 14 and proof](https://arxiv.org/pdf/1901.09012#page=8) · [Journal DOI](https://doi.org/10.1016/j.disc.2019.111611)

## Finite sets in a prime-primary factor

Fix a prime $p$ and a first-coordinate exponent $a\ge1$. In $G=\mathbb Z_{p^a}\times\mathbb Z_{p^b}$ take any list of $s\ge1$ points. The second coordinates may repeat. There is a map on this list preserving its first coordinates, coincidences, and collinearity of every triple into $\mathbb Z_{p^a}\times\mathbb Z_{p^c}$, where $c\le a(s-1)$ and $c\le b$.

For a nonzero residue mod $p^b$ let its valuation be the index of its first nonzero digit, counted from zero. Form the set $J$ of all valuations of nonzero differences between two listed second coordinates. These are precisely the levels $j$ at which the partition of the list by residue mod $p^{j+1}$ strictly refines its partition mod $p^j$. There are at most $s-1$ such refinements. Keep the digit positions
$$
K=\bigcup_{j\in J}\{j,j+1,\ldots,\min(j+a-1,b-1)\}.
$$
Delete the other positions from every second coordinate, preserving the order of the retained digits; the new modulus exponent is $c=|K|$. Since every first-difference digit remains, a pair of coordinates originally distinct remains distinct. If all second coordinates agree, there are no retained digits and the second factor becomes trivial.

To prove preservation of collinearity, write $v,w$ for the vertical components of two differences from the same anchor. We claim the subset of residues $t\bmod p^a$ that can lift to a solution of $tv=w\pmod{p^b}$ stays the same. Deleting unmarked digits from highest to lowest lets us check one deletion. At every intermediate stage each current first-difference digit still has its next $a-1$ digits retained, up to the end of the current word. Indeed each such run in the original word was marked in full.

If $v=0$, every residue works when $w=0$ and none when $w\ne0$. All these coincidences are preserved. If $v\ne0$ put $j=v_p(v)$ and $h=\min(a,b-j)$. A solution is impossible if $w\ne0$ and $v_p(w)<j$. In all other cases the allowed residues are exactly
$$
 t\equiv (w/p^j)(v/p^j)^{-1}\pmod{p^h}.
$$
The inverse exists. This formula follows by dividing the vertical congruence by $p^j$ and projecting its solutions to $\mathbb Z_{p^a}$.

Erasing a digit below $j$ shifts the first differing digit for $v$ one place left and decreases $b$ by one. Its normalized unit $v/p^j$ stays the same: the two original coordinates giving the difference agree in all digits up to and including the erased position, so their integer difference is divided by $p$. Erasing a digit above $j$ happens only at a position at least $j+a$. The first $a$ normalized digits and the clipped length $h$ then stay the same. Thus $v/p^j\bmod p^h$ and $h$ are unchanged. For nonzero $w$ of valuation $j'\ge j$, the factor $w/p^j$ is zero modulo $p^h$ when $j'-j\ge h$. This remains so, since no removed position lies within the retained interval $[j,j+h-1]$. Otherwise $j'-j<h$ stays fixed and the first $h-(j'-j)$ digits of the unit $w/p^{j'}$ are unchanged by the same argument. Valuation ordering is preserved because all first-difference levels stay in order. The formula and its zero cases therefore establish the claim.

The horizontal congruence $t\Delta x_1=\Delta x_2\pmod{p^a}$ depends only on $t\bmod p^a$. Thus each relation stating that one anchored difference is a multiple of another is preserved in both directions. In a finite abelian $p$-group two elements generate a cyclic subgroup exactly when one is an integer multiple of the other, since subgroups of a cyclic $p$-group are nested. This proves the prime-primary assertion, including triples with coincident projections.

## Combining the primes

Primes dividing $n$ but not $z$ may be removed by Skotnica's Lemma 11. Indeed $\tau(z,n)=\tau(z,n_0)$ for $n_0$ the largest divisor of $n$ supported on primes dividing $z$. Take a maximum cap in $\mathbb Z_z\times\mathbb Z_{n_0}$. Vertical lines give $s\le2z$. For each $p\mid z$, use the lemma above with $a=v_p(z)$ and $b=v_p(n_0)$, independently on its projected list of $s$ points. Recombine the results by the Chinese remainder theorem. Vertical moduli now form a product $n'=\prod_{p\mid z}p^{c_p}$, with
$$
n'\mid \gcd(n,z^{2z-1}).
$$
Every pair of original global points remains distinguishable in at least one local component. Three global points are collinear precisely when their two anchored differences generate a cyclic subgroup. Such a subgroup is cyclic precisely when the group generated by the projected differences is cyclic for each prime: in the forward direction take projections, and in the reverse direction embed in the product of the local cyclic subgroups, whose orders are pairwise coprime. Every cyclic subgroup lies in a projected primitive integer line by dividing any integer lift of its generator by the gcd of its two coordinates. Hence the compressed list is a cap of size $s$.

For $d\mid n$ one has $\tau(z,d)\le\tau(z,n)$: lift the points coordinatewise and project any hypothetical common line back down, or apply Skotnica's Lemma 12. Consequently
$$
\tau(z,n)\le\tau(z,n')\le\tau\bigl(z,\gcd(n,z^{2z-1})\bigr)\le\tau(z,n).
$$
The right side of the boxed formula depends only on $n\bmod z^{2z-1}$. To recover the least period, compute the values for the divisors of $z^{2z-1}$ by finite enumeration, fill one period using the boxed formula, and test its positive divisors as possible shorter periods. Every least period divides every other period of a purely periodic sequence. This supplies a terminating procedure with no claim of practical efficiency.

## Source audit

The published abstract says the period of the sequence is unknown in general, and the preprint §1 describes the proof of Theorem 2 as existential. Lemmas 11–12 explicitly justify removing coprime side factors and monotonicity under multiplication. Skotnica's prime-power bound and the separate width-six table are prior results. Searches of the original paper, subsequent citations and the rectangular-cap literature located no earlier explicit all-width cutoff or the same digit compression. Two identified journal citations study graph-geodesic general position, whose definition differs from projected integer lines. [Skotnica](https://doi.org/10.1016/j.disc.2019.111611) · [Lemmas 11–12](https://arxiv.org/pdf/1901.09012#page=7) · [Graph general position](https://doi.org/10.1515/math-2022-0444) · [Graph game](https://doi.org/10.1016/j.dam.2022.04.019)

The independent finite checker `verify_compression.py` uses a linear gcd congruence test to compare all possible scalar residues before and after actual digit deletion. The proof is uniform in $p,a,b$ and the cap size; the finite checks supplement it.
