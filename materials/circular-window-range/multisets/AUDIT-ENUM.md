# Independent enumeration of optimal square-family histograms through five

For $n=k^2+1$, the finite classifications of the window-sum multisets agree for every $k=2,3,4,5$ in an independent complementary-path computation. In particular, the fifth case has **192 histograms and 7,726 oriented rotation classes**. Each histogram records the successive multiplicities of $kn/2,kn/2+1,\ldots,kn/2+k$. The orientation count identifies all rotations and keeps reversed orders distinct. This is a finite part of the classification requested for general $k$ in Problem 1. [Yang and Zhang, §3.6](https://doi.org/10.3390/math14081252)

| $k$ | $n$ | Short-path weight sets | Short weight sets with a complement | Histograms | Oriented rotation classes |
|---:|---:|---:|---:|---:|---:|
| 2 | 5 | 1 | 1 | 1 | 2 |
| 3 | 10 | 7 | 3 | 1 | 6 |
| 4 | 17 | 121 | 31 | 7 | 110 |
| 5 | 26 | 21,747 | 897 | 192 | 7,726 |

## Equivalence with an extremal-word problem

For an optimum define $x_j=s_{jk}-kn/2$, with indices modulo $n$. The square-family lower and upper endpoints are forced, so all digits lie in $[0,k]$. The sum of $k$ consecutive digits at $j$ is $n-\pi_{jk-1}$. Consequently the digit windows have every weight in $0,1,\ldots,k^2$ exactly once. Conversely, their weights recover the distinct labels at the positions $jk-1$. The difference between the proposed digits and the recovered normalized physical sums has every length-$k$ window sum equal to zero. Adjacent subtraction then makes the differences $k$-periodic; since $\gcd(n,k)=1$, they are constant and therefore zero. A rotation of the digit word corresponds to physical rotation by the same multiple of $k$ and this permutes all possible rotations. Distinct weights also preclude any nontrivial rotational period.

A weight of zero forces an entire $0^k$ window and the weight $k^2$ forces an entire $k^k$ window. Each of those windows occurs once. Other isolated zero or maximum digits may occur throughout. Thus one can anchor an oriented rotation class uniquely at the all-zero window.

## Complementary paths

Take the directed overlap graph on the $(k-1)$-tuples of digits. An edge appends a digit and weighs the sum of all $k$ digits. Let $A=0^{k-1}$ and $B=k^{k-1}$. The extreme edges are loops at $A$ and $B$. Cut a valid circular word at these two edges and remove the loops. The resulting ordered pieces consist of an $A$-to-$B$ path and a $B$-to-$A$ path. Reverse the second path and reverse the slot order of each state, producing a second $A$-to-$B$ path with the same weights. All other weights are $1,\ldots,k^2-1$ and the two path-weight sets partition them.

Conversely, join any such ordered pair of paths, using the inverse reversal and reinstating the two loops. The result has all prescribed weights and gives exactly one oriented circular word anchored at its zero loop. Paths may revisit either endpoint internally. Only edge-weight repetition is forbidden. Hence the cut and join are mutually inverse without an implicit simplicity assumption on the states.

An $A$-to-$B$ path is a concatenation $0^{k-1} u k^{k-1}$ read through its length-$k$ windows. It has at least $k-1$ edges because $A$ and $B$ differ in every slot; $u$ may have length zero. If $a,b$ are the two internal lengths then $a+b=k^2+1-2k$. Their internal histograms add, with $k$ extra zeroes and $k$ extra copies of $k$ supplied by the two constant runs of the final circular word.

The [independent C++ checker](paths.cpp) chooses $a\le b$ and stores all admissible short paths grouped by their weight sets and internal histograms. For each weight set it constructs the long paths using only the complementary weights, or looks up the complementary table when $a=b$. It multiplies the two histogram counts. For unequal lengths there are two ordered placements; for equal lengths the ordinary iteration over complementary masks already counts each ordered placement. Requiring exactly the available number of distinct edges guarantees exhaustion of the complementary weights. This produces the table above directly, without generating any complete cyclic candidate or using a proposed histogram as input.

No oriented rotation class is fixed by reversal. A reflection preserving a circular digit word would permute its distinct window weights while fixing their values, so it would fix every window position. A reflection of $n\ge5$ positions cannot do this. This explains why all oriented counts are even.

## Reproduction

Build and run the independent checker in this directory.

```sh
g++ -O3 -std=c++17 -Wall -Wextra -Wpedantic paths.cpp -o /tmp/optimal-join-check
/tmp/optimal-join-check > /tmp/optimal-join-histograms.txt
cmp counts.txt /tmp/optimal-join-histograms.txt
```

The [joined output](counts.txt) is byte-for-byte identical to the concatenated original histogram tables, including all 192 fifth-case multiplicities. The combined 3,756 bytes have SHA-256 digest `2b874b8e7f34b9f11924bf3b2d9b7c8e87a7c51974633ce1d5ca93d25b0b63a5`. The original anchored search is reproduced for all four cases in hist.cpp. In the original search the unique maximum window starting after the unique initial zero window can begin anywhere between $k$ and $n-k$, including both boundaries. Its appended $k-1$ zeroes check all wraparound windows. Thus its canonicalization and wrap checks agree with the path count.
