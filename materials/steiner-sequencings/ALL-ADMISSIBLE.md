# Cyclically good Steiner orderings in all admissible orders

Let L(v) be the largest integer ℓ for which some Steiner triple system of order v admits a cyclic ordering such that no ℓ consecutive vertices contain a block. For every admissible v≥159 the construction below gives

    floor((5v+19)/18) − 4 ≤ L(v) ≤ floor((5v+19)/18).

For all admissible v≥393 the additive gap 4 improves to **1**, and four of the six order classes modulo 18 attain the upper bound. The last section gives the refinement. The upper inequality uses the independently derived edge weights in the [finite bound](CYCLIC-BOUND.md). In particular L(v)/v tends to 5/18 through **all** admissible orders. The following table records the actual guaranteed window length. The parameter h and the offset e are as defined below. The last column subtracts that length from the finite upper bound.

| v | e | v as a function of h | window length | gap |
|---|---:|---|---:|---:|
| 6d+1 | 0 | 18h+7 | 5h+3 | 0 |
| 6d+1 | 2 | 18h+19 | 5h+6 | 0 |
| 6d+1 | 10 | 18h+67 | 5h+16 | 3 |
| 6d+3 | 0 | 18h+3 | 5h+1 | 0 |
| 6d+3 | 2 | 18h+15 | 5h+4 | 1 |
| 6d+3 | 10 | 18h+63 | 5h+14 | 4 |

To see the integer upper bound directly, suppose $v\ge159$ and test $\ell=\lfloor(5v+19)/18\rfloor+1$ by monotonicity. It lies between $5v/18$ and $v/3$. Put $a=18\ell-5v$; this is odd and at least 21. Substituting in the exact finite inequality in the cited proof requires $2(a-19)v+a^2-34a-3c_v\le0$, where $c_v\le13$. The left side is at least $4v-312>0$ since $a^2-34a$ is increasing at $a\ge21$. This proves the stated upper bound. The [independent source audit](ASYMPTOTIC-SOURCES.md) documents which Skolem, Langford and cyclic-development results are classical.

## Finite orders and the resulting six classes

The independent [small-order audit](all-orders-check/AUDIT.md) and its [pairing certificates](all-orders-check/small_tails.txt) extend the one-unit conclusion down to $v=13$. Thus for every admissible $v\ge13$,
$$\left\lceil\frac{5v}{18}-\frac12\right\rceil\le L(v)\le \left\lfloor\frac{5v+19}{18}\right\rfloor.$$
The upper bound below $v=159$ follows by checking the displayed edge-weight certificate on every legal gap triple for each of the finitely many orders; [the checker](verify_skolem_bound.py) verifies the sums exactly. At $v=15$ the ordinary Stinson–Veitch upper bound gives 5 directly. A separate lower construction gives 5 there.

| $v$ | Consequence |
|---|---|
| $18x+1$ | $5x+1$ |
| $18x+3$ | $5x+1$ |
| $18x+7$ | $5x+3$ |
| $18x+9$ | $5x+2$ or $5x+3$ |
| $18x+13$ | $5x+4$ |
| $18x+15$ | $5x+4$ or $5x+5$ |

The two-value ranges express the uniform guarantees. A given small order can already have a known exact value, for example 15. For $18x+3$ we have a [separate explicit proof valid at every $x\ge1$](FAMILY-18x3.md), which includes the value 6 at order 21.

## Pair slots and develop the triples

Put M=(v−1)/2. We shall specify d disjoint ordered pairs (p,q) of positive slots, with p<q and with differences q−p exhausting 1,…,d. For v=6d+1 the desired endpoint slots are 1,…,2d. For v=6d+3 they are 1,…,2d+1 with slot d+1 omitted. In either case a *hook* replaces the largest endpoint slot b by b+1. Thus after adding d to each slot, the hook replaces M by M+1; these positions have the same circular distance from zero.

For each pair form the regular starter {0,d+p,d+q} in the cyclic group of order v. Its three edge lengths are q−p and the two undirected lengths obtained by folding d+p,d+q at M. Thus across the regular starters each circular distance 1,…,M occurs exactly once, except that v=6d+3 omits distance 2d+1=v/3. Developing a starter means taking all its translates. For every one of its three distances, its corresponding edge produces every edge at that distance exactly once, since v is odd. The regular starters therefore generate no repeated pair. In the case v=6d+3, add the triples {j,j+v/3,j+2v/3}, for j=0,…,v/3−1. Each such triple is a coset of the order-three subgroup, and all omitted edges are covered once. This proves the resulting triples form an STS.

The shortest containing circular arc for an ordered triple is v minus its largest clockwise gap. For a regular starter with d+q≤M it has width exactly d+q. If d+q=M+1, the complementary gap has length M, and both other gaps are at most M, giving width M+1. A short-orbit triple has width 2v/3. Every interval of ℓ consecutive vertices has width ℓ−1. Hence if the minimum regular width is m, and m≤2v/3 when relevant, the constructed cyclic ordering is m-good.

## Middle pairs

Throughout, [u,w] denotes all integers from u through w. The offset e belongs to {0,2,10}. These three offsets represent different residue classes modulo 3.

For v=6d+1 choose e≡d−1 (mod 3) and set h=(d−e−1)/3 and y=2h+1. For 0≤i<y take

    p = y−i,    q = y+e+1+((i+h) mod y).

The left slots exhaust [1,y]. The right slots exhaust [y+e+1,2y+e]. For 0≤i≤h the difference q−p equals e+h+1+2i. For h+1≤i≤2h it equals e−h+2i. These two progressions interlace to give every difference in [h+e+1,3h+e+1] exactly once. The upper endpoint is d.

For v=6d+3 choose e≡d (mod 3) and set h=(d−e)/3 and y=2h. For 0≤i<2h take

    p = y−i,    q = y+e+1+π(i),

where π(i)=i+h+1 for i<h and π(i)=i−h for i≥h. Its values are [0,2h] with h omitted. Thus the left slots exhaust [1,y], and right slots exhaust [y+e+1,2y+e+1] with y+e+1+h=d+1 omitted, as required for the short orbit. The first half gives differences e+h+2+2i (i=0,…,h−1), and the second gives e+h+1+2j (i=h+j, j=0,…,h−1). Together they give [h+e+1,3h+e]=[h+e+1,d].

## Fill the center and the tail

The middle pairs leave a gap [y+1,y+e]. Put a=e/2. Fill this gap by adding y to each coordinate of the following Skolem pairs on [1,e].

| e | pairs |
|---:|---|
| 0 | empty |
| 2 | (1,2) |
| 10 | (1,4), (2,6), (3,8), (5,7), (9,10) |

They provide differences 1,…,a. The first right endpoint among the middle and gap pairs is y+c, where c=1,2,4 for e=0,2,10, respectively.

It remains to fill the tail. Put m=h+a and D=a+1. Take an ordinary or hooked Langford pairing of order m and defect D. Its differences are [D,D+m−1]=[a+1,h+e]. Ordinary pairings occupy [1,2m], and hooked ones occupy [1,2m−1] together with 2m+1. Translate these pairs by T=2y+e for v=6d+1, and by T=2y+e+1 for v=6d+3. In the first case T+2m=2d. In the second case T+2m=2d+1. This proves the endpoint and difference assertions, including the one replacement at the top in the hooked case. As every tail endpoint is larger than a middle or gap right endpoint y+c, the minimum regular width is exactly d+y+c. This does not exceed M+1≤2v/3 for v≥3. Substitution yields the table.

For completeness, Simpson's ordinary Langford existence criterion is m≥2D−1, with m≡0,1 (mod 4) for odd D and m≡0,3 (mod 4) for even D. For the hooked type the criterion is m(m−2D+1)+2≥0, with m≡2,3 (mod 4) for odd D and m≡1,2 (mod 4) for even D. Thus at least one type always exists when h≥a+1. This condition holds for every admissible v≥159. Indeed the e=0,2,10 thresholds on d are respectively 4,9,29 when v=6d+1, and 3,8,28 when v=6d+3. Account for the corresponding residue class in each threshold; the largest excluded admissible order from these conditions is v=157. [J. E. Simpson, *Langford sequences: perfect and hooked*, Discrete Mathematics 44 (1983), 97–104](https://doi.org/10.1016/0012-365X(83)90008-0) · [Dyer, Payne, Shalaby and Wicks, Theorem 2.2, p. 156](https://ajc.maths.uq.edu.au/pdf/53/ajc_v53_p151.pdf#page=6)

For e=0 the tail is an ordinary or hooked Skolem sequence, so the first and fourth rows are valid for every h≥1. The second row also extends to h=0,1 because the D=2 hooked criterion holds at m=1,2. Together with the finite upper bound this gives exact answers at v=18h+7 (h≥1), 18h+19 (h≥0), and 18h+3 (h≥1). At v=7 the known optimum is 3. The infinite ordinary-Skolem subsequence needs no existence theorem: given ordinary pairs of order u on [1,2u], retain them and append (4u+1−i,4u+2+((i+u) mod (2u+1))) for 0≤i≤2u. These pairs use the remaining [2u+1,6u+2], have differences [u+1,3u+1] by the first middle-pair formula, and hence give order 3u+1. Starting at order 1 gives 4,13,40,121,… . [Skolem](https://doi.org/10.7146/math.scand.a-10490) · [O'Keefe](https://doi.org/10.7146/math.scand.a-10624)

## Improvement to additive gap one

One can replace e=10 by e=4 because the offsets are congruent modulo 3. Use the same middle formulas, with e=4. For the center use (1,4),(2,3), shifted by y. These give labels 3 and 1 with smallest right endpoint y+3. Use the first twelve positions of the tail for the following fixed pairs (shifted by T).

| difference | 2 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| pair | (4,6) | (8,12) | (2,7) | (5,11) | (3,10) | (1,9) |

The fixed pairs use all twelve slots and, together with the center, yield precisely labels 1 through 8. After these twelve slots append a Langford pairing, ordinary or hooked, of defect 9 and order h−4. Its differences run from 9 through h+4. The middle again provides the remaining differences h+5 through d. The variable tail has 2(h−4) slots, so its final nominal endpoint is T+12+2(h−4)=T+2h+4, as required. Simpson's condition holds for h−4≥17, or h≥21. The hook, if present, changes the last slot exactly as before. The minimum width is d+y+3.

| class | first covered in this form | v | window length | gap |
|---|---:|---|---:|---:|
| v≡13 (mod 18) | 409 | 18h+31 | 5h+9 | 0 |
| v≡9 (mod 18) | 405 | 18h+27 | 5h+7 | 1 |

Together with the e=0 and e=2 rows, this covers all admissible v≥393 within one of the upper bound. Orders 387 and 391 are the last two orders in the displayed classes with h<21. Hence one has L(v)≥5v/18−1/2 for every admissible v≥393. On the two remaining classes 9 and 15 modulo 18 the available interval still contains two possible integers. This finite-label refinement and its fixed pairs were found independently by the packing reviewer.

## Reproducible finite checks

Run `python3 -B verify_all_orders.py` for 32 independently validated designs. Each of the initial six rows and both improved rows are tested for all four Langford order residues, both ordinary and hooked. The checker constructs its own tail by exact cover, explicitly develops every block, counts all unordered pairs and recomputes the shortest circular arc of each developed block. Run `python3 -B verify_skolem_bound.py` to check the independent Skolem recurrence and development through v=2185, the finite edge-weight formula for admissible 13≤v<1000 except v=15, and triple admissibility through v=91. [All-admissible checker](verify_all_orders.py) · [Independent recurrence and finite-bound checker](verify_skolem_bound.py)

When the block set is required to be preserved by the one-position rotation, the optimum is exact in the two remaining classes as well. Six finite examples with a three-position rotational symmetry attain the unrestricted upper bound. [Proof and explicit systems](translation-symmetry/README.md)
