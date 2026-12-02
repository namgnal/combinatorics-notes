"""Exact degree-at-most-four dual certificates excluding 13 active columns in rank 5."""
from itertools import product
from math import comb, prod


# Indices specify one weight per nonzero color in the dual polynomial.
CERTIFICATES = {
    (6, 4, 3): {
        (0, 0, 0): 3, (0, 2, 0): 1, (1, 0, 1): 3,
    },
    (5, 5, 3): {
        (0, 0, 0): 3, (0, 0, 1): -3, (0, 1, 0): -3, (0, 1, 1): -3,
        (0, 2, 0): 2, (1, 0, 0): -3, (1, 0, 1): -3,
        (1, 1, 0): -4, (2, 0, 0): 2,
    },
    (5, 4, 4): {
        (0, 0, 0): 12834, (0, 0, 2): 534, (0, 1, 1): 1404,
        (0, 2, 0): 534, (0, 2, 2): 178, (1, 0, 0): -2142,
        (1, 0, 1): 333, (1, 0, 2): 228, (1, 1, 0): 333,
        (1, 1, 2): 228, (1, 2, 0): 228, (1, 2, 1): 228,
        (2, 0, 0): 3870, (2, 0, 1): 9, (2, 1, 0): 9,
        (2, 1, 1): 360, (4, 0, 0): 1404,
    },
}


def krawtchouk(length, order, weight):
    """Ternary Krawtchouk value as a sum of integral binomial terms."""
    return sum((-1)**j * 2**(order-j) * comb(weight, j)
               * comb(length-weight, order-j)
               for j in range(max(0, order-(length-weight)), min(weight, order)+1))


def candidate_weights(counts, errors):
    for weights in product(*(range(n+1) for n in counts)):
        if weights[0] % 2 == weights[1] % 2 == weights[2] % 2:
            continue
        h = [2*n - 3*t for n, t in zip(counts, weights)]
        transform = sum(h) + h[0]*h[1] + h[0]*h[2] + h[1]*h[2]
        if transform in {-1 + 4*errors - 6*j for j in range(errors+1)}:
            yield weights


def check():
    profiles = set()
    for a in range(14):
        for b in range(a+1):
            c = 13-a-b
            if 0 <= c <= b and 13 + 2*(a*b+a*c+b*c) >= 121:
                profiles.add((a, b, c))
    if profiles != set(CERTIFICATES):
        raise ValueError("Missing candidate distributions")
    for (a, b, c), coefficients in CERTIFICATES.items():
        counts = (a, b, c)
        errors = (13 + 2*(a*b+a*c+b*c) - 121)//2
        if any(weight < 0 for z, weight in coefficients.items() if sum(z) >= 3):
            raise ValueError("Forbidden negative higher-degree coefficients")
        def polynomial(point):
            return sum(multiple * prod(krawtchouk(n, j, w)
                                       for n, j, w in zip(counts, z, point))
                       for z, multiple in coefficients.items())
        allowed = list(candidate_weights(counts, errors))
        maximum = max(map(polynomial, allowed))
        margin = 243*coefficients[(0, 0, 0)] - polynomial((0, 0, 0))
        if maximum > 0 or margin <= 0:
            raise ValueError("Dual polynomial failed")
        print(f"{counts}: {len(allowed)} allowed weights, maximum {maximum}, margin {margin}")


if __name__ == "__main__":
    check()
