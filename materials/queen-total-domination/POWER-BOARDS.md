# An infinite sharp family for total domination on a queen board

Let $n=17^a+1$ for an integer $a\ge1$, and put $m=n-1$. In the ordinary queen graph, require **every** square, including an occupied square, to have at least $3n-4$ occupied neighbors. A square does not count itself. Then the largest possible number of empty squares is $(m-1)/2$. Equivalently, the least number of queens is $n^2-(n-2)/2$. This is an exact infinite subfamily of the parameter discussed in §5 and Table 1 of [Burchett (2025)](https://doi.org/10.61091/um124-04). The upper bound on empty squares is his Theorem 4.11.

## Boundary of a four-hole orbit

Number rows and columns from 0 through $m$. For $0<r<c<m/2$ place holes at the four quarter-turn rotations of $(r,c)$. On the top edge their vertical lines meet coordinates $r,c,m-r,m-c$. Their diagonal lines meet coordinates $c-r,c+r,m-(c+r),m-(c-r)$. To see this, the top-left hole supplies $c-r,c+r$, the top-right hole supplies $m-r-c$, the bottom-left hole supplies $m-(c-r)$, and the bottom-right hole supplies none. Thus the eight top endpoints, written modulo $m$, are
$$
\pm r,\quad\pm c,\quad\pm(r+c),\quad\pm(r-c).
$$
Our construction makes these eight residues distinct and nonzero. The same list rotates to the three other sides. The two corners of a side, identified modulo $m$, are both unused.

## Partition of all nonzero ports

Choose $i^2=-1$ modulo $17^a$ with $i=4$ modulo 17. The root lifts inductively: if $i^2+1$ is zero modulo $17^b$, among $i+t17^b$ with $0\le t<17$ exactly one remains a root modulo $17^{b+1}$, since $2i$ is a unit modulo 17. Put $H=\{1,-1,i,-i\}$. Multiplication by $H$ partitions the nonzero residues into sets $Hx$ of four: after dividing by the highest power of 17 in $x$, the four multipliers are already distinct modulo 17.

Multiplication by $1+i$ permutes these sets. Every cycle has length divisible by 4. In fact, if $(1+i)^j x$ is in $Hx$, divide out the power of 17 in $x$ and reduce modulo 17 to obtain $5^j\in\{1,16,4,13\}$. The class of 5 modulo that subgroup has order 4 ($5^2=8$ and $5^4=13$ modulo 17).

On each cycle select alternating sets, pairing every selected $Hx$ with its successor $H(1+i)x$. On the cycle containing $H$ choose the parity that leaves $H$ unselected. For each selected $Hx$, fold $x$ and $ix$ independently by sign into $[1,(m-1)/2]$ and put them in increasing order $r<c$. Their signed residues give $Hx$, and the signed sum/difference residues give $H(1+i)x$, because $1-i=-i(1+i)$. Folding signs or swapping coordinates preserves the union. Thus the four-hole orbits partition every noncorner endpoint on each side. There are $(m-1)/8$ orbits, hence $(m-1)/2$ holes.

## Check on all squares

Every boundary square sees at most one hole. No two holes share any queen line, since such a line through interior holes would give a common endpoint on the border. No hole lies in row or column 1 or $m-1$: the residues $\pm1$ belong to the unselected set $H$. Therefore a square at depth one sees at most three holes, since one of its row or column lines is empty of holes, and every other queen line contains at most one. At depth at least two it sees at most four. A square at depth $b$ has degree $3(n-1)+2b$ (the border degree plus two for each inward layer, as in Burchett §1). It may therefore see $1+2b$ holes. The construction satisfies this allowance at every depth. The holes attain the upper bound, completing the proof.

Run `python3 power_boards.py` for a check from the definition. It generates each construction and counts occupied neighbors on every square of the 18×18 and 290×290 boards, including occupied squares themselves as test vertices. This calculation uses four line counts, independent of the endpoint argument. Literature priority is unconfirmed.
