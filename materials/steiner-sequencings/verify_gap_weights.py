"""Check the upper certificate and an optimal cyclically 6-good STS(21)."""
from collections import Counter
from itertools import combinations

V = 21
WEIGHT = (0, -8, -7, -5, -3, -1, 1, 8, 6, 4, 4)


def cyclic_distance(a, b):
    return min((a - b) % V, (b - a) % V)


def minimum_span(triple):
    a, b, c = sorted(triple)
    return V - max(b - a, c - b, V + a - c)


def profile(triple):
    return tuple(sorted(cyclic_distance(a, b) for a, b in combinations(triple, 2)))


def main():
    admissible = [t for t in combinations(range(V), 3) if minimum_span(t) >= 7]
    profiles = {profile(triple) for triple in admissible}
    minimum = min(sum(WEIGHT[d] for d in distances) for distances in profiles)
    assert len(profiles) == 28 and minimum == 0
    total = sum(WEIGHT[cyclic_distance(a, b)] for a, b in combinations(range(V), 2))
    assert total == -21
    print(f"{len(admissible)} admissible triples, {len(profiles)} distance profiles")
    print(f"All block weights are at least {minimum}, total pair weight {total}")

    # C1 from Erskine and Griggs, final page of section 4.
    starters = ((0, 1, 3), (0, 4, 12), (0, 5, 11), (0, 7, 14))
    blocks = {tuple(sorted((i + a) % V for a in t)) for t in starters for i in range(V)}
    pair_count = Counter(p for t in blocks for p in combinations(t, 2))
    assert len(blocks) == 70 and len(pair_count) == 210 and set(pair_count.values()) == {1}
    order = [int(c, 36) for c in "012567ac3j4fkdb8ighe9"]
    assert sorted(order) == list(range(V))
    positions = {a: i for i, a in enumerate(order)}
    shortest = min(minimum_span(tuple(positions[a] for a in t)) for t in blocks)
    assert shortest == 6
    print("The published C1 ordering is cyclically 6-good.")


if __name__ == "__main__":
    main()
