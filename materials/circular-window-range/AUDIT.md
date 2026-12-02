# Independent audit of the fixed-quotient induction

The induction proves the sharp range for both signs when $k\ge2$, with one complementary exception in the minus progression. It also gives the sharp absolute discrepancy. For odd $k$, the permutation in the proof of Theorem 13 of Anstee, Ferguson and Griggs (2002) already achieves the predicted sharp centered bound on these progressions. The exact evaluation of their construction follows from the insertion argument below. Their published theorem states weaker bounds in this case. Priority for that permutation belongs to the 2002 authors.

## Reformulation

Fix positive $q$, let $n=qk+e>k\ge2$, where $e\in\{-1,+1\}$. All cyclic indices start at zero. Put $T=n(n+1)/2$, $m=\lfloor kn/2\rfloor$, $p=kn\bmod 2$ and $b=qp/2$. When $p=1$, $q$ is even, so $b$ is always integral. Write $s_t$ for the sum of the $k$ entries from position $t$, $x_j=s_{jk}-m$, and $A_j=\sum_{h=0}^{q-1}x_{j+h}$.

* For $e=+1$, the $q$ disjoint blocks of length $k$ miss the entry at $jk-1$. Thus $A_j=T-\pi_{jk-1}-qm=b+n-\pi_{jk-1}$, and the set of $A_j$ is $[b,b+n-1]\cap\mathbb Z$.
* For $e=-1$, the blocks cover the complete cycle and the entry at $jk$ twice. Thus $A_j=T+\pi_{jk}-qm=b+\pi_{jk}$, and the set is $[b+1,b+n]\cap\mathbb Z$.

Conversely any cyclic integer word with the indicated $q$-window values determines a permutation uniquely through these formulas, since $j\mapsto jk\pmod n$ is bijective. Compare the actual normalized $k$-sums of that permutation with the proposed word. The difference has all $q$-sums zero, and hence its $j$-th and $(j+q)$-th coordinates agree. As $\gcd(q,n)=1$, the difference is constant, and $q$ times this integer is zero. This proves both necessity and sufficiency.

The average $k$-sum, in normalized coordinates, is $(k+p)/2$, so the target interval $[0,k+p]$ is centered.

## Splicing at a maximum

View the word as a closed walk whose states have $q-1$ slots. A directed edge appends one letter, takes the last $q-1$ letters as the new state, and has weight equal to the sum of all $q$ letters. Let $B$ be the largest old weight, supported by letters $v_1,\ldots,v_q$. At either endpoint of this edge there is a closed baseline walk of length $2q$ repeating these letters in the cyclic phase determined by that endpoint. Each baseline edge has weight $B$.

There is a closed walk from $0^{q-1}$ to itself whose emitted letters are $2^q,1,0^{q-1}$. Its weights are $2,4,\dots,2q,2q-1,2q-3,\dots,1$. Reversing its traversal and reversing the order of the slots in each state gives a second valid directed walk, emitting $1,2^q,0^{q-1}$; its weights are the reverse list. These walks also work for $q=1$, with empty state. Equivalently one deletes the zero self-loop of the cyclic word $0^q2^q1$.

Add the slot values of either of these walks to the baseline in the corresponding phases. The initial and final states still equal the selected old state. Inserting this excursion preserves all old edge weights and supplies every weight in $[B+1,B+2q]$ exactly once. The letters increase by at most two. The parameters change to $k'=k+2,n'=n+2q$, with identical $p,b$ and the same lower endpoint for the required $q$-weights. The converse above therefore recovers a genuine permutation, and the normalized range remains inside $[0,k'+p]$.

Theorem 3 of Anstee–Ferguson–Griggs gives a centered seed at $k=2,n\ge3$, with absolute deviation 1. Theorem 4 gives deviation at most 2 for $k=3,n\ge6$, improving automatically to $3/2$ when $n$ is even because the deviations are half-integral. At $n=4,k=3$ use complements of single entries. At $n=5,k=3$ use complements of length-two windows. This establishes the common upper bound.

## Exact optima and exceptions

For every permutation with ordinary $k$-sums in $[L,L+W]$, the interval of unnormalized $q$-weights has width $n-1$ and lies inside $[qL,q(L+W)]$.

* For $e=+1$, $W\ge k$, and equality forces $qL=T-n$, or $L=kn/2$. Thus $w(qk+1,k)=k+p$ for every $q\ge1,k\ge2$.
* For $e=-1,q\ge3$, $W\ge\lceil(qk-2)/q\rceil=k$. If $W=k$, the upper and lower ends of $[T+1,T+n]$ imply $T-1\le qL\le T+1$. When $p=1$, $q\ge4$ is even and $T=nqk/2\equiv q/2\pmod q$. This interval contains no multiple of $q$, including at $q=4$. Consequently $w(qk-1,k)=k+p$.
* For $e=-1,q=2$, complementing each physical window gives $w(2k-1,k)=w(2(k-1)+1,k-1)=k-(k\bmod 2)$. For $k=2$, the complementary singleton gives the same answer. The sharper value for odd $k$ here is already an immediate consequence of the plus case with an even window length. The case $q=1,e=-1$ is outside $n>k$.
* For $k=1$ separately, $w(n,1)=n-1$. At $k=n$ every sum is $T$.

The attaining intervals are centered, including the complementary case. Thus the absolute discrepancy equals $w(n,k)/2$. For even $k$ the necessary centered witness follows directly from Anstee–Ferguson–Griggs, Corollary 6. For $n>2k$, their Corollary 12 already gives its exact absolute discrepancy.

## Exact evaluation of the pre-existing odd-window construction

Let $k\ge3$ be odd. Set $a=\lfloor n/k\rfloor$, and read the AFG permutation in step-$k$ order $\sigma_j=\pi_{jk}$. In their proof of Theorem 13, its increasing run consists of $1,4,\dots,3a+1$, followed by every second integer beginning at $3a+3$ through the largest permitted value. The rest of the integers appear in decreasing order. At $k=3$ these are exactly the two permutations in their proof of Theorem 4, so that very order is a centered seed when $n\ge6$. For smaller admissible $n=4,5$, direct evaluation gives the required upper bound.

Apply value complementation $v\mapsto n+1-v$ to the physical permutation in the plus case. This preserves centered discrepancy and range. The resulting $q$-window weights, in cyclic order, are $b-1+\sigma_{j+q}$ in the plus case and $b+\sigma_j$ in the minus case. Consequently both have the AFG order up to rotation and an additive constant.

On passing from $k,n$ to $k+2,n+2q$, the quotient $a=q$ or $q-1$ stays fixed. Every old integer of the AFG order stays in its place relative to the other old integers. There are two ways the increasing run can end.

* If its old last integer is $n$, insert after $n$ the new integers with offsets $2,4,\dots,2q,2q-1,2q-3,\dots,1$.
* If its old last integer is $n-1$, the old first descending integer is $n$. Insert immediately before $n$ the offsets $1,3,\dots,2q-1,2q,2q-2,\dots,2$, relative to $n$.

These are precisely the two maximum-edge splices, in the first case at its terminal state and in the second at its initial state. The $q$-window weight order determines the normalized word up to the same rotation by the injectivity proof above. Induction therefore shows that the actual 2002 permutation has the stated centered bound for both signs throughout the odd-$k$ family. It attains the sharp range wherever the lower bound is $k+p$. The exceptional $q=2$ minus case has a sharper complementary witness when $k$ is odd.

## Literature scope

Anstee, Ferguson and Griggs prove the exact even-window discrepancy on the normalized ±1 progression, the seeds, and weaker bounds for arbitrary coprime odd windows. The precise claim established here for their Theorem 13 construction was not stated in that paper. Their Theorem 11 assumes $n>2k$, and Conjecture 14 concerns all coprime residues subject to the discrepancy parity. For the ±1 residues after window normalization, the present argument attains the parity-rounded lower bound. In particular, for odd $n,k$ the literal real-valued bound $k/2$ in Theorem 11 has to be rounded up to an integer before discussing equality. [AFG author manuscript, Theorems 3, 4, 11 and 13, Corollary 12 and Conjecture 14](https://people.math.sc.edu/griggs/disc.pdf) · [2002 journal article](https://doi.org/10.1006/jcta.2002.3304)

Higashitani and Kurimoto, Theorem 1.1, determine the optimal one-sided upper excess for the normalized ±1 progressions. Value complementation supplies the same optimal lower excess for a possibly different permutation, so twice their one-sided result already bounds every full range below. Their own illustrated permutations do not generally give the sharp centered upper bound. Their Example 3.2$b$ for $(26,5)$ has actual sum interval $[49,70]$, and Example 4.2$b$ for $(24,5)$ has $[45,65]$. The optimum in each instance is width 5. [2019 article](https://doi.org/10.1016/j.disc.2019.05.031)

Yang and Zhang ask in their 2026 conclusion for the exact ranges on $n=qk+1$ beyond $q=1,2,k$. The statement proved above answers that question. Their separate Problem 1 concerns the multisets of optimal window sums at $n=k^2+1$ and is not resolved by existence of one attaining permutation. I found no general published sharp two-sided formula for the odd-window ±1 residue classes in searches by consecutive discrepancy, consecutive sums, optimum range and equivalent cyclic interval labeling terminology. This assessment concerns the evaluation and the general splice, with the explicit order attributed above. [2026 journal article](https://doi.org/10.3390/math14081252)

## Reproduction

Run `python audit_lift.py` from this directory. The independent standard-library implementation checks two signed inverses, both excursion orientations, and the AFG-to-AFG cyclic identity. The tested ranges are $1\le q\le20$, both admissible signs, $2\le k\le19$, and $n\le381$. The run executed 1,950 permutation round trips, 312 AFG-to-AFG identity checks and 18 sharp complementary witnesses in the exceptional minus family. These finite checks supplement the proof above.

## Addendum on the Bézout transfer

For $hk=tn+e$ with $e=\pm1$, the interval of true $h$-window totals has width $n-1$ and midpoint $h\mu$, where $\mu=k(n+1)/2$. The midpoint follows also by averaging, since the totals form an interval of consecutive integers. The inverse reconstructs the physical permutation at $jk$ for $e=+1$ or at $jk-1$ for $e=-1$. The periodic difference argument applies since $\gcd(n,h)=\gcd(n,k)=1$. These properties persist at $n'=n+2h,\ k'=k+2t$. With $d=\mu'-\mu=kh+t(n+1)+2ht$, the ordinary lower and upper totals move by $h(d-1)$ and $h(d+1)$, respectively. The translated digit minimum $a'=a+d-1$ therefore preserves the lower digit-weight endpoint and increases the upper endpoint by $2h$. Splicing gives a width increase of at most 2 and an absolute discrepancy increase of at most 1. States are defined from the periodic word, so the transfer also works for $h>n$. I independently tested 236 small parameter tuples and arbitrary seed permutations in this formulation, including 124 with $h>n$, by reconstructing and measuring the resulting physical permutation.

For the inverse-coefficient-two family write $k=3+4j$, $hk=2n+e$, and $n_0=(3h-e)/2$. Here $h$ is odd and at least 5, $n_0$ is even and at least 8, and $1/2<(n_0-1)/(2h)<1$. At the final stage the corresponding displacement is $j+(n_0-1)/(2h)$. The mean stays half-integral. The average of the $h$ windows attaining the least total does not exceed $\mu$ minus this displacement, and the analogous average at the greatest total is $\mu$ plus this displacement. Integrality forces a sum on each side at distance at least $j+3/2$. The length-three seed supplies the matching upper bound by transfer. Thus the claimed $w=(k+3)/2$ and $\mathrm{disc}=(k+3)/4$ both follow.

The sharp witness can again be chosen as the published AFG permutation. In this family $a=\lfloor n/k\rfloor=(h-1)/2$ is constant. The $h$-weight sequence, after value complementation for the omitted-entry sign and a rotation, equals a constant plus $\sigma$. At each stage its ordered extension by $2h$ happens at the peak with the same two orientations proved above; the AFG Theorem 4 seed matches the construction at $k=3$. Although their Theorem 11 already gives the sharp lower bound for absolute discrepancy after half-integer rounding, their Theorem 13 does not state the matching upper bound in this family. Higashitani–Kurimoto, Theorem 1.3, gives a weaker one-sided conclusion on one of the half residues. Searches by these residues and by low-discrepancy consecutive sums found no prior statement of the full transfer or the exact two-sided formula. [AFG, Theorems 4, 11, 13](https://people.math.sc.edu/griggs/disc.pdf) · [Higashitani–Kurimoto, Theorem 1.3](https://arxiv.org/abs/1801.00416)
