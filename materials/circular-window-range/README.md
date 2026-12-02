# Exact ranges for the two progressions adjacent to multiples of the window length

Place the integers from 1 to $n$ around a circle. Write $s_i$ for the sum of $k$ successive entries beginning at position $i$, and let $w(n,k)$ be the least possible value of $\max_i s_i-\min_i s_i$. For $k\ge2$ and $q\ge1$ the answer on the entire progression $n=qk+1$ is
$$
w(qk+1,k)=k+\mathbf1_{\{q\text{ even},\ k\text{ odd}\}} .
$$
The same formula holds at $n=qk-1$ for $q\ge3$. At $q=2$ on the minus progression the value is $2\lfloor k/2\rfloor$. The elementary case $k=1$ has $w(n,1)=n-1$ whenever $n>1$.

Yang and Zhang ask for the exact values for further $q$ after solving $q=1,2,k$. This determines them all. Their separately numbered Problem 1 asks which window-sum multisets occur at an optimum on the square family. A separate enumeration now classifies all optimal multisets through $k=5$ and characterizes the sparsest case for every even $k$. The full list for arbitrary $k$ is open. [Structural result and exact lists](multisets/README.md) [Yang and Zhang, §4](https://doi.org/10.3390/math14081252)

## The lower endpoints forced by the omitted or repeated entry

Use indices modulo $n$ and set $T=n(n+1)/2$. In the plus progression the $q$ consecutive windows whose starts are $i,i+k,\ldots,i+(q-1)k$ cover each position except $i-1$ once. Their sum is $T-\pi_{i-1}$. In the minus progression the corresponding sum is $T+\pi_i$. These identities bound the minimum of the window sums from above and their maximum from below by dividing the least and greatest such totals by $q$. In the plus case these two ratios are $kn/2$ and $kn/2+k$. In the minus case they are $kn/2+1/q$ and $kn/2+k-1/q$. Round the first ratio down and the second one up. For the plus family, and for the minus family with $q\ge3$, this gives a required width of at least $k+\delta$, with $\delta=kn\bmod2$. The two endpoint bounds are symmetric about the window average $k(n+1)/2$.

## Encoding a circular permutation by integer windows

Put $a=\lfloor kn/2\rfloor$, $b=q\delta/2$ (an integer), and write $x_j=s_{jk}-a$. Both $k$ and $q$ are coprime to $n$. The $q$-window weights $W_j=\sum_{t=0}^{q-1}x_{j+t}$ take every integer in an interval of length $n$ exactly once. Its first value, in increasing numerical order, is $b$ in the plus family and $b+1$ in the minus family. This follows from the preceding omitted/repeated-entry identity:
$$
 W_j+qa=T-\pi_{jk-1}\quad(+),\qquad W_j+qa=T+\pi_{jk}\quad(-).
$$

Conversely, suppose a circular word of $n$ digits in $[0,k+\delta]$ has these $q$-window weights. The displayed identities assign a different value in $[1,n]$ to every permutation position. The actual $k$-window sums of this permutation equal the proposed $a+x_j$ in the indicated order. Indeed, the difference of the two proposed and actual lists has all its $q$-window sums zero, by the same identities. Subtracting two adjacent equations shows the list has period $q$. Coprimality with $n$ makes the list constant, then its $q$-sums make the constant zero. Thus construction of the digit word suffices.

## Raising the window length by two

Fix $q$ and the choice of sign. Replacing $k$ by $k+2$ increases $n$ by $2q$ and leaves $\delta$, $b$ and the lower end of the required weight interval unchanged. Suppose a digit word for $k$ is available. Rotate it so its largest weight occurs on its first $q$ digits $B=(B_0,\ldots,B_{q-1})$, and write $H=\sum B_i$.

Regard a circular word as a walk whose current state is the last $q-1$ digits. Appending a digit gives an edge of weight equal to the sum of those $q$ digits. For $q=1$ the state is empty. In the state of $q-1$ zeros, append $q$ twos, one one, and $q-1$ zeros. The $2q$ resulting edge weights are $2,4,\ldots,2q$ followed by $2q-1,2q-3,\ldots,1$. The end state is again all zeros.

Insert a translated copy of this closed walk just before the old digit $B_{q-1}$. Start in state $(B_0,\ldots,B_{q-2})$. To each appended digit add the corresponding element of the $q$-periodic repetition of $B$, starting in phase $B_{q-1}$. Each edge now gains weight $H$. After $2q$ edges the phase and state are back where they began. Every old edge remains, the new weights are exactly $H+1,\ldots,H+2q$, and every new digit belongs to $[0,k+2+\delta]$. The converse above yields the required permutation for $k+2$.

## Starting values and boundary cases

For $k=2$ the two-sided discrepancy from the mean is at most 1. For $k=3$, $n\ge6$, it is at most 2. In the latter case it is at most $3/2$ when $n$ is even, since every deviation is then a half-integer. These are classical theorems of Anstee, Ferguson and Griggs. In both cases the available permutation fits inside $[a,a+k+\delta]$, which supplies the initial word. Each parity of $k$ is now covered by induction. For $q=1$ in the plus family each window omits just one entry, giving width $k$ directly. For $q=2$ in the minus family complementing the window gives $w(2k-1,k)=w(2(k-1)+1,k-1)$, giving the stated exception including $k=2$. These observations cover the small seeds. [Anstee–Ferguson–Griggs, Theorems 3 and 4](https://people.math.sc.edu/griggs/disc.pdf)

## Prior results, verification and scope

- In 2002 Anstee, Ferguson and Griggs already obtained two-sided discrepancy $k/2$ for even $k$ on both progressions. Their Corollary 12 covers that family directly, and their Theorem 4 gives the $k=3$ seed. The exact even-$k$ range follows on combining their bound with the elementary range lower bound. The results also appear as Theorem 2.4 in Higashitani and Kurimoto. [2002 paper](https://doi.org/10.1006/jcta.2002.3304) · [2019 summary](https://arxiv.org/pdf/1801.00416#page=5)
- Higashitani and Kurimoto's 2019 Theorem 1.1 gives exact *one-sided* maximal sums for $n\equiv\pm1\pmod k$. An arrangement attaining a bound above the mean need not simultaneously attain the reflected bound below it. For example their printed permutation in Example 3.2(b), $n=26,k=5$, has maximum 70 and minimum 49, giving range 21. The exact minimum range at these parameters is 5, also covered by the 2026 square construction. [2019 proof and example](https://arxiv.org/pdf/1801.00416#page=8) · [2026 square construction](https://doi.org/10.3390/math14081252)
- The [independent audit](AUDIT.md) identifies the odd-window attaining order explicitly in the proof of Theorem 13 of the 2002 paper. Its authors gave weaker bounds for that order. The insertion argument sharpens the evaluation of their published permutation on these progressions. The constructive priority for that permutation belongs to Anstee, Ferguson and Griggs. Searches for the range paper and citing articles, the equivalent two-sided discrepancy, and the coprime residue-class conjecture located the preceding results. Priority has not been established. For the above parameter families the constructions attain both rounded endpoint bounds at once, giving exact minimum two-sided discrepancy equal to half the stated range. The [general insertion rule](BEZOUT.md) also yields a family with inverse coefficient two. The general coprime conjecture includes further residues.
- Run `python3 verify.py`. The script uses the explicit coprime seeds in the 2002 paper, constructs permutations by insertion and recovery, and measures their ordinary cyclic window sums. It also calculates exact optima through $n=10$ independently of the construction by testing permutations up to rotations and reversals. The grid covers 2,277 constructed permutations and 747,879 windows. [Constructor and finite verifier](verify.py)
