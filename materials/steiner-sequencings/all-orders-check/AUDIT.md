# Audit of the all-admissible cyclic Steiner triple construction

The supplied Skolem/Rosa construction implies the uniform inequality $L_{\rm cyc}(v)\ge5v/18-1/2$ for every positive admissible order $v\equiv1,3\pmod6$; the usual nontrivial orders start at three. Here $L_{\rm cyc}$ is the maximum length of a block-free window over systems and cyclic orderings. The constructions are translation-invariant except at $v=9$, where the trivial lower bound of two works for every ordering of an affine plane of order three. [Problem, Blackburn–Etzion Question 5](https://arxiv.org/html/2001.09103#S8)

**Classical existence theorem.** A Langford pairing of defect $\delta$ and order $m$ uses the differences $\delta,\ldots,\delta+m-1$. An ordinary pairing covers $[1,2m]$, and a hooked pairing covers $[1,2m-1]\cup\{2m+1\}$. For $m\ge2\delta-1$ the ordinary type exists exactly at $m\bmod4\in\{0,1\}$ for odd $\delta$, and $\{0,3\}$ for even $\delta$. The complementary two residues give the hooked type. Its precise size condition is $m(m-2\delta+1)+2\ge0$, additionally allowing orders one and two for defect two. The predicate tests in the checker follow these cases. [Simpson, 1983](https://doi.org/10.1016/0012-365X(83)90008-0) · [Dyer et al., Theorem 2.2](https://ajc.maths.uq.edu.au/pdf/53/ajc_v53_p151.pdf#page=7)

**Distance check.** Write $v=6d+i$, $i\in\{1,3\}$, and $M=(v-1)/2$. In the regular starters $(0,d+p,d+q)$ the difference $q-p$ supplies the small distance in $[1,d]$. In the $i=1$ case the $2d$ endpoints fill $[1,2d]$. In the $i=3$ case they fill $[1,2d+1]\setminus\{d+1\}$. A terminal hook replaces the last allowed endpoint by the one immediately after it; this maps the high coordinate $M+1$ to its circular distance $M$. The internal Rosa hole at $d+1$ remains absent and omits precisely distance $2d+1=v/3$. The one short orbit, the translates of $(0,v/3,2v/3)$ through precisely $v/3$ shifts, fills all pairs at that distance. Every regular starter supplies a unique pair of each of its three distances, so its translation orbit covers those pairs once.

Each regular starter has shortest covering arc of edge length $d+q$. When $d+q\le M$ the unused outer gap is automatically the largest; at $d+q=M+1$, the outer gap is $M$ and the two other gaps $d+p$ and $q-p$ are at most $M$. The short orbit has shortest span $2v/3$. Thus the window count equals the minimum of the regular $d+q$ values whenever the short orbit is wider. A window of $\ell$ consecutive vertices has only $\ell-1$ edges.

**Middle block.** For $i=1$, take the nonnegative $h$ and congruent offset $e$ in $d=3h+e+1$, and put $y=2h+1$. The middle pairs are $p=y-j$, $q=y+e+1+((j+h)\bmod y)$ for $0\le j<y$. Their differences are $h+e+1,\ldots,d$, as follows by separating $j\le h$ and $j>h$ into the two opposite-parity progressions. For $i=3$, use $d=3h+e$, $y=2h$, and for $0\le j<h$ take
$$(1+j,\ y+e+h-j),\qquad(1+h+j,\ y+e+2h+1-j).$$
The differences are the same upper interval, and the second endpoint intervals miss exactly $d+1$. The central gap in either case consists of $y+1,\ldots,y+e$. The suffix starts after $T=2y+e+\mathbf1_{i=3}$.

For $e=0$ append a defect-one tail of order $h$. For $e=2$ put a difference-one pair in the gap and append a defect-two tail of order $h+1$. These yield earliest closing positions $y+1,y+2$. The originally proposed $e=10$ case also works when $h\ge6$: the ordinary Skolem-5 pairs in the gap, in distance order, are $(9,10),(2,4),(5,8),(3,7),(1,6)$. They give earliest close $y+4$ and a suffix of defect six and order $h+5$. For these three offsets the original proof works uniformly at $d\ge27$ for $i=1$ and $d\ge26$ for $i=3$.

**Shorter offset.** Replace $e=10$ by its congruent value $e=4$. The gap pairs $(1,4),(2,3)$ in local coordinates give labels 3 and 1 and first close $y+3$. Twelve consecutive suffix slots can take the remaining small labels (listed increasingly) as $(4,6),(8,12),(2,7),(5,11),(3,10),(1,9)$, giving labels $2,4,5,6,7,8$. The final tail therefore has defect nine and order $h-4$, which works for all $h\ge21$. In all cases the full endpoint count ends at the required regular endpoint or its terminal hook. This construction can be extended to every $2\le h\le20$ by using an ordinary or hooked pairing of the entire tail for labels $\{2,4,5,\ldots,h+4\}$. Nineteen such short certificates are in small_tails.txt. The included verifier checks the supplied pairs, their differences and every developed point pair.

Let $g=1,2,3$ at $e=0,2,4$. The guaranteed width is $d+y+g$. For $i=1$ this exceeds $5v/18$ by $19/18,13/18,7/18$, respectively. For $i=3$ the differences are $1/6,-1/6,-1/2$. The missing small cases use the following whole-pair witnesses in increasing difference order.

| $v$ | Endpoint type | Pairs | Minimum span |
|---:|---|---|---:|
|13|hooked|(1,2), (3,5)|4|
|27|ordinary Rosa|(8,9), (1,3), (4,7), (2,6)|7|
|31|ordinary|(9,10), (2,4), (5,8), (3,7), (1,6)|9|
|45|ordinary Rosa|(13,14), (3,5), (12,15), (7,11), (1,6), (4,10), (2,9)|12|
|49|ordinary|(14,15), (4,6), (13,16), (8,12), (2,7), (5,11), (3,10), (1,9)|14|

Orders 3 and 7 use the single short orbit and the Fano plane respectively. For order 1 the only cyclic ordering satisfies the asserted numerical lower bound.

**Finite upper bound comparison.** With $v=18x+r$, the new lower values for $r=1,3,7,9,13,15$ are respectively $5x+1,5x+1,5x+3,5x+2,5x+4,5x+4$ where the construction applies. In particular, all $v\equiv1\pmod6$ match the finite-profile upper inequality (allowing the previously handled $v=1,7,13$), and the separate fixed-residue weight proof gives $L_{\rm cyc}(18x+3)=5x+1$ for every $x\ge1$, with $L_{\rm cyc}(3)=2$. The general edge inequality alone at $5x+2$ gives slack $96-24x$ and only addresses $x\ge5$; the sharper fixed-residue argument covers the smaller cases as well. In particular $L_{\rm cyc}(21)=6$. The known 7-good example on 21 points uses an ordinary linear ordering. [All-order fixed-residue proof](../FAMILY-18x3.md) For $v\equiv9,15\pmod{18}$ a one-unit gap can persist. These comparisons use the edge inequality in [the finite upper bound](../CYCLIC-BOUND.md) and the separate $L\le v/3$ bound where a candidate lies outside that inequality's domain.

Moreover, no normalized ordinary or hooked Rosa pairing can achieve the missing one-unit improvements for these last two classes (for $x$ large enough that $d+1$ is beyond the chosen openers). If the minimum close is at least $y+1$, positions $1,\ldots,y$ must be starts of distinct pairs; their total differences sum to at least $y^2$. When $v=18x+9$, the desired $y$ is $2x+1$ and the largest $y$ available labels have sum exactly $y^2$, yet the unavailable closing position $d+1=3x+2$ inside $[y+1,2y]$ raises the minimum by $x+1$. When $v=18x+15$, the desired $y$ is $2x+2$, while the largest $y$ labels sum only to $y^2-y/2$. A stronger short-orbit weight argument in ALL-ADMISSIBLE.md excludes the higher candidate for every translation-invariant system in its natural cyclic ordering. At orders 27, 33 and 45 the separate subgroup-of-order-$v/3$ constructions actually attain the higher value, as checked by direct development. Thus the short-orbit obstruction must not be asserted for arbitrary Steiner systems with arbitrary cyclic orderings.

Run the independent checker with the following command. It validates the labels and endpoint set, counts every actual unordered pair across all developed blocks, and checks the shortest span directly. The 32 large demonstrations cover the original six rows and both improved rows at all four tail-order residues. It then checks both families for all 19 finite improved tails, the four small defect-two cases, and the exceptional orders.

~~~sh
python3 -B verify_rosa.py
~~~
