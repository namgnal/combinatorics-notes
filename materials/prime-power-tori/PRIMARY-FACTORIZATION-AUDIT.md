# Independent audit of prime-power factorization on rectangular tori

The claimed identity passes the audit. For a prime p, integers a≥1, w≥2, N≥1 with p∤wN, put s=τ(w,N), M=⌈logₚ s⌉ and d=2a−2 for p=2 or 3a−2 for odd p. At every b≥M+d one has

    τ(pᵃw,pᵇN) = pᵃ τ(w,N).

The slicing inequality holds for every exponent b≥0. The threshold here is sufficient. The argument does not identify the least sufficient exponent for each base.

## Lines, coincidences and the upper bound

In this problem a line is the image of a lattice line in a primitive integer direction. Every set contained in a coset of a cyclic subgroup is collinear: lift a generator to a nonzero integer vector and divide its coordinates by their common gcd. All multiples of the generator lie on the resulting primitive line. Conversely the image of any primitive lattice line is a cyclic coset. Thus collinearity is equivalent to the anchored differences generating a cyclic subgroup. The zero subgroup is covered by any line through its point. [Skotnica, definitions and Theorems 2–4](https://arxiv.org/abs/1901.09012)

The CRT product of G₀=Z_w×Z_N and Gₚ=Z_{pᵃ}×Z_{pᵇ} has coprime factor orders. A list of three points is collinear in this product precisely when each projected list is contained in a cyclic coset. Indeed the product of the two cyclic subgroups has coprime orders and is cyclic. This allows repeated projections within a list. Any list giving at most two distinct points in one factor is contained in a cyclic coset there.

Fixing the horizontal coordinate of Gₚ forces its entire projected slice onto a vertical line. Hence, in a cap, a slice of size ≥3 cannot contain a repeated G₀ projection: that repetition and any third element would be collinear in both factors. Its G₀ projection is also a cap, so its size is at most s. A smaller slice satisfies the same bound since G₀ has wN≥2 elements and every two-element subset is a cap. In particular N=1 gives a cyclic G₀ and s=2. There are pᵃ horizontal slices. The hypothesis w≥2 guarantees s≥2 even at N=1; without the size condition the claimed slice bound can fail.

## Independent check of the local code

Write ν(0)=∞ for differences modulo the indicated p-power. A graph over the full horizontal side needs two properties: its triples generate noncyclic difference subgroups, and ν(Δh)≥ν(Δx) whenever the inputs differ.

For odd p the prescribed digit contribution at level j is p^(3j)([xⱼ²]ₚ+p xⱼ). A first differing digit j gives vertical valuation 3j if the squared residues differ, and 3j+1 if they agree, with the latter difference zero at the top digit. At the first nonconstant level of a triple with three distinct digits, any scalar relation reduces to the same relation on (xⱼ,xⱼ²) over Fₚ, contradicting the Vandermonde determinant. In a two-against-one split, let U point to the singleton and V to the matching neighbor. Their horizontal valuations are j<k. A scalar relation could only be V=cU with ν(c)=k−j. The vertical valuation of cU is at most 3j+1+k−j=2j+k+1<3k (and below d), whereas V has vertical valuation at least 3k or is zero. These checks also include a=1 when only the first type of triple can occur.

For p=2 the prescribed h stores the lowest a−1 input digits in positions 0,2,…,2a−4. At a first difference j<a−1 its vertical valuation is exactly 2j; if j=a−1 the vertical difference vanishes. A triple must split two-against-one at some j, with the matching pair first differing at k>j. A candidate V=cU would have vertical valuation j+k≤2a−3<d and j+k<2k, again impossible even if the other vertical difference is zero. At a=1 the graph consists of two points with trivial vertical coordinate and is automatically a cap. These tests use the fact that two elements in a cyclic p-group generate nested subgroups. Thus noncomparability under scalar multiplication is sufficient.

## The tagged construction

At b=M+d multiplication by pᴹ embeds Z_{pᵈ} as a subgroup of the vertical side. Assign distinct residues tᵤ modulo pᴹ to all u in a maximum external cap. For each u take the entire local graph translated vertically by tᵤ after the embedding. Distinct external labels and distinct x at a given label ensure pᵃs different global points.

If three external labels differ, external collinearity already fails. If they coincide, the local graph excludes collinearity since the subgroup embedding is injective. For two equal labels and one different, anchor at a repeated-label point and let U go to its same-label neighbor and V go across labels. Put j=ν(Uₓ)<a and e=ν(Vᵧ)<M. Then Uᵧ is either zero or has valuation at least M+j, so V cannot be a multiple of U. For U=cV the horizontal congruence requires ν(c)≤j whenever it has a solution, even if Vₓ vanishes. If Uᵧ≠0 the vertical congruence instead requires ν(c)=ν(Uᵧ)−e≥j+1. If Uᵧ=0 it requires ν(c)≥b−e≥d+1≥a. Both possibilities contradict the horizontal constraint. This includes a=1, p=2, d=0. Larger b follow by lifting arbitrary representatives of a cap under the height-reduction map, since the original points are distinct and any cyclic collinearity upstairs projects to cyclic collinearity downstairs.

## Period, saturation and scope

Two vertical labels over one bare prime-power group give a pure-width cap of size 2pᵃ at b=d+1; both the all-equal-label and the repeated-label cases above apply, including a=1,p=2 where all four points of the 2-by-2 torus work. Thus the claimed binary exponent 2a−1 improves Skotnica's published general sufficient exponent 2a. Lower exponents can suffice in individual cases. His theorem supplied a sufficient exponent, with particularly small widths already tabulated. [Skotnica, Theorem 3](https://doi.org/10.1016/j.disc.2019.111611)

For width z≥2 define Bₚ=d(p,a)+⌈logₚ(2z/pᵃ)⌉ for pᵃ exactly dividing z, and L=∏p^{Bₚ}. Primes in the height absent from z can be removed by Skotnica's Lemma 11. In composite width with at least two distinct prime divisors, fix all other height exponents and truncate any exponent bₚ>Bₚ to Bₚ. The base then has horizontal width z/pᵃ≥2 and s≤2z/pᵃ, so both exponents are in the equality regime of the same factorization, irrespective of any other truncations. In pure prime-power width, Bₚ=d+1 suffices by the two-label cap. Iteration gives τ(z,n)=τ(z,gcd(n,L)); L is a period. To show τ(z,L)=2z, peel off its prime factors one at a time. At every stage the remaining external width is no larger than the original bound used to set Bₚ; the final prime-power factor saturates. The classical column bound gives optimality of 2z. For example the formula gives L(6)=216 and leaves intact the smaller known period in width six. It supplies an effective general period and a full-size maximum for every width. [Skotnica, Lemmas 11–12](https://arxiv.org/pdf/1901.09012#page=7)

## Independent finite oracle

Run `python audit_primary_factorization.py`. For each rectangular torus it enumerates the literal orbit of every group element to obtain all cyclic subgroups. For a triple it checks whether any of these subgroups contains both anchored differences. All base maxima are independently found by backtracking. Nine constructions passed every triple test, including cyclic bases of heights one, nonsaturated affine bases of sizes four and six, and binary exponents a=1,2,3. The program separately exhausts both full product tori 6×2 and 10×2, verifying maxima 4 and 4, and the projected-coincidence and slice-capacity claims on 3×4 and 3×12. These finite checks use neither valuation tests nor the determinant/order criterion from the construction's own checker.

The source search found the previously disclosed width-six use of a slicing bound and the 2019 general period-existence theorem. The audit establishes internal validity of the full product construction and reductions without asserting a publication priority result.
