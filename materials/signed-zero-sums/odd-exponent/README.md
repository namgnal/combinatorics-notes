# Consequences of odd exponent for the plus-minus Davenport constant

For an odd exponent, a classical coding bound answers Conjecture 4.2.12 and Question 4.2.17 from Perez-Lavin's 2021 dissertation. In particular, $D_\pm(C_7^3)=8$, the counting upper bound is strict in all ranks $r\ge3$ over $C_7$, and it is strict for $C_3^u\oplus C_7^v$ whenever $u,v\ge26$. The integer 26 is a sufficient threshold. The optimal threshold for these groups is unknown here. The two classical estimates also give $D_\pm(C_{23}^2)=9$, an example singled out in 2014. These are direct applications of earlier coding theory. [Original questions and historical sources](SOURCES.md) · [Independent integer checker](verify_bounds.py)

## The square of the cyclic group of order 23

Marchan, Ordaz and Schmid §6.1 single out C₂₃² for investigation. Its plus-minus Davenport constant equals 9. Eight dissociated elements are (1,0),(2,0),(4,0),(8,0) and (0,1),(0,2),(0,4),(0,8). Their subset sums are all distinct, since each coordinate lies between 0 and 15.

Suppose nine elements had 512 distinct subset sums. Fix one term g. It is nonzero and generates a subgroup of order 23. In each coset of that subgroup, subsets giving a sum in the coset pair up by toggling g. Thus each coset contains an even number of subset sums, at most 22. The total would be at most 23·22=506, a contradiction. [Marchan, Ordaz and Schmid, §6.1](https://arxiv.org/pdf/1308.3316#page=17)

More generally, when G has odd order and the nonempty sequence is dissociated, each of the |G|/ord(g) cosets contains at least one omitted group element. Hence 2ⁿ≤|G|−|G|/ord(g) for each term g, where n is the sequence length.

## A character proof of the classical odd-cycle bound

Write bₘ=1+1/cos(π/m) for odd m≥3. If a finite abelian group G has exponent dividing m and contains n dissociated terms, then

    bₘⁿ ≤ |G|.

For each character χ of G, every χ(g) is an mth root of unity, so Re χ(g)≥−cos(π/m). Consequently

    P(χ) = ∏ᵢ (1 + Re χ(gᵢ)/cos(π/m))

is nonnegative. Expand the real parts as (χ(gᵢ)+χ(−gᵢ))/2. Character orthogonality implies that the average of P over all |G| characters is the sum of the coefficients belonging to signed zero relations. The only such relation in the sequence is the all-zero tuple. Its coefficient is 1, so the average equals 1. The trivial character contributes bₘⁿ to the sum. Nonnegativity proves the inequality.

For attribution, the numerical bound follows from the classical Lovász theta bound for odd cycles. Indeed the kernel of the map Cₘⁿ→G specified by the terms is an independent subgroup in the n-fold strong graph product of the cycle of length m with itself, since no nonzero vector with entries 0,1,−1 lies in the kernel. Lovász's theta bound on its size is (m/bₘ)ⁿ. More generally the same Fourier expansion proves ∏ᵢ bₒᵣd₍gᵢ₎≤|G| by applying the individual order of each term. [Lovász, On the Shannon capacity of a graph](https://doi.org/10.1109/TIT.1979.1055985) · [Guruswami and Riazanov, Linear Shannon Capacity of Cayley Graphs](https://arxiv.org/abs/2009.05685)

Thus for fixed odd exponent, the gap between the cardinality upper bound and D± grows at least linearly in log|G|, with a coefficient depending on the exponent. This is an application of the classical odd-cycle bound.

## Perez-Lavin's Conjecture 4.2.12

For r≥3,

    D±(C₇ʳ) < ⌊r log₂ 7⌋+1,

and D±(C₇³)=8. For a dissociated set of length n the upper bound gives n≤r log(7)/log(b₇). The rational estimates below avoid relying on numerically rounded logarithms.

We have b₇>21/10. Indeed π>31/10 and cos(x)≤1−x²/2+x⁴/24 on [0,1]. Evaluating the right side at x=31/70 gives a number below 10/11. Also (21/10)²¹>7⁸, so n<21r/8. Since 7⁵>2¹⁴, r log₂7>14r/5. For r≥6 the difference between these two bounds is greater than 7r/40≥1.05. For r=3,4,5 the bounds on n are respectively 7,10,13, each strictly below the floor of r log₂7. In C₇³, concatenate a five-element dissociated set in the first two coordinates with 1 and 2 in the third. For example one can use (1,0),(0,1),(1,−2),(1,2),(3,−2) in the first two coordinates. This proves the equality. [Perez-Lavin, conjecture on printed p. 93](https://uknowledge.uky.edu/math_etds/79/)

The block construction and the odd-cycle bound coincide in ranks 1, 2, 3, 4, 6 and 8. The corresponding constants are 3, 6, 8, 11, 16 and 21. For rank eight, the strict rational bound n < 21r/8 gives n < 21. In rank five these bounds give 13 ≤ D± ≤ 14. Establishing either value would require more information.

## Perez-Lavin's Question 4.2.17

For G=C₃ᵘ ⊕ C₇ᵛ, an explicit sufficient threshold in that question is u,v≥50. Here m=21. Again π>31/10, and the upper Taylor expression above at x=31/210 is below 100/101. Thus b₂₁>201/100. Write L=⌊log₂|G|⌋. When u,v≥50, |G|≥21⁵⁰>2²⁰⁰, so L≥200. Then

    b₂₁ᴸ > 2ᴸ (1+1/200)ᴸ > 2ᴸ⁺¹ > |G|.

The middle strict inequality follows from the binomial theorem at L=200 and monotonicity. The odd-exponent bound rules out a dissociated sequence of length L. Hence D±(G)<⌊log₂|G|⌋+1, as asked. In general the logarithmic formula gives a smaller threshold. [Perez-Lavin, question on printed p. 95](https://uknowledge.uky.edu/math_etds/79/)

A sharper certified value is $N=26$. Set $q=201128/100000$. Using $3.141<\pi$ and the upper Taylor polynomial for cosine gives $q<b_{21}$. Exact rational arithmetic gives $(q/2)^{124}>2$. Consequently, all pairs with $L=\lfloor\log_2 |G|\rfloor\ge124$ satisfy $q^L>|G|$. Exactly sixteen pairs with $u,v\ge26$ have $L<124$, and the [rational checker](verify_bounds.py) verifies $q^L>|G|$ separately for each. At $(27,25)$ the exponent-only test fails, as can be certified from $\pi<22/7$ and $\cos x\ge1-x^2/2$. That failure does not determine the actual Davenport constant of that group.

## Priority

Targeted searches for C₂₃² (also order 529), Conjecture 4.2.12, and the plus-minus Davenport/odd-cycle connection returned the original sources and established coding-theory bounds. One published claim requires special care. Adhikari, Roy and Sarkar (2020), Theorem 4 on printed p. 5, asserts D±(Cₙᵈ)=d⌊log₂n⌋+1 for all n,d. Substitution n=23,d=2 predicts the numerical value 9 already, although the proof in that chapter does not establish the general upper bound. Its Lemma 1 gives only ⌊d log₂n⌋+1. The universal assertion is contradicted by the already established D±(C₇²)=6, since it would give 5. The eight-element C₂₃² construction and coset proof supply a direct justification in the specified case. This precludes claiming priority for the bare numerical prediction. Searches did not find a corrigendum to that chapter. The classical odd-cycle estimate predates these Davenport questions, and other specific consequences might be recorded under the language of linear codes or lattice packings. [Adhikari, Roy and Sarkar, Weighted Zero-Sums for Some Finite Abelian Groups of Higher Ranks](https://doi.org/10.1007/978-3-030-31106-3_1)

## Infinitely many homocyclic squares with the same obstruction

For any odd integer n≥3 with a=⌊log₂ n⌋ and 0≤n²−2²ᵃ⁺¹<n, the same coset argument gives D±(Cₙ²)=2a+1. Indeed each term has odd order at most n, and a dissociated length 2a+1 would yield at most n²−n subset sums. The two coordinates separately supply 2a dissociated binary powers.

Infinitely many odd n satisfy the criterion. In the nonterminating binary expansion of √2 the pattern 01 occurs infinitely often, since an eventually 01-free binary expansion is eventually constant and represents a rational number. Choose a large exponent a so the last binary digit of ⌊2ᵃ√2⌋ is 0 and the first fractional digit is 1. Set n=⌈2ᵃ√2⌉. Then n is odd and 0<n−2ᵃ√2<1/2, so 0<n²−2²ᵃ⁺¹<(n+2ᵃ√2)/2<n. For large a we also have 2ᵃ<n<2ᵃ⁺¹. This assertion of infinitude concerns odd integers, with no primality requirement.

[Independent audit and the threshold of 26](REVIEW.md) · [Original 1971 pages and the coding-theory comparison](PACKING-HISTORY.md)

For the open fifth rank, a [local analysis](rank-five-local/README.md) rules out particular configurations, and an [exact linear programming audit](rank-five-lp/README.md) shows which upper-bound approach still permits the disputed dimension.
