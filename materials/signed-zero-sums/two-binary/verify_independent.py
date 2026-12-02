"""Recheck the two-bit certificates and constructions using independent computations."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod
from pathlib import Path

from verify_five_obstruction import CERTIFICATES

SEED = Path(__file__).with_name("seed_5_15.txt")


@lru_cache(maxsize=None)
def character_sums(length, weight):
    """Coefficients of (1-X)^weight (1+2X)^(length-weight)."""
    coefficients = [1]
    for factor in [-1] * weight + [2] * (length - weight):
        coefficients = [
            left + factor * right
            for left, right in zip(coefficients + [0], [0] + coefficients)
        ]
    return coefficients


def check_obstructions():
    for shape, polynomial in CERTIFICATES.items():
        def evaluate(weights):
            return sum(
                coefficient * prod(character_sums(n, w)[j]
                                   for n, w, j in zip(shape, weights, orders))
                for orders, coefficient in polynomial.items()
            )

        assert all(sum(index) in (1, 2) or coefficient >= 0
                   for index, coefficient in polynomial.items())
        pairs = sum(a * b for a, b in combinations(shape, 2))
        surplus = (sum(shape) + 2 * pairs - 121) // 2
        transforms = {-1 + sum(terms)
                      for terms in product((-2, 4), repeat=surplus)}
        values = []
        for weights in product(*(range(n + 1) for n in shape)):
            w1, w2, w3 = weights
            if (w1 + w3) % 2 == (w2 + w3) % 2 == 0:
                continue
            h = [character_sums(n, w)[1] for n, w in zip(shape, weights)]
            if sum(h) + sum(a * b for a, b in combinations(h, 2)) in transforms:
                values.append(evaluate(weights))
        margin = 243 * polynomial[0, 0, 0] - evaluate((0, 0, 0))
        assert max(values) <= 0 < margin
        print(f"{shape}: {len(values)} admissible, maximum {max(values)}, margin {margin}")


def parity_counts(columns):
    dimension = len(columns[0][0])
    counts = Counter()
    for x in product(range(3), repeat=dimension):
        flags = [0, 0]
        for vector, color in columns:
            if sum(a * b for a, b in zip(x, vector)) % 3:
                flags[0] += color & 1
                flags[1] += color >> 1
        label = flags[0] % 2 + 2 * (flags[1] % 2)
        counts[label] += 1
        assert any(x) == bool(label)
    return [counts[label] for label in range(4)]


def check_constructions():
    seed = []
    for row in SEED.read_text().splitlines():
        digits, tag = row.split()
        seed.append((tuple(map(int, digits)), int(tag)))
    lines = {
        1: [(0, 0), (1, 1), (2, 2)],
        2: [(0, 0), (0, 1), (0, 2)],
        3: [(0, 0), (1, 0), (2, 0)],
    }
    lifted = [(v + t, color) for v, color in seed for t in lines[color]]
    lifted.extend([((0, 0, 0, 0, 0, 1, 0), 1), ((0, 0, 0, 0, 0, 0, 1), 2)])
    for columns, expected in [(seed, [1, 50, 116, 76]), (lifted, [1, 536, 502, 1148])]:
        observed = parity_counts(columns)
        assert observed == expected
        print(f"{len(columns)} columns: counts {observed}")


if __name__ == "__main__":
    check_obstructions()
    check_constructions()
