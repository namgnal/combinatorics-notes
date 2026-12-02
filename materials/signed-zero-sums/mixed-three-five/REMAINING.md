# The remaining value for C₃⁴ ⊕ C₅⁸

Let G = C₃⁴ ⊕ C₅⁸, of order N = 31,640,625. The explicit 23-term construction and the subset-sum counting bound give 24 ≤ D±(G) ≤ 25. Determining whether 24 dissociated terms exist remains open in this investigation. Here dissociated means all binary subset sums are distinct, equivalently that the only signed zero relation is the zero coefficient tuple.

## Necessary conditions for 24 terms

The terms must generate G because every proper subgroup has order at most N/3 < 2²⁴. Every term must have order 5 or 15, and at most three may have order 5. To see this, put bₘ = 1 + sec(π/m). For a dissociated sequence (gᵢ), the product inequality ∏ᵢ b_ord(gᵢ) ≤ N follows by expanding and summing the nonnegative function

    P(χ) = ∏ᵢ [1 + Re χ(gᵢ) / cos(π/ord(gᵢ))]

over the characters of G. Orthogonality gives ∑χ P(χ) = N, while the trivial character contributes the asserted product. We have b₃ = 3, b₅ = √5 and b₁₅ > 1011/500. For the last inequality, bound cos(π/15) from above using 1 − x²/2 + x⁴/24 at x = 3.14/15. The integer comparisons 3·1011²³ > N·500²³ and 25·1011²⁰ > N·500²⁰ exclude an order-3 term and four order-5 terms, respectively. The zero term is excluded by dissociation. This Fourier inequality specializes the classical odd-cycle theta bound. [Lovász, *On the Shannon capacity of a graph*](https://doi.org/10.1109/TIT.1979.1055985)

There is also a quotient test for any homomorphism π from G. Let H = ker π, let T consist of the terms in H, and let Mᵧ count binary subsets of the remaining terms whose projected sum equals y. Then

    Mᵧ · ∏_{g ∈ T} b_ord(g) ≤ |H|.

Indeed, the Mᵧ sums in this fibre are distinct. Translate them by a common element to obtain B ⊂ H. A difference between distinct elements of B cannot be a signed sum of T, since their index sets lie outside T. Sum P_T(χ) |∑_{v ∈ B} χ(v)|² over the character group of H. Only the diagonal pairs in B and the empty signed relation survive, giving |H|·Mᵧ. The trivial character contributes Mᵧ² ∏_{g ∈ T} b_ord(g); all other contributions are nonnegative. For T nonempty, toggling any g ∈ T pairs the full binary sums in the fibre within cosets of ⟨g⟩. Each such coset has odd size and therefore at least one unused element. Consequently 2^|T| Mᵧ ≤ |H|(1 − 1/ord(g)) as well.

## Implication for Shannon capacity

The kernel of the surjection C₁₅²⁴ → G sending the standard generators to a hypothetical 24-term witness is an independent set in the 24th strong power of the 15-cycle. Indeed, two neighboring vertices differ in coordinates drawn from 0, 1, −1. Thus a witness would give

    Θ(C₁₅) ≥ (15²⁴/N)^(1/24) = 7.3043411453…

This exceeds the 7.301600534487… lower bound in Table 1 of the cited 2026 preprint. This comparison gives no upper bound excluding a witness. [Lean-verified lower bounds for the Shannon capacity of odd cycles](https://arxiv.org/abs/2607.29681)

Numerical linear programs using permutation- and sign-invariant Fourier tests supported on the four unit multiples of the signed cube, together with quotient character-histogram restrictions, gave a threshold of approximately 21.89 million, below N. This numerical experiment does not decide the remaining value.
