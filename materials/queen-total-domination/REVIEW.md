# Verification record, 2 December 2026

Burchett's Theorem 4.11 gives the upper bound on holes for orders above four. His Table 1 gives the exact values for orders 2 through 8. Here every square must see at least $3n-4$ occupied neighbors, and a square cannot count itself. Burchett's earlier manuscript also studies a related closed-neighborhood parameter. Review to date consists of mathematical and computational checks by OpenAI Codex agents within the project. External peer review and publication priority of the extensions remain unconfirmed. [Burchett (2025)](https://doi.org/10.61091/um124-04) · [Earlier manuscript](https://doi.org/10.13140/RG.2.2.14586.50881)

## Finite table

The full-board C++ optimizer produced the witnesses in `verification-trial.csv` for orders 2–31. The Python interior search produced `trial.txt` for orders 2–26. The replay counts occupied neighbors at every square of every stored witness. The two searches give the same optimum throughout their overlap. For orders 27 and 31 the witnesses attain the respective upper bounds from Theorem 4.11 and the modulo-three argument in [RESULTS.md](RESULTS.md). For orders 28, 29 and 30, a separate boundary search excludes 13, 14 and 14 holes respectively. The original order-30 search log is in `border-30.txt`.

## Prime families

The finite sieve found slopes for 555 of 556 qualifying primes through 20,000 at index four, and for 4,457 of 4,472 through 200,000 at index six. The 16 remaining primes have explicit seeds. The Python constructor now uses the same quotient-generator rule and slope criteria as the C++ sieve. Three formerly failing inputs give the following boards.

| Prime | Index | Board order | Holes |
|---:|---:|---:|---:|
| 89 | 4 | 90 | 44 |
| 233 | 4 | 234 | 116 |
| 409 | 6 | 819 | 409 |

The commands below reproduce the finite sieve, verify every stored table witness and check both the ray endpoints and the occupied-neighbor counts on all 6,467,580 squares of the 19 exceptional or regression boards. Run from this directory with standard Python 3.10 or later, assertions enabled, and a C++20 compiler.

```sh
python3 -B check_table.py trial.txt verification-trial.csv
c++ -O3 -std=c++20 small_primes.cpp -o /tmp/queens-small-primes
/tmp/queens-small-primes > /tmp/queens-small-primes.txt
diff -u small-primes-certified.txt /tmp/queens-small-primes.txt
python3 -B - <<'PY'
from construct import check as count_neighbors
from prime_exceptions import ODD_TEMPLATE
from prime_patterns import check as check_rays, construct

cases = [(89, 4), (233, 4), (409, 6), (17, 4)]
cases.extend((p, 6) for p in ODD_TEMPLATE)
for p, index in cases:
    modulus, holes, _ = construct(p, index)
    check_rays(modulus, holes)
    count_neighbors(modulus + 1, holes)
print(f"Verified all squares of {len(cases)} boards.")
PY
```

To independently reproduce the exact finite upper bounds, compile `verify.cpp` with `-O3 -std=c++20` and run the executable with arguments `2 31`. Reproducing the Python overlap uses `python3 search.py 2 26`. The upper-bound searches take substantially longer than replaying the stored witnesses. The full-sequence estimate and its quantitative exponent use matching theorems, with hypotheses and citations in [ASYMPTOTIC.md](ASYMPTOTIC.md).
