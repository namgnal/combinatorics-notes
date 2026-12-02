# Independent review of the 43-bin lift for linear Steiner sequencings

The construction proves $\limsup L(v)/v\ge 12/43$ for ordinary orderings. The directed Lamken–Wilson hypotheses hold. The exact checks below use the 474 rational rows in `fractional_43.txt`. I separately read the decomposition theorem in two published papers that reproduce it and checked an example with antiparallel arcs of the same color. The original publisher record identifies the paper; the original typeset theorem page was unavailable in this audit.

## The cited theorem

E. R. Lamken and R. M. Wilson, *Decompositions of Edge-Colored Complete Graphs*, J. Combin. Theory Ser. A **89** (2000), 149–200, Theorem 1.2. Fix a finite family of finite simple digraphs with arcs colored in $[r]$. Simplicity refers to an ordered vertex pair. There are no loops and at most one arc from $u$ to $v$ in each template. The host has one arc of each color on every ordered pair of distinct vertices. Denote by $\mu(G)$ the vector of arc counts by color and by $\tau(G,u)$ the vertex indegrees and outdegrees by color. The family must admit a strictly positive rational identity $\sum_G c_G\mu(G)=\mathbf{1}_r$. For sufficiently large $t$ a color-preserving decomposition of the host exists when $t(t-1)\mathbf1_r$ belongs to the integer span of the $\mu(G)$ and $(t-1)\mathbf1_{2r}$ belongs to the integer span of the $\tau(G,u)$. The threshold depends on the fixed family. [Original publisher record](https://doi.org/10.1006/jcta.1999.3005) · [Jiuqiang Liu, Theorem 2.1 and definitions, specifically identifying original Theorem 1.2 when $\lambda=1$](https://cfc.nankai.edu.cn/_upload/article/files/c6/e1/a2c52bf04b1896f59003b5993582/34745f35-0c47-4176-995c-f0ecd0267575.pdf#page=4) · [Chee et al., Theorem 3, p. 2, and antiparallel same-color example on p. 3](https://arxiv.org/pdf/1401.3925#page=2)

## The arithmetic and local inventory

For each stored row $(i,j,k,p,q)$ use its sorted bin tuple and its reflection $(42-k,42-j,42-i)$, each with coefficient $p/(2q)$. An independent rational accumulation over the six ordered pairs of **slots** of each reflected tuple gave 948 distinct positive templates. All 1,849 distinct arc colors $(a,b)$ have total coefficient exactly 1, including all 43 colors $(a,a)$. The minimum bin span is 13. Even when bin names coincide, each template has three distinct fine vertices and one arc in each direction between every pair. Thus a diagonal color is an ordinary arc on two distinct vertices.

Let $D=8233363064743937025691716$, the least common multiple of the denominators of the 948 coefficients. Taking $Dc_G$ copies of each arc-count vector realizes $D\mathbf1_r$ by nonnegative integers. In each template, summing vertex degree vectors over its three vertices counts every arc once on its outgoing coordinate and once on its incoming coordinate. The same inventory therefore realizes $D\mathbf1_{2r}$. When $t\equiv1\pmod D$, both required target vectors are nonnegative integer combinations. Here $6\mid D$, so $43t\equiv1\pmod6$ as well. The more conservative choice $t\equiv1\pmod{6D}$ works verbatim. There are arbitrarily large such $t$ above the theorem threshold. There is no need to compute the exact Lamken–Wilson ideals.

## Why the colored decomposition gives triples

Use the actual points $(a,u)$ where $0\le a<43$ and $0\le u<t$. In any copy of a template, the first entry of the color on each arc leaving its fine vertex $u$ consistently specifies a bin $a$. This follows directly from its color-preserving isomorphism with the template. Conversely, for a pair $(a,u),(b,v)$ with $u\ne v$, the host arc $u\to v$ of color $(a,b)$ belongs to precisely one template copy. That same copy contains $v\to u$ of color $(b,a)$ because the template is bidirected. Thus exactly one resulting triple contains the pair. This argument also treats $a=b$. A copy uses three distinct fine coordinates. Pairs with identical fine coordinate remain for the filler.

For that filler the following seven base triples on $\mathbb Z_{43}$ suffice:
$$
(0,18,19),\ (0,20,22),\ (0,3,13),\ (0,4,15),\ (0,5,17),\ (0,6,14),\ (0,7,16).
$$
I developed all seven under translation. They give 301 distinct triples and exactly one occurrence of each of the 903 pairs. The minimum of $\max B-\min B$ among these 301 triples in the integer order $0,\ldots,42$ is 13. Use one copy in each fixed-$u$ fiber.

Order the actual points by $at+u$. For a template whose extreme bin labels differ by at least 13, the position difference of the extreme points is at least $13t-(t-1)=12t+1$. In a fixed fine coordinate a filler triple has span at least $13t$. A window of $12t+1$ positions has length $12t$ measured in edges, so it contains no block. The construction therefore yields $L(43t)\ge12t+1$ throughout the resulting infinite progression.

## Independent recheck of the subsequent 97-bin certificate

The same directed theorem applies to the file `fractional_97.txt.gz`. Using a separate standard-library rational sum over all six ordered slot pairs, I obtained 4,792 distinct positive reflected templates and precisely unit mass on each of 9,409 ordered colors after division by 2. Every coarse span is at least 29. A common denominator of the halved weights has 131 decimal digits and is divisible by 6. Developing the 16 standard Skolem starters for $97=18\cdot5+7$ gave 1,552 blocks, each of the 4,656 unordered pairs once, and minimum linear span 28. Cross-fine blocks consequently have span at least $28t+1$, and fixed fine coordinate blocks at least $28t$. This verifies $L(97t)\ge28t$ for sufficiently large $t$ on the specified progression. [Project lift and certificates](FRACTIONAL-LIFT.md)

The same hypotheses apply to the 97-bin lift. Independently expanding its 2,396 rational rows produces 4,792 distinct labelled patterns, with total weight exactly 2 in each of the 9,409 ordered colors. The 97-point cyclic seed has minimum covering span 28; hence its ordinary span is at least 28. [Exact checks for both sizes](verify_fractional.py) · [Seed and constructions](../verify_skolem_family.py)
