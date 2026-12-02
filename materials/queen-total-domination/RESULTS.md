# Total domination by queens at threshold 3n−4

An n by n queen graph has a vertex for each square. Distinct squares sharing a row, column or diagonal are neighbors even when other squares on that line are occupied. In a k-tuple **total** dominating set, every square, including each occupied square, has at least k occupied neighbors. Write h(n) for the maximum number of empty squares at k = 3n−4. The minimum occupied count is n²−h(n).

Paul A. Burchett's Theorem 4.11 proves h(n) ≤ ⌊(n−1)/2⌋ for n>4. Table 1 in §5 lists exact values through n=8. The argument below supplies a construction with linearly many empty squares and gives reproducible exact finite bounds. [Source paper, Utilitas Mathematica 124 (2025), 53–81](https://doi.org/10.61091/um124-04)

## A lower bound on the number of empty squares

For every n≥16, h(n)≥⌊(n−4)/3⌋. Together with Burchett's upper bound this shows that h(n) grows linearly in n.

Number the rows and columns from 0 to N=n−1. Pick a residue t modulo 3 different from both 0 and N modulo 3. Let I be all integers in the interval [2,N−2] congruent to t. Its size m is at least ⌊(n−4)/3⌋, hence at least four. The ordinary m-queens theorem supplies m mutually nonattacking queens in an m by m square. Use the corresponding row and column indices in I, and take these m positions as holes. The same affine dilation by 3 in both coordinates preserves the property that no two holes share a row, column or diagonal. The ordinary theorem is due to E. Pauls (1874). [Historical account and constructions by Bell and Stevens](https://www.sciencedirect.com/science/article/pii/S0012365X07010394)

At any square of board depth d, meaning distance to the closest edge measured in rows or columns, the queen degree is 3(n−1)+2d. For a direct derivation, removing a perimeter decreases an interior square's degree by eight, since its eight rays encounter eight distinct perimeter squares. After d removals the square lies on the perimeter of the board of order n−2d, where it has degree 3(n−2d−1). Adding back the 8d removed neighbors proves the formula. A square of depth d can therefore have at most 1+2d hole neighbors.

Fix a horizontal boundary row s, where s=0 or s=N. No hole belongs to this row. A hole at (r,c) has c≡r≡t modulo 3. Its vertical and two diagonal lines intersect the row in columns c, c+(s−r), c−(s−r). Modulo 3 these are t, t+(s−t), t−(s−t), all distinct by choice of t. Only one family of lines can cover any given boundary square. There is at most one hole on that line. The same argument applies to each vertical boundary. On the row or column at depth one that is parallel to the nearest edge, there are no holes, so at most three of the four line families through the square contribute a hole. At every deeper square, at most four families contribute, within its allowance of at least five. Thus the occupied complement is feasible.

## Finite reduction and verification

If a feasible assignment has a hole on the boundary, then it has at most two holes. To see this for n≥3, rotate that boundary to the top row and write its column as c. There cannot be a second hole on that row, since a third square on the row would see both. Every hole off the top row must have column c, since otherwise the top square in its column sees both it and the first hole. At most one such hole can occur, since the first hole itself has capacity one. The case n=2 is covered by checking all assignments. This argument also appears in Burchett's proof of Theorem 4.11.

With interior holes only, the eight boundary endpoints of an empty square's rays must be disjoint from those of every other hole. Any two aligned interior holes share a boundary endpoint, so every row, column or diagonal contains at most one hole. Every square has at most four hole neighbors, hence only the depth-one ring can impose an additional constraint beyond the perimeter. At that ring the maximum is three.

The Python search in search.py uses this characterization. It enumerates compatible interior subsets by increasing position index and rejects a fourth hit on the depth-one ring. It tries sizes from Burchett's upper bound down to three. If none is feasible it checks sets of two and one on the whole board. It validates the resulting witness directly by counting occupied neighbors at every square.

The C++ verifier in verify.cpp uses the whole board, including possible boundary holes. It obtains neighbors by tracing the eight rays from every position, constructs a compatibility graph by excluding every pair seen by any square that allows only one hole, and searches its cliques. It tracks every square's remaining allowance as holes are added. A greedy proper coloring of the remaining compatibility graph bounds the possible clique extension, since each color class contributes at most one chosen vertex. Visiting a color-sorted candidate list in reverse order preserves the bound for each prefix. This implementation independently optimizes the original graph, without using the interior reduction or assuming any values from a starting table.

## Exact table

| Orders n | Maximum hole counts h(n) in ascending order |
|---|---|
| 2–8 | 1, 1, 2, 2, 2, 2, 2 |
| 9–16 | 2, 4, 4, 4, 5, 5, 5, 6 |
| 17–24 | 6, 8, 8, 8, 9, 9, 9, 10 |
| 25–31 | 11, 12, 13, 12, 13, 13, 14 |

For example, h(27)=13 gives 716 occupied squares, attaining the paper's lower bound. The formula ⌊(n−1)/2⌋ does not give the maximum number of holes in general, as the original paper had already observed for n=7,8. The table above does not determine a general formula. The source paper and search queries checked so far do not establish publication priority for extensions.

## Reproduction

The C++ program prints a concrete hole set for every order. Its first three output fields are n, h(n) and the minimum occupied count. The Python search prints the same three fields followed by search statistics and a witness.

```sh
python3 construct.py 16 129
python3 search.py 2 24
c++ -std=c++20 -O3 verify.cpp -o /tmp/verify-total-queens
/tmp/verify-total-queens 2 31
```

The exact infinite family of odd orders developed from the first perfect odd table example is in [ODD-INFINITE.md](ODD-INFINITE.md).

## An obstruction to attaining the published bound

If n≡7 or 13 modulo 18, then h(n)≤(n−1)/2−1. Write N=n−1. On these orders N is even and divisible by 3. Suppose a placement attained N/2 holes. This number is at least three. The boundary-hole argument above puts every hole in the interior. Their eight perimeter-neighbor sets are disjoint and their total size is 4N, so each perimeter square sees exactly one hole.

Mark a perimeter square when its coordinate along its side is a multiple of 3. A corner has two possible side descriptions, both marked because 3 divides N. There are exactly 4N/3 marked squares. For example, enumerate each side from one corner up to, but excluding, the next, giving N/3 marked squares on each side.

For an interior hole (r,c), its horizontal line has both endpoints marked if and only if 3 divides r, and its vertical line has both marked if and only if 3 divides c. Its two diagonals have their endpoints marked if and only if 3 divides r−c and r+c, respectively. This follows by setting one coordinate to either 0 or N, both zero modulo 3, in the line equation. Each line contributes two distinct endpoints, and all eight endpoints are distinct. If both hole coordinates are multiples of 3, all four tests succeed. Otherwise exactly one test succeeds: if neither coordinate is zero modulo 3 then they have either equal or opposite nonzero residues.

If z holes have both coordinates divisible by 3, counting the marked squares from the holes gives

    4N/3 = 8z + 2(N/2−z) = N + 6z.

Thus N=18z, contrary to N≡6 or 12 modulo 18. This excludes equality for every board in the two stated residue classes. At n=7,13,25 the finite table attains the sharpened bound.

The full-sequence asymptotic result is proved in [ASYMPTOTIC.md](ASYMPTOTIC.md). The prime-indexed families and their multiplicative extensions are in [PRIME-FAMILIES.md](PRIME-FAMILIES.md). Independent targeted search with border_search.py excludes 13 holes at n=28, 14 holes at n=29 and 14 holes at n=30. The mod-3 obstruction and the 14-hole witness certify the value for n=31.
