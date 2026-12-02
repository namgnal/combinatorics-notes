# Comparing partitions into powers

Let $P_k(n)$ count unordered representations of a positive integer $n$ as a sum of positive $k$th powers, allowing repetition. The following results decide the sign of $P_k(m)P_k(n)-P_k(m+n)$ for every $k\ge2$ and every pair of positive integers, written $m\le n$.

| Exponent | Exact comparison | Least $T$ giving strict $>$ for all $m,n\ge T$ |
|---|---|---:|
| $k=2$ | Roy’s Table 2 gives precisely the equalities and reversals. See [proof of the square conjecture](../square-partitions/README.md). | 8 |
| $k=3$ | For $m\ge8$, exactly 16 unordered pairs give $<$ and 37 give $=$. All other pairs in this range give $>$. The [exception table and proof](CUBES.md) list them individually. For $m<8$ use the residue test below. | 24 |
| $k\ge4$ | Write $A=2^k$. If $m\ge A$ the product is strictly greater except when $n<2A$ and $m+n\ge3A$, in which case the two sides are equal. For smaller $m$ use the semigroup test below. [Proof](HIGHER-POWERS.md) | $2^{k+1}$ |

For $m<2^k$ one has $P_k(m)=1$. The difference is negative exactly when some $t\in(n,n+m]$ is a nonnegative integer combination of $2^k,3^k,5^k$. Otherwise it is zero. Deleting a part equal to one detects each jump of $P_k$. The part $4^k$ is a multiple of $2^k$, and all $j^k$ with $j\ge6$ exceed the two-generator Frobenius bound for the coprime pair $2^k,3^k$. The higher-power proof gives a finite test for membership. For cubes the least attainable numbers in residues $0,1,\ldots,7$ modulo 8 are respectively $0,81,162,27,108,125,54,135$. Thus each candidate $t$ needs only one comparison with its residue’s entry.

The cubic obstruction is $P_3(23)^2=9=P_3(46)$. Starting from 24 both arguments always give strict inequality. For fourth powers the threshold is 32. For larger powers it doubles whenever the exponent increases by one. The [general threshold theorem](SHARP-THRESHOLDS.md) establishes the same two alternatives for a broader class of allowed part sizes.

Gajdzica had proved eventual strictness with sufficient thresholds 12 for squares and $3^k$ for higher powers. Its deleted-part inequality is used here. Roy’s named conjecture concerns squares. The cubic and higher-power classifications extend the comparison to other exponents. Related geometric and factorial families had been treated previously. See the [source audit](SOURCES.md). External peer review and publication priority remain unconfirmed.

## Reproducing the comparisons

Run these commands in this directory with Python 3. The infinite ranges follow from the mathematical arguments. The programs verify the finite portions and implementation independently.

~~~sh
python3 cubic_all.py
python3 check_power_threshold.py
python3 verify_sparse.py
python3 verify_higher.py
python3 verify_cubic_table.py
~~~

The last checker reads the exception table and verifies the individual entries using the logarithmic derivative of the partition generating function. It also recomputes the cubic residue minima and tests all pairs $1\le m\le n\le200$.
