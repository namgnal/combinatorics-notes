# Translation-invariant designs and arbitrary cyclic orderings

The cyclicity of an ordering and invariance of a design under one-step translation are different requirements. Let A(v) denote the best window when the vertex set is Z_v in its natural cyclic order **and** the design is translation invariant. Let L(v) denote the Blackburn–Etzion optimum over unrestricted systems and cyclic orderings.

When v=6d+3, every translation-invariant STS contains the v/3 equally spaced triples {j,j+v/3,j+2v/3}, 0≤j<v/3. Indeed a block with nontrivial translational stabilizer must be a coset of the unique subgroup of order three. If there is no such orbit, the number of blocks is divisible by v. The quotient of the block count by v is (v−1)/6=d+1/3, giving a contradiction.

Write M=(v−1)/2, and use weights

    w(d) = max(d,p)−t                      if d<ℓ,
           max(2t−d,(t−p)/2)              if d≥ℓ.

Every admissible block has nonnegative weight when 3(ℓ−1)<v and 0≤p≤t. If it has two short edges, its weight is at least the sum of the short lengths minus the long length. If it has at most one short edge, its weight is nonnegative from the constant bounds. Three short edges are impossible because every clockwise block gap would then be less than ℓ or greater than v−ℓ, the latter being forbidden. (If the gap exceeds M its shorter complementary arc still determines the corresponding edge length.) Put S=sum(w(d), d=1,…,M). A translation-invariant system at v=6d+3 must meet the stronger requirement S≥w(v/3): each of its v/3 short-orbit blocks contributes exactly 3w(v/3), and the complete edge weight is vS.

Now take ℓ=floor((5v+19)/18). In the two order classes where the general unrestricted bounds differ by one the following parameters and sums are exact.

| v | ℓ | p | t | S | w(v/3) | S−w(v/3) |
|---|---:|---:|---:|---:|---:|---:|
| 18x+9 | 5x+3 | x+1 | (13x+5)/3 | (5x+1)/3 | (8x+1)/3 | −x |
| 18x+15 | 5x+5 | x+1 | (13x+11)/3 | (2x+1)/3 | (8x+7)/3 | −2x−2 |

For a direct summation, set z=(3t+p)/2, which equals 7x+3 or 7x+6 in the respective rows. Use the short branch constant p−t up to p, then d−t through ℓ−1. Use the long branch 2t−d from ℓ through z, then (t−p)/2 through M. The table follows by summing the four arithmetic progressions. The first difference is negative for x≥1; the second for x≥0. Consequently A(v)≤ℓ−1 in both classes. The [constructions](../ALL-ADMISSIBLE.md), including their finite witnesses, give equality in these classes and equality with ℓ in the other four classes, for every admissible v≥13. The unique STS(9) does not admit a nine-cycle automorphism.

Unrestricted designs can improve this bound for these same orders. Separate [finite witnesses](verify.py) develop starter triples by shifts **of three positions**. Their actual unordered pairs and cyclic block widths give optimal unrestricted values 8, 10, 13, 15, 18 and 20 at the respective orders 27, 33, 45, 51, 63 and 69. Erskine and Griggs had already exhibited L(15)=5, where A(15)=4. Each supplied file lists one representative triple per orbit under translation by three. The verifier explicitly generates its translates, compares all the resulting unordered pairs to the complete set and calculates the window width directly.

Run `python3 -B verify.py` for the witnesses and the edge-weight specialization. [Published v=15 result](https://ajc.maths.uq.edu.au/pdf/84/ajc_v84_p431.pdf#page=7)
