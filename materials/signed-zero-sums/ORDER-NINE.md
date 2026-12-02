# A seven-element block for the plus-minus Davenport constant

Let D±(G) be the least length at which every sequence in G has a nonempty subsum with coefficients in {+1,−1}. The maximum length of a dissociated sequence is D±(G)−1. A sequence is dissociated exactly when all its subset sums are distinct, since cancellation of the intersection transforms an equality of subset sums into a signed relation.

**Theorem.** For integers s≥0 and r≥3s,
D±(C₃ʳ ⊕ C₉ˢ)=r+4s+1. In particular D±(C₃³ ⊕ C₉)=8.

## Construction

Use the following columns in C₃ × C₃ × C₃ × C₉:

| coordinate | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| first | −1 | −1 | 1 | 0 | 0 | 0 | 0 |
| second | 1 | −1 | 0 | 1 | 0 | 0 | 0 |
| third | −1 | 0 | 0 | 0 | −1 | 1 | 0 |
| fourth | 4 | 2 | 1 | 1 | −1 | −1 | −1 |

For a short hand check, let [b] be the element of {0,1,−1} congruent to b modulo 3. Reducing all four rows modulo 3 and solving, the only candidate signed coefficient tuples are
(z,y,[y+z],[y−z],x,[x+z],[x+y]), with (x,y,z) in {0,1,−1}³. Indeed the first three rows give positions 3,4,6 in terms of positions 1,2,5, and the fourth row modulo 3 then gives position 7.

Up to global negation, retain the parameter triples whose first nonzero entry is 1. List them in lexicographic order using 0,1,−1 for each coordinate. The fourth coordinate modulo 9 for these thirteen triples is

    3, 3, 3, 6, 6, 3, 3, 3, 6, 6, 3, 3, 3.

Thus every nonzero candidate tuple has nonzero fourth coordinate. The script verify_block.py also tests all 128 subset sums and all 2187 signed sums in the displayed group.

Take s such blocks in disjoint summands and add r−3s standard basis elements in the remaining independent C₃ summands. Projecting any proposed relation to each summand shows that the resulting r+4s terms are dissociated.

## Upper bound and attribution

Thangadurai's Theorem 1 gives D_A(G) ≤ ceil(D(G)/|A|) for abelian p-groups with nonzero and pairwise distinct residue classes for the weights modulo p. For p=3 and weights +1,−1 this yields the desired r+4s+1. A self-contained argument for this specialization follows. [R. Thangadurai, A variant of Davenport's constant (2007)](https://arxiv.org/abs/0707.1975)

In the group algebra F₃[G], write X^g for its standard basis monomials and I for the augmentation ideal. The algebra is the truncated polynomial algebra in r variables of exponent 3 and s variables of exponent 9, using X^e−1 for each cyclic generator e. Thus I^(2r+8s+1)=0. Given a sequence g₁,…,gₗ, each factor 2−X^g−X^(−g)=−X^(−g)(1−X^g)² lies in I². The entire product vanishes as soon as 2l>2r+8s. If the sequence were dissociated, its identity coefficient would be 2ˡ, by expanding and observing that only the choice of the scalar in every factor can contribute. This coefficient is nonzero in F₃. This proves the upper bound.

For s=1 and r=0,1,2, earlier results give D±=r+4. The relevant values are D±(C₉)=4, D±(C₃ ⊕ C₉)=5, and Theorem 5.3 of Marchan, Ordaz and Schmid gives D±(C₃² ⊕ C₉)=6. Therefore the displayed theorem supplies the complementary range r≥3. Section 6.1 of that paper explicitly draws attention to C₃³ ⊕ C₉. [Marchan, Ordaz and Schmid, Remarks on the plus-minus weighted Davenport constant, §6.1](https://arxiv.org/pdf/1308.3316#page=17)

## Priority checks on 2026-12-02

2014 slides by Baginski explicitly address C₃ʳ ⊕ C₂ and certain mixed-exponent-six groups. A later Erdős Problems wiki note proves the C₃ʳ ⊕ C₂ formula. Both are prior art for the order-two extension and do not assert an equality for the order-nine block. Perez-Lavin's thesis abstract describes her C₃ʳ results for the even-length constant, which transfer to C₂ ⊕ C₃ʳ. Baginski's 2025 CANT abstract advertises a general update on the constant without specifying the groups. Searches under the group notation, “243,” “dissociated,” and “plus-minus Davenport” recovered no earlier witness or explicit exact formula for C₃ʳ ⊕ C₉ˢ in the stated range. These observations do not establish absolute priority. [Baginski, Graz slides](https://imsc.uni-graz.at/ideals2014/slides/baginski.pdf) · [Erdős Problems wiki, equation (3)](https://erdosproblems.ai/wiki/research/erdos_963/finite_group_observations) · [Perez-Lavin, thesis](https://uknowledge.uky.edu/math_etds/79/) · [CANT 2025 abstracts, p. 2](https://www.theoryofnumbers.com/cant/CANT2025-abstracts.pdf#page=2)
