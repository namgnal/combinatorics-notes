"""Search for a five-dimensional side-four witness, using a fixed random seed.

Print a certificate to standard output. One point is kept in each of the 32
side-two blocks. A move changes the point inside one block involved in a conflict.
"""
from itertools import combinations, product
from random import Random

DIMENSION = 5
BLOCKS = list(product((0, 1), repeat=DIMENSION))


def square(block, bits):
    return tuple(2 * high + low for high, low in zip(block, bits))


def attack(first, second):
    distances = {abs(x - y) for x, y in zip(first, second) if x != y}
    return len(distances) == 1


def find_seed():
    rng = Random(121)
    domains = [[square(block, bits) for bits in BLOCKS] for block in BLOCKS]
    for _ in range(100):
        positions = [square(block, (block[-1],) + block[:-1]) for block in BLOCKS]
        for _ in range(500):
            conflicts = [(i, j) for i, j in combinations(range(len(BLOCKS)), 2)
                         if attack(positions[i], positions[j])]
            if not conflicts:
                return positions
            i = rng.choice(rng.choice(conflicts))
            costs = [sum(attack(candidate, other) for j, other in enumerate(positions)
                         if i != j) for candidate in domains[i]]
            threshold = min(costs) + (rng.random() < 0.15)
            allowed = [candidate for candidate, cost in zip(domains[i], costs)
                       if cost <= threshold and candidate != positions[i]]
            if allowed:
                positions[i] = rng.choice(allowed)
    raise RuntimeError("search budget exhausted")


if __name__ == "__main__":
    points = find_seed()
    for start in range(0, len(points), 8):
        print(" ".join("".join(map(str, point)) for point in points[start:start + 8]))
