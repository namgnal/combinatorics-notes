# Two high-multiplicity domination numbers for the queen graph

The queen graph $Q_n$ has the squares of the $n\times n$ board as vertices. Distinct squares are adjacent when they share a row, column or diagonal. Let $\gamma_k(Q_n)$ be the minimum size of a set of occupied squares such that every empty square has at least $k$ occupied neighbors. The two parameter families below appear in Section 5 of [Paul A. Burchett's paper](https://doi.org/10.61091/um124-04), *Utilitas Mathematica* 124 (2025), 53–81. The parity assignments in the introduction and the discussion differ. These formulas follow the explicit question in the discussion.

**Proposition.** For even $n\ge4$, $\gamma_{4n-8}(Q_n)=n^2-5$. For odd $n\ge5$, $\gamma_{4n-9}(Q_n)=n^2-7$. The remaining odd case is $\gamma_3(Q_3)=4$.

**Reduction.** Each perimeter square has exactly $3(n-1)$ neighbors. Its row and column supply $2(n-1)$ and its two diagonals together supply $n-1$. If $k>3(n-1)$, every perimeter square is necessarily occupied. Each interior square sees exactly eight perimeter squares, one along each queen ray. The assignments on the interior therefore correspond bijectively to the feasible assignments on an $(n-2)\times(n-2)$ board at threshold $k-8$. They have the same number of empty squares on the two boards. For even $n\ge6$ the reduction applies to $k=4n-8$ and preserves its parameter family. For odd $n\ge7$ it applies to $k=4n-9$ and again preserves the family.

**Finite checks.** The counts below are the numbers of feasible sets with $h$ empty squares. Coordinates are ordered pairs (row, column), numbered from zero. A witness on a larger board is obtained by placing the base-board pattern at its center and filling the rest.

| $n,k$ | Counts for $h=0,1,\dots$ through the last nonzero count | One maximum set of empty squares |
|---|---|---|
| 3, 3 | 1, 9, 36, 84, 126, 44 | (0,0) (0,1) (0,2) (2,0) (2,1) |
| 4, 8 | 1, 16, 120, 248, 169, 24 | (0,0) (0,2) (2,1) (2,3) (3,1) |
| 5, 11 | 1, 25, 300, 1488, 3356, 2826, 702, 40 | (0,0) (1,1) (1,2) (2,3) (2,4) (3,1) (3,2) |

The C++ verifier generates the neighbor set of each square by following all eight rays. It visits every occupancy mask. For each empty square, it takes the population count of the intersection of its neighbors with the occupancy mask. It accepts an assignment exactly when every such count reaches $k$. This directly checks 512, 65,536 and 33,554,432 masks, respectively. The Python solver constructs edges by coordinate equality and grows feasible sets of empty squares in increasing index order. Infeasibility is preserved on extending an empty set of squares that already violates a threshold. The two implementations agree on every entry of the table.

```sh
python3 queen_domination.py
c++ -std=c++20 -O2 verify_queens.cpp -o /tmp/verify_queens
/tmp/verify_queens
```

This finite computation and the reduction prove the formulas for all stated $n$.
