# Odd circumferences at binary covering radius n/2−1

Let n be a positive even window length, m an odd circumference and R=n/2−1. Bits take values in {−1,+1}. A target is covered precisely when it has positive correlation with some circular n-window. These are the conventions in Chung and Cooper's Section 6 question about possible circumferences. The ordinary m-sequence and its ideal autocorrelation are classical. The results here concern their consequences for this covering problem. [Chung and Cooper, *De Bruijn cycles for covering codes*](https://doi.org/10.1002/rsa.20033) · [Open primary text](https://arxiv.org/abs/math/0310385)

## All odd circumferences longer than the target

An odd m>n is feasible exactly when m≥n+3. In fact the single word with k plus signs and k+1 minus signs, m=2k+1, covers at radius R precisely when m≥n+3, for arbitrary even n.

For any target form the sums b_i of its signs at positions congruent to i modulo m and put T=Σb_i. Aligning the window with its plus interval [j,j+k−1] gives correlation C_j=2Σ_{i=j}^{j+k−1}b_i−T, with cyclic indexing. The intervals starting at j and j+k omit just position j−1, giving

    C_j+C_{j+k}=−2b_{j−1}.

If no window covers, then every b_i is nonnegative. When n<m, each occupied class contains a single target sign, so the only possible uncovered target is the all-plus word. Its largest correlation is n for n≤k and 2k−n for n>k. Thus the wave covers at all odd m≥n+3. When m=n+1, every n-window of any m-word omits just one sign. Exchange the sign convention so the full sum is positive, necessarily at least one. Every n-window has nonnegative sum, leaving the all-minus target uncovered.

For n≥m, every class count c_i is positive. Pick d_j in {0,1} satisfying d_j+d_{j+k}≡c_{j−1} modulo 2. The successor j↦j+k is a single cycle because gcd(k,2k+1)=1. Setting an initial bit and propagating around it is consistent because Σc_i=n is even. Set b_{j−1}=d_j+d_{j+k} as an integer. This is feasible: an odd c_i supports 1 and a positive even c_i supports both 0 and 2. The equation for C_j above has the solution −2d_j. It has no other solution, since a solution of the homogeneous equation changes sign around an odd cycle and must vanish. Every C_j is nonpositive for the resulting target. The m=1 case is immediate from a constant uncovered target.

For arbitrary odd m>1, the additional obstruction n∈⟨m−1,m,m+1⟩ applies to every construction: give the full word positive sign sum and partition each n-window into blocks of those lengths, each of nonnegative sum. It does not suffice to characterize all odd circumferences. The original paper explicitly rules out m=7 for n=10, while 10 is not a sum of 6,7,8.

## A reduction for cycles of ideal autocorrelation

Suppose s is an m-circle of signs with Σs_j=−1 and inner product −1 between each pair of distinct cyclic shifts. Take n=m+r with r odd, 1≤r<m. Then this circle covers all length-n targets at radius n/2−1 if and only if every length-r sign string has correlation at least 3 with some cyclic r-window of s.

Indeed C_j=Σ_i s_{j+i}b_i. The Gram identity for the cyclic shifts and their common sum give

    (m+1)b_i = Σ_j(s_{j+i}−1) C_j.

If a target is uncovered all C_j≤0, hence all b_i≥0. The last m−r classes have a single member, forcing b_i=1. The first r classes have two, forcing b_i=1+x_i with x_i∈{−1,+1}. For these values C_j=−1+Σ_{i<r}s_{j+i}x_i. Every such x is realizable by a target. The equivalence follows since the r-term correlation is odd.

## At most two obstruction candidates for a maximal-length sequence

Take a≥2, m=2^a−1 and a primitive α of the finite field K of 2^a elements. Write s_j=χ(α^j) for any nontrivial additive character χ. The sequence has sum −1. For a nonzero shift h, its autocorrelation is Σ_{u≠0}χ((1+α^h)u)=−1. The m shifts give precisely all nontrivial additive characters on the coordinate labels α^i. Put D={1,α,…,α^{r−1}} and τ=Σ_{u∈D}u. As 0<r<m, the geometric series gives τ=(α^r−1)/(α−1)≠0.

In the preceding reduced test it suffices to try the all-plus x and, only if r≡1 modulo 4 and τ∈D, the x with its unique minus at τ. If both tested words have some correlation ≥3, the full n-dimensional code covers. Any tested word with maximum correlation ≤1 certifies failure of this particular sequence.

To prove this, suppose Σ_{u∈D}x_u ψ(u)≤1 for every nontrivial additive character ψ. Define a function f on K by f(0)=1, f(u)=−x_u on D and f=0 elsewhere. Its nontrivial Fourier coefficients are all nonnegative. If f(t)=1, the inversion formula gives

    0=f(0)−f(t)=|K|⁻¹ Σ_ψ f̂(ψ)(1−ψ(t)).

The trivial-character term is zero and each other summand is nonnegative. Fourier coefficients of characters that are −1 on t vanish, hence f(z+t)=f(z) for all z. Conversely a translation symmetry of f must send 0 to a point with value 1. Thus the points where f=1 form its translation subgroup H, and its support D∪{0} is a union of H-cosets. A subgroup with at least four elements has zero field sum on each coset, which contradicts τ≠0. Hence H={0}, or H={0,t}. In the latter case the support is partitioned into (r+1)/2 pairs of sum t. Its nonzero total then forces r≡1 modulo 4 and t=τ. This proves the criterion.

## Two analytic ranges

For every a≥4 there are feasible n=m+r for every odd r with 3≤r<a. The field elements 1,α,…,α^{a−1} are linearly independent over the binary field, so any r<a prescribed signs extend to a nontrivial character, giving an exact match on a cyclic window. For a≤r≤2a−5 the same conclusion holds. First match the initial a positions by their unique character. If it is trivial, flip one prescribed bit to obtain a nontrivial character. There are at most r−a+1 mismatches, which is at most (r−3)/2. This gives correlation at least 3 as required.

There is also a central range uniform in a. Every odd r for which

    r(m+1−r) > (3m+r) √[2(3m+r)]

is feasible. In particular, for m=2^a−1 every odd r in [23√m, m−23√m] is feasible. This leaves at most O(√m) even dimensions unaccounted for by the central estimate in m<n<2m.

For the proof, if there were an obstruction vector, the preceding criterion shows it differs from the all-plus vector in at most one position. Consequently S_j=Σ_{i<r}s_{j+i}≤3 for every j. Put h_j=3−S_j, so h_j is nonnegative and even, Σh_j=3m+r and |h_{j+1}−h_j|≤2. If H=max h_j then H≤r+3≤m+1. Around its maximum the lower bounds H,H−2,H−4,…,2 in both cyclic directions (counting the peak once) sum to H²/2. Therefore H≤√[2(3m+r)]. By ideal autocorrelation Σ_j S_j²=r(m+1−r). Also

    Σ_j S_j²=Σ_j h_j²−9m−6r ≤ H(3m+r)−9m−6r.

This proves the sufficient inequality. In the stated central range one of r,m+1−r is at least m/2 and the other is at least 23√m. Their product exceeds (4m)√(8m), proving the simpler formulation.

## Scope and finite audit

The classification for odd m>n is unconditional and includes every circumference above n. For m<n the results give explicit families and an exact, at-most-two-target test for the stated maximal-length sequence in the entire band m<n<2m. Failure for that sequence alone does not exclude other generating words of the same circumference. The full spectrum at m<n remains open in this work. The original paper already gave the (10,4) example and a general padding construction for all m≥n+M(n,R,2)−1; the new overlength result also covers the gap before that threshold. Targeted literature checks located the original paper and subsequent constructions for fixed small radius, but no earlier statement of these variable-radius criteria. Such checks do not establish priority.

Run `python verify.py` here. The checks distinguish the exact candidate decision for a maximal-length word from existence of any covering circle.
