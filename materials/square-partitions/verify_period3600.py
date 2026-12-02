"""Independent certificate for Benfield–Roy Conjecture 3.2 using period 3600.

Checks two infinite-row reductions with exact integer arithmetic. For min(m,n)
>= 12 the separate combinatorial inequality of Gajdzica, arXiv:2401.16267,
Theorem 5.2, applies. The mathematical steps behind the checks appear in the
docstrings below. This program uses no numerical estimates.
"""
from math import comb, isqrt, lcm

SQUARES = (1, 4, 9, 16, 25, 36)
PERIOD = lcm(*SQUARES)
FIRST_LARGE = 49
EQUAL = {
    1: {1, 2, 4, 5, 6, 9, 10, 13, 14, 18, 22},
    2: {4, 5, 9, 13},
    3: {4},
    4: {5, 6, 7},
    5: {5, 6, 8, 11, 15},
    6: {8, 10, 12, 14},
    7: {8, 9, 12, 13, 19},
}
FAIL = {4: set(), 5: {7}, 6: {6, 7, 11, 15}, 7: {7, 10, 11, 14, 15}}


def reciprocal_product(parts, limit):
    """Construct D(q)=product(1-q^d), then divide 1 by D as formal series."""
    denominator = [1]
    for d in parts:
        old = denominator
        denominator = old + [0] * d
        for j, coefficient in enumerate(old):
            denominator[j + d] -= coefficient
    terms = [(j, -v) for j, v in enumerate(denominator) if j and v]
    h = [1]
    for n in range(1, limit + 1):
        h.append(sum(weight * h[n-j] for j, weight in terms if j <= n))
    return h


def prove_shift(h, shift, factor):
    """For all N>=49 prove factor*p(N-shift)>p(N).

    Write d(t)=factor*h(t-shift)-h(t), and b(s) for partitions into squares
    >=49. The desired difference is the convolution of d and b. From any
    negative summand labelled by a partition of N-t, move its smallest large
    square to t. For a fixed target (u, remaining partition) each source
    index t determines the deleted part u-t and thus the full preimage.

    All negative t lie below 49. Their spread is below 81-49=32, so any
    target u has at most two preimage indices (three distinct squares >=49
    span at least 32). Each target with u>=49 has more spare weight than the
    total it receives. The target (N, empty partition) exists for every N>=49.
    """
    d = [factor * (h[t-shift] if t >= shift else 0) - h[t] for t in range(len(h))]
    negative = [t for t in range(FIRST_LARGE) if d[t] < 0]
    if not negative or max(negative)-min(negative) >= 81-49:
        raise ValueError("negative-index span bound failed")
    charge_bound = 2 * max(-d[t] for t in negative)
    degree = len(SQUARES) - 1
    minima = []
    # Multiplication by (1-q^P)^6 turns the series for d into a polynomial
    # of degree shift+sum(P-s) < 6P. For each residue r in [0,P), its
    # coefficients at r+kP are therefore polynomial in k>=0 of degree <=5:
    # each numerator term contributes binom(k-j+5,5), j<=5, which vanishes
    # at k=0,...,j-1 even as a polynomial. Newton expansion of that polynomial
    # about the first index at least 49 proves positivity at all later indices.
    if shift + sum(PERIOD - s for s in SQUARES) >= 6 * PERIOD:
        raise ValueError("quasipolynomial degree argument does not apply")
    for order in range(degree + 1):
        signs = [(-1)**(order-i) * comb(order, i) for i in range(order + 1)]
        minima.append(min(sum(weight*d[t+i*PERIOD] for i, weight in enumerate(signs))
                          for t in range(FIRST_LARGE, FIRST_LARGE + PERIOD)))
    if minima[0] <= charge_bound or min(minima[1:]) < 0:
        raise ValueError(f"Newton coefficient certificate failed: {minima}")
    print(f"shift {shift}, multiplier {factor}, last deficit {max(negative)}, "
          f"maximum charge {charge_bound}, Newton minima {minima}")


def check_small_rows():
    # p(n+1)>p(n) for n>=23: 4 and 9 represent every integer >=24, while
    # injection by adjoining a unit misses these partitions without units.
    # Verify one representative per residue modulo 4 and then add 4's.
    for t in range(24, 28):
        if not any((t-9*j) % 4 == 0 for j in range(t//9 + 1)):
            raise ValueError("4,9 coin certificate failed")
    p = reciprocal_product(SQUARES, 48)
    for m in range(1, 12):
        if m <= 3:
            stop = 23
        elif m <= 7:
            stop = FIRST_LARGE - 7
            if p[m] != 2:
                raise ValueError("unexpected row multiplier")
        else:
            stop = FIRST_LARGE - 11
            if p[m] < 3:
                raise ValueError("unexpected row multiplier")
        differences = {n: p[m]*p[n]-p[m+n] for n in range(m, stop)}
        if {n for n, v in differences.items() if v == 0} != EQUAL.get(m, set()):
            raise ValueError(f"equality exceptions differ for m={m}")
        if m <= 3:
            if any(v > 0 for v in differences.values()):
                raise ValueError(f"unexpected positive difference for m={m}")
        elif {n for n, v in differences.items() if v < 0} != FAIL.get(m, set()):
            raise ValueError(f"strict failures differ for m={m}")
    print("All finite equality/failure rows agree with Table 2 for n>=m.")


if __name__ == "__main__":
    small = reciprocal_product(SQUARES, FIRST_LARGE + len(SQUARES)*PERIOD - 1)
    prove_shift(small, 7, 2)
    prove_shift(small, 11, 3)
    check_small_rows()
