# Subset sums in a ternary quotient

Marchan, Ordaz and Schmid identify 15 and 29 as the first two values of n left out of their result on the plus-minus Davenport constant of C₃ ⊕ C₃ₙ. The two exact values are

| Group | Order | D± |
|---|---:|---:|
| C₃ ⊕ C₄₅ | 135 | 7 |
| C₃ ⊕ C₈₇ | 261 | 8 |

Here D±(G) is the least length forcing a nonempty subsum with coefficients from {+1,−1}. The maximum length of a sequence with distinct subset sums is D±(G)−1. [Marchan, Ordaz and Schmid, discussion after Theorem 6.1](https://arxiv.org/pdf/1308.3316#page=16)

## A short proof at order 261

Project eight arbitrary terms from C₃ ⊕ C₈₇ to Q=F₃² by reducing the second coordinate modulo 3. Q has four lines through its origin. At least one line contains two of the projected terms, counting multiplicity. Fix such a line L and compose the projection with Q→Q/L. Each of the three fibres in the original group has 87 elements.

The number of subsets landing in each fibre is divisible by four, since the two terms projecting into L can be included or omitted independently. If every subset had a different sum, each fibre could therefore accommodate at most 84 sums, giving at most 252 overall. Eight terms have 256 subsets. For the lower bound use one basis element in C₃ and the residues 1,2,4,8,16,32 in C₈₇. Their subset sums are distinct.

## The order-135 case

The same quotient Q exists for C₃ ⊕ C₄₅. If a line contains three of seven projected terms, the three fibres of Q/L in the group each contain a multiple of eight subsets. Each fibre has size 45, allowing at most 40 distinct subset sums per fibre, fewer than 128 altogether.

Otherwise each line contains at most two projected terms. A zero projection would give at least ten incidences between the seven terms and the four lines, exceeding the limit of eight. The line multiplicities must be 2,2,2,1. Send the singleton line to the span of (1,−1) by a change of coordinates. Negating an individual term translates the entire multiset of subset sums, so we may choose the projections as two copies each of (1,0), (0,1), (1,1), and one copy of (1,−1). Their subset-sum multiplicities in Q, in coordinate order 0,1,2, are

    14  16  14
    12  14  14
    14  14  16

For instance this array is the coefficient table of (1+X)²(1+Y)²(1+XY)²(1+XY²) with X³=Y³=1. Each fibre in the group has size 15, so a multiplicity of 16 is impossible for distinct subset sums. Six dissociated terms are a basis element in C₃ together with 1,2,4,8,16 in C₄₅.

## The sharp plane bound at every length

Let M(k) be the minimum, over multisets of k terms in Q, of the maximum number of subsets summing to any one point of Q. Define T(k)=9M(k)−2ᵏ.

| k | Values of T(k) in increasing order of k |
|---|---|
| 0–8 | 8, 7, 5, 10, 2, 4, 8, 16, 14 |
| 9–16 | 28, 20, 22, 8, 16, 32, 64, 56 |
| 17–24 | 94, 80, 88, 32, 64, 128, 256, 224 |

For every k≥17, T(k+8)=4T(k). In particular M(7)=16 and M(8)=30.

A zero term can be replaced by any nonzero term when minimizing the largest multiplicity. A zero doubles the multiplicity function of the other terms, while a nonzero term adds a translate of that function to itself, giving at most the same maximum.

Let a₁,…,a₄ be the multiplicities on the four lines, with sum k. Translate the two choices {0,g} for each term to {−g/2,g/2}. A nontrivial character whose kernel is line i has centered Fourier coefficient

    sᵢ = (−1)^(k−aᵢ) 2^aᵢ.

Each factor has value 2 on a zero evaluation and −1 otherwise. Both opposite characters have the same coefficient. Put S=Σᵢsᵢ. Fourier inversion gives multiplicity (2ᵏ+2S)/9 at zero and (2ᵏ+3sᵢ−S)/9 at either nonzero point on line i. All count vectors are attainable. Consequently

    T(k) = min max(2S, 3 maxᵢ sᵢ − S),

where the minimum is over nonnegative quadruples summing to k. The expression is symmetric, so checking sorted quadruples suffices.

To establish the recurrence, choose a balanced quadruple, with all counts at most ⌈k/4⌉. Its Fourier coefficients give T(k)≤8·2^⌈k/4⌉. For an optimal quadruple, the nonnegative deficits below the maximum multiplicity have total mass T(k), and applying a nontrivial character gives an absolute value of 2^aᵢ. Thus 2^aᵢ≤T(k), so every aᵢ≤⌈k/4⌉+3. Each count is therefore at least k−3⌈k/4⌉−9. This is at least two whenever k≥52.

Removing two from every count in an optimal quadruple reduces k by eight, preserves all signs, and divides the four coefficients by four. The minimization formula gives T(k)≥4T(k−8). Adding two to every count in an optimal quadruple at k−8 proves the reverse. The short integer calculation in verify.py checks the formula for all k≤51, including T(k)=4T(k−8) at k=25,…,51. It also checks the first ten optimizing quadruples by enumerating individual subset sums.

For any group of order 9m admitting Q as a quotient, k dissociated terms require m≥M(k). In particular, whenever k≥3 and 0≤9m−2ᵏ<T(k), one has D±(C₃ ⊕ C₃ₘ)=k. Indeed k terms are ruled out and the cyclic factor contains k−2 dissociated binary powers. The extremum M(k) is exact for the projection problem. The inequality gives a sufficient condition for the Davenport value.

## Fixed higher ternary rank

Let d≥2 and replace Q by F₃ᵈ. Define T_d(k)=3ᵈM_d(k)−2ᵏ. Write P=(3ᵈ−1)/2 and H=(3^(d−1)−1)/2. For all sufficiently large k depending only on d,

    T_d(k+2P) = 2^(2H) T_d(k).

Indeed there are P projective vector directions and P projective characters. Each projective hyperplane contains H projective points. For a multiset with counts aⱼ let hᵢ be its occupancy on hyperplane i. Balanced aⱼ yield hᵢ≤H⌈k/P⌉. Fourier inversion gives T_d(k)≤(3ᵈ−1)·2^(H⌈k/P⌉). Applying each nontrivial character to the deficits of an optimal multiset gives 2^hᵢ≤T_d(k), so hᵢ≤Hk/P+O_d(1). Their sum is exactly Hk, giving hᵢ=Hk/P+O_d(1) for every i.

For a projective point j there are H hyperplanes containing j, and each other projective point shares λ=(3^(d−2)−1)/2 of them. Therefore the sum of hᵢ over hyperplanes through j equals λk+(H−λ)aⱼ. Comparing with the same identity at uniform weights k/P yields aⱼ=k/P+O_d(1), since H−λ>0. All counts of a large optimizing multiset are at least two. Adding or removing two copies of every projective direction changes k by 2P and every hᵢ by 2H. The centered nontrivial Fourier coefficients retain their signs and scale by 2^(2H), giving the claim by the same two inequalities as in the plane.

## Verification

Run the self-contained checker with Python 3:

    python verify.py

A targeted literature search by group order, invariant factors and problem name found the earlier named question. The simple pigeonhole argument and the general projection calculation agree. Publication priority and external peer review are unconfirmed.
