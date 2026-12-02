# Two binary coordinates in signed zero sums

For the group $G_r=C_2^2\oplus C_3^r$, let $D_\pm(G_r)$ be the least sequence length guaranteeing a nonempty signed zero sum. The following initial intervals give exact values.

| Ternary rank $r$ | $D_\pm(G_r)$ |
|---|---|
| 0–1 | $r+3$ |
| 2–3 | $r+4$ |
| 4–9 | $r+5$ |
| 10–17 | $r+6$ |
| 20–33 | $r+7$ |
| 40–61 | $r+8$ |

The first ranks outside these intervals are 18 and 19. The theorem gives infinitely many further intervals. Their union has lower natural density $(27\sqrt 3-5)/64\approx0.652584$. The exact value at rank seven establishes the binary-rank-two instance of Perez-Lavin's Conjecture 4.1.5. The minimum support for the auxiliary five-dimensional colored projective construction is 15. [Theorem, proof and recursive construction](TWO_BINARY.md) · [Five-dimensional optimum](FIVE_OBSTRUCTION.md) · [15-column seed](seed_5_15.txt)

## Reproducing the calculations

From this directory, run the following commands with Python 3 and its standard library.

~~~sh
python3 verify_two_binary.py
python3 verify_five_obstruction.py
python3 lift_two_binary.py
python3 verify_independent.py
~~~

The first script exhausts the labelings in dimension two, checks the minimum in dimension three, and lists proven rank intervals for kernel dimensions two through fourteen. The second verifies all three certificate polynomials that exclude a 13-column support in dimension five. The third exhaustively tests the 15-column seed and its first lift. The fourth recomputes the certificate and construction checks from the same input data using a different implementation. [Independent Codex review](INDEPENDENT_REVIEW.md) · [Related work](../FIXED-RANK-SOURCES.md)
