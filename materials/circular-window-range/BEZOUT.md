# Lifting a pair of coprime parameters along a Bézout identity

Let $n>k\ge1$, and fix positive integers $h,t$ and a sign $e\in\{-1,1\}$ satisfying $hk=tn+e$. Write $w(n,k)$ for the minimum range of the circular $k$-term sums. Then
$$w(n+2h,k+2t)\le w(n,k)+2.$$
More precisely any centered discrepancy bound $D$ at $(n,k)$ produces a centered bound $D+1$ at $(n+2h,k+2t)$. This statement only concerns lifts for which the resulting window is shorter than the circumference; it holds automatically when $h\ge t$.

Take any permutation, let $a$ be its least window sum and let $R$ be the width. Put $T=n(n+1)/2$ and $x_j=s_{jk}-a$. The $h$ adjacent windows in this order take $t$ complete laps around the permutation, plus the first entry once more if $e=1$, or with the preceding entry omitted if $e=-1$. Their totals thus permute an integer interval with endpoints $L,U$, equal to $tT+1,tT+n$ for $e=1$ or $tT-n,tT-1$ for $e=-1$. The weights on the digit word $x$ run through $[L-ha,U-ha]$. The converse recovers a permutation exactly as in the [two-progression proof](README.md): $\gcd(h,n)=\gcd(k,n)=1$ follows from $hk-tn=\pm1$.

With $\mu=k(n+1)/2$, the two endpoints satisfy
$$L/h=\mu-(n-1)/(2h),\qquad U/h=\mu+(n-1)/(2h).$$
Under $n'=n+2h$, $k'=k+2t$, the coefficient identity and sign stay the same. The new mean differs by the integer $d=kh+t(n+1)+2ht$. Thus $L'/h=L/h+d-1$ and $U'/h=U/h+d+1$. Set $a'=a+d-1$. Splicing the $2h$-edge excursion at a maximal $h$-window gives exactly the prescribed new interval: its lower end is unchanged, its upper end increases by $2h$. Its digits lie in $[0,R+2]$, so the new permutation's window sums lie in $[a+d-1,a+R+d+1]$. Both ends relative to the mean have moved outward by one, as claimed.

One useful consequence is a family with inverse coefficient two. Suppose $k\equiv3\pmod4$, $k\ge3$, $n$ is even, $n\ge2k$, and $2n\equiv1$ or $-1\pmod k$. For the sign yielding an odd positive $h$ with $hk=2n\pm1$ we have $h\ge5$. Then
$$w(n,k)=(k+3)/2,\qquad \operatorname{disc}(n,k)=(k+3)/4.$$
To see this put $k=3+4j$, $n_0=n-2hj=(3h\mp1)/2$. The even integer $n_0$ is at least 8. Anstee–Ferguson–Griggs give $\operatorname{disc}(n_0,3)\le3/2$. Lifting $j$ times gives discrepancy at most $3/2+j$. For the lower bound, the mean is a half-integer and every arrangement has window sums at or beyond both endpoints $\mu\pm(n-1)/(2h)$ before rounding outwards. At $k=3$, the positive displacement $(n_0-1)/(2h)$ is strictly between $1/2$ and $1$. It increases by one per lift. The endpoints therefore force discrepancy $3/2+j$ on each side, proving both formulas. At $k=3$ the two residues can coincide with the previously treated progressions. [Source of the seed and general discrepancy lower bounds](https://doi.org/10.1006/jcta.2002.3304)

For this inverse-coefficient-two family the 2002 construction itself attains the sharp bound: the number of its initial steps of size three is $\lfloor n/k\rfloor=(h-1)/2$, constant along each lift. The same two oriented insertions track its peak exactly. The precise bound here is a sharper evaluation of the old explicit permutation. The general transfer works from an arbitrary seed permutation. [Independent audit, including the historical comparison](AUDIT.md) · [Direct test of 680 inverse-two constructions](check_bezout.py)

This transfer applies to additional residue classes. It does not settle the general coprime conjecture of Anstee, Ferguson and Griggs. The first two progressions alone suffice to answer the separate 2026 range question.

For the complementary class $k\equiv1\pmod4$ the five-window seed now determines both parities of $n$. [Exact five-window construction](inverse-two/FIVE-SEED.md) · [General formulas and independent review](inverse-two/AUDIT-BASE5.md)
