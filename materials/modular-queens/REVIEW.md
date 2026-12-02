# Independent audit of the eventual exact modular queen transversal

Checked the December 2, 2026 draft of the high-dimensional toroidal-queens argument against [Halberstam, Lee and Schildkraut, §4](https://arxiv.org/html/2611.14754v1#S4) and [Anderson, Dhawan and Kuchukova, Definition 1.9 and Theorem 1.13](https://arxiv.org/html/2402.19271v5#S1.SS3).

## Graph estimates

Write n=3m and D=3^d. A mod-m residue class is a clique of D positions. All cross-part edges use steps outside {0,m,2m}; each deleted step stays within a residue class. For a fixed retained step and a coordinate residue, at most two distinct allowed increments realize it, giving ≤n2^d neighbors per part; degree ≤nD.

For one coordinate let A_t={0,t,−t}. For three retained steps s,t,u, if all nine pairs in A_s × A_t satisfy a−b∈A_u, both input sets have size 3, and A_s=A_u=A_s−t. The order of t must divide 3, contrary to removal of the order-three subgroup. Thus ≤8 pairs, giving at most n³8^d rooted triangles. In fact ≤7 holds: when both input sets have size 3, each has zero as its only negation-fixed element, and valid pairs consist of (0,0) together with negation pairs. Their count is odd. If either input set has size ≤2 the count is already ≤6. Exhaustive one-coordinate arithmetic for every 3|n≤45 also verified the bound.

## Sampling and dependencies

Retain vertices independently with p=D^(-0.99); L=pD. Within a given part P choose exactly one witness triple per spoiled center. Every other member of a witness lies outside P, because H has no within-part edges. On the event that every vertex has at most K retained neighbors in every part, any such satellite belongs to at most K selected triples, since centers are distinct retained neighbors in P. Thus any chosen triple meets at most 2K others. If P has L/4 spoiled centers, there are at least h=floor(L/(8K+4)) vertex-disjoint retained triples. This implication is deterministic conditional on the local-degree event. To bound the probability of the joint event, forget the conditioning and count completions of disjoint triples in the original independent product measure; every fixed family has probability exactly p^(3h). The binomial count of candidate families may harmlessly include overlapping families when bounding their number; only the disjoint families are assigned probability p^(3h). There are at most C n³D8^d possible triples with center in P, including neighbor pairs in the same part. The fixed-n bound tends to zero superpolynomially per part. Deleting all vertices that are spoiled centers breaks every triangle and removes all degree-two incidences between any pair of surviving lists.

## Invoking the correspondence theorem

Definition 1.9 allows lists to be independent and cross-pair matchings to be empty or partial. Theorem 1.13 on v5 takes an arbitrary graph G and constrains the cover graph H, not the base maximum degree. Given a triangle-free cover, choose s=t=ε=1, k=1/2, integer Δ=ceil(2nL) in their degree-parameter role. Then every neighborhood spans zero edges, Δ(H)≤Δ, 1≤α logΔ/loglogΔ eventually, and 1/2≤k≤Δ^0.2. The theorem's constant equals 5. Thus the required list threshold is exactly 5Δ/log(√2Δ), which is less than L/2 for d large at each fixed n. The proper cover-coloring is precisely an independent transversal. Translating it by the D-element subgroup partitions every residue class and all board positions exactly once, giving χ=D; the clique in one part supplies the other inequality. For n=3 there is a single part and the result holds identically.

## Additional uniform refinement from tracking constants

There is an absolute d₀ such that for all integers d≥d₀ and 3|n with n≤d/3000, one has α=(n/3)^d and χ=3^d. In other words, max(d₀,3000n) is a universal sufficient threshold. This gives no smallest threshold for an individual side.

For n≤d/3000 the number of vertex/part events is at most d^(2d). Expectation and degree concentration cost at most exp(−cL) each for universal c>0, dominating that count. Set K=ceil(20 log d). The single-pair upper-tail estimate is at most (n2^dp)^K ≤ (d exp(−0.394d))^K, still dominating d^(2d). Expected counts in the disjoint-family numerator obey C n³D8^dp³≤ C d³exp(−0.084d); with h=floor(L/(8K+4)) the union bound over all n^d parts tends to zero uniformly. Finally log(√2Δ)≥log L=(log 3)d/100≥32.9 n while Δ≤2.5nL; hence 5Δ/log(√2Δ)<L/2. The lower bound on Δ for invoking ADK is absolute and is reached uniformly. This is a sufficient worst-case bound, independent of explicit small-dimensional seeds. All logarithms are natural.
