"""Check the weight proof and Erskine–Griggs's published lower-bound example."""

from itertools import combinations

ORDER = 21
WEIGHT = (0, -5, -4, -3, -2, -1, 0, 5, 4, 3, 3)


def windows(ordering, length):
    return [set((ordering + ordering)[i:i+length]) for i in range(len(ordering))]


def distance(a, b):
    return min((a-b) % ORDER, (b-a) % ORDER)


def verify_obstruction():
    positions = list(range(ORDER))
    forbidden_windows = windows(positions, 7)
    legal = 0
    for triple in combinations(positions, 3):
        if any(set(triple) <= window for window in forbidden_windows):
            continue
        distances = [distance(a, b) for a, b in combinations(triple, 2)]
        score = sum(WEIGHT[d] for d in distances)
        assert score >= 0 and (10 not in distances or score > 0)
        legal += 1
    assert legal == 1015
    assert sum(WEIGHT[distance(a, b)] for a, b in combinations(positions, 2)) == 0
    print("Checked 1,015 allowed triples, 315 forbidden triples, and all 210 edges.")


def verify_published_example():
    starters = [(0, 1, 3), (0, 4, 12), (0, 5, 11), (0, 7, 14)]
    blocks = {tuple(sorted((p+i) % ORDER for p in starter))
              for starter in starters for i in range(ORDER)}
    pairs = [pair for block in blocks for pair in combinations(block, 2)]
    assert len(blocks) == 70 and len(set(pairs)) == len(pairs) == 210
    ordering = [int(symbol, 21) for symbol in "012567ac3j4fkdb8ighe9"]
    assert sorted(ordering) == list(range(21))
    assert all(not set(block) <= window for window in windows(ordering, 6) for block in blocks)
    print("Verified the published 6-good ordering and all pairs of its Steiner system.")


if __name__ == "__main__":
    verify_obstruction()
    verify_published_example()
