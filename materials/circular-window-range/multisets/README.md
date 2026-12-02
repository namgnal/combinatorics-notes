# Which distributions occur among optimal circular permutations?

Yang and Zhang's separately numbered Problem 1 asks which multisets of $k$-window sums occur for optimal permutations of $1,\ldots,k^2+1$. Here the complete list is determined for $2\le k\le5$. In every dimension the least conceivable number of intermediate sums is attained exactly when $k$ is even; the arrangements attaining that bound can also be classified and counted. The general list of multisets is still open. [Yang and Zhang, §3.6, Problem 1](https://doi.org/10.3390/math14081252)

Write $n=k^2+1$, $m=kn/2$. An optimal arrangement has all its sums between $m$ and $m+k$. A profile $(h_0,\ldots,h_k)$ counts the sums equal to $m,m+1,\ldots,m+k$, respectively. Rotation of an arrangement is ignored; orientation is retained.

| $k$ | $n$ | distinct profiles | oriented optimal arrangements up to rotation | minimum number of intermediate sums |
|---:|---:|---:|---:|---:|
| 2 | 5 | 1 | 2 | 1 |
| 3 | 10 | 1 | 6 | 4 |
| 4 | 17 | 7 | 110 | 3 |
| 5 | 26 | 192 | 7,726 | 8 |

The two unique profiles at $k=2,3$ are $(2,1,2)$ and $(3,2,2,3)$. At $k=4$ the source gives the example $(7,1,1,1,7)$. It accounts for 48 of the 110 arrangements. [All 201 profiles and their exact counts](counts.txt)

## Finite completeness

Read the centered sums $x_j=s_{jk}-m$ in step-$k$ order. By the [window inversion](../README.md) this is a bijection to cyclic words on $0,\ldots,k$ whose ordinary $k$-window weights take every integer from 0 through $k^2$ exactly once. Rotations correspond. The unique zero weight forces a run of exactly $k$ zeros, and the unique maximal weight forces a run of exactly $k$ copies of $k$. Fix the zero run at the origin.

The first enumeration tries every possible start of the maximal run and recursively fills every other digit. After assigning a digit it computes the newly completed weight and rejects the branch if that weight was used. After the original positions, it appends the first $k-1$ zeros to check every wrapping window. Each accepted word has precisely $n$ distinct weights in a set of size $n$, and each valid oriented arrangement occurs once. [Word enumeration](hist.cpp)

A second enumeration constructs two paths between the constant states of length $k-1$ and joins them when their weight sets are complementary. It reproduces every row and multiplicity through $k=5$. A third enumerator places the actual integers in circle order and independently recovers the first three rows of the summary, through $k=4$. It fixes the maximum at position zero and uses the fact that the disjoint $k$-blocks immediately after it all sum to $m$. [Path-set enumeration](paths.cpp) · [Permutation enumeration](physical.cpp)

## The sharp sparsity threshold

Exactly $k(k-1)$ of the weights in $[0,k^2]$ are nonmultiples of $k$. Each of them needs an intermediate digit, and each digit belongs to only $k$ windows. Therefore at least $k-1$ intermediate sums are required. At equality, each intermediate digit $r=1,\ldots,k-1$ occurs exactly once. The $k$ windows through $r$ have weights $r+kt$, where $t$ must run monotonically from 0 to $k-1$ or back: the weights are distinct and a shift changes $t$ by at most one. Thus each marker separates a run of zeros from a run of $k$'s. Among the gaps between markers exactly one must contain a direct, unmarked change of endpoint type. The number of changes around a circle is even, so $k$ is even.

Conversely take $k$ alternating constant runs of endpoint digits. One zero run and one $k$ run have length $k$, all others length $k-1$. Mark all but one junction with the distinct digits $1,\ldots,k-1$ in any order. The windows through a marked junction cover precisely its nonzero residue class, and the unmarked junction together with the two long runs supplies the multiples of $k$. Every equality case has this form. Its profile is
$$\left(1+\binom{k}{2},1,\ldots,1,1+\binom{k}{2}\right),$$
and it has $(k^2/2)(k-1)!$ oriented realizations up to rotation. For odd $k$ at least $k$ intermediate sums must occur; the exact minimum for all odd $k$ is undetermined. [Independent proof of the full classification](AUDIT-SPARSE.md) · [Checker for the construction and reconstructed permutations](audit_sparse.py)

The extreme endpoint and multiplicity constraints, the optimal range itself, and the single $k=4$ profile cited above already appear in the source. The targeted prior-work check on the range paper and its cited papers located no previous all-even sparsity classification or full list at $k=4,5$. Neither priority nor external peer review has been established.

To reproduce with a C++17 compiler, compile each of the three source files separately. The standard output from either `hist.cpp` or `paths.cpp` matches `counts.txt` exactly. The output from `physical.cpp` matches the first nine lines. Run `python3 audit_sparse.py` for the independent sparse-case checks.
