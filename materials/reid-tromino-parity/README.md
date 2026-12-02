# Two infinite families in Reid’s parity conjecture for L-tromino tilings

**Result.** Stretch each cell of the three-cell L tromino to an $m$-by-$n$ rectangle. Write $T(m,n)$ for the number of tilings of the resulting region by unit L trominoes, using all four orientations and distinguishing placements. For every positive integer $n$, $T(10,n)$ and $T(12,n)$ are even. Reflection in the diagonal also gives the cases where the second parameter equals 10 or 12.

Michael Reid’s Conjecture B predicts odd parity exactly when both dimensions are equal to the same power of two. Propositions 3.2, 3.4 and 3.13 cover odd dimensions and dimensions 2, 4, 6 and 8. On page 130, Reid reports even counts for $m=10$ up to $n=2,000,000$ and gives 277,094,400 as the cutoff for the recurrence bound used in the paper. The argument below gives a cutoff of 1,100 for this case and of 896 for $m=12$. Searches for the paper title, Conjecture B, and subsequent work on parity of stretched L-tromino reptilings on 2026-12-02 did not locate a prior proof of these two infinite families. The result has not received external review. [Reid, *Parity and tiling by trominoes*, Australasian Journal of Combinatorics 40 (2008), 115–136](https://ajc.maths.uq.edu.au/pdf/40/ajc_v40_p115.pdf)

## Row profiles

Work over the two-element field. Index the coordinates of a vector by the subsets $S$ of the columns $0,\ldots,w-1$. Let $v_w(k)[S]$ be the parity of the number of tilings of $k$ whole rows of width $w$, with precisely the squares in $S$ attached in row $k+1$. For $k=0$, only $S=\varnothing$ has a tiling, since a single row cannot contain an L tromino. Denote this vector by $e$.

When filling a row, the profile from the preceding row determines which cells are already filled. Cover the others, allowing tiles to extend into the next row. A tile spans exactly two rows, so this gives a fixed linear map $M_w$ and $v_w(k)=M_w^k e$. In the Python verifier, each row transition uses the two-row primitive blocks in Reid’s Figure 4.1. The one-column block skips an incoming occupied cell. The four two-column blocks are single trominoes. The remaining primitive block is a full $2$-by-$3$ rectangle with two tilings and zero contribution in this field. The C++ verifier constructs the transfer directly from the four placements at the first empty cell, using a sliding row-major window and excluding placements crossing a boundary.

## The gluing functional

Orient the board with $n$ rows of width $m$ on top and $n$ rows of width $2m$ on the bottom, both left-aligned. All tiles either touch the first $n-1$ rows or touch the bottom $n$ rows. They cannot do both. A tile meeting neither part would have to lie entirely in one row, which is impossible. Thus each tiling splits uniquely. The two parts together must cover the remaining interface row of width $m$. Write $[m]=\{0,\ldots,m-1\}$. A boundary state $S$ from the top has the unique complementary state $[m]\setminus S$ from the bottom, supported in the left $m$ columns. Reading the lower strip from bottom to top preserves counts by horizontal reflection.

Consequently the desired parity $s_n$ is
$$
s_n=\sum_{S\subseteq[m]}v_m(n-1)[S]\;v_{2m}(n)[[m]\setminus S]
\qquad (n\geq 1).
$$
This is a fixed linear functional on $v_m(n-1)\otimes v_{2m}(n)$.

## Certificate and induction

For each row in the table, use $P_w(x)=\sum_{j\in E_w}x^j$. Both verifiers check the identity $P_w(M_w)e=0$ on **every** one of the $2^w$ coordinates. A set bit represents an odd exact count, and XOR performs addition in the field.

| $w$ | Exponents $E_w$ |
|---:|---|
| 10 | 5, 11 |
| 12 | 4, 8 |
| 20 | 10, 16, 40, 58, 64, 76, 82, 88, 94, 100 |
| 24 | 34, 40, 42, 52, 58, 60, 64, 72, 78, 80, 82, 84, 92, 94, 96, 98, 100, 106, 108, 112 |

Because $P_w$ is monic, the span $V_w$ of $e,M_we,M_w^2e,\ldots$ has dimension at most $d_w=\deg P_w$ and is invariant under $M_w$. Applying any power of $M_w$ to the identity gives the same recurrence for all later vectors, including their projections to interface coordinates.

The successive tensor states are obtained by iterating $M_m\otimes M_{2m}$ on $V_m\otimes V_{2m}$. This space has dimension at most $D=d_md_{2m}$. By Cayley–Hamilton the tensor states, hence their images $s_n$, obey a homogeneous monic recurrence of order at most $D$, starting at $n=1$. Both implementations compute the following consecutive initial parities with the gluing formula and the verified vector recurrences.

| $m$ | $d_m$ | $d_{2m}$ | $D$ | Odd values among $s_1,\ldots,s_D$ |
|---:|---:|---:|---:|---:|
| 10 | 11 | 100 | 1,100 | 0 |
| 12 | 8 | 112 | 896 | 0 |

The recurrence propagates zero parity indefinitely, which proves the result.

As a control on the boundary convention, the Python verifier also counts six entire boards directly by exact cover. It reproduces $T(1,1)=1$, $T(2,2)=1$, $T(2,3)=8$, $T(3,3)=4$, $T(4,3)=72$ and $T(4,4)=409$, then checks each parity by the gluing formula.

## Reproduction

Run from this directory on a 64-bit machine. Python 3.10+ needs only its standard library. The optional C++ verifier uses standard C++17. The compiler can use BMI2 when built with `-march=native`. The default build uses a portable implementation.

```sh
python3 reid_certificate.py 10 12
c++ -O3 -std=c++17 reid_geometry.cpp -o ./reid-geometry
./reid-geometry 10 12
```
