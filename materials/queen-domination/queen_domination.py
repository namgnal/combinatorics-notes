"""Exact enumeration of feasible empty-square sets for the two high-k queen problems."""
from collections import Counter
import json


def enumerate_holes(n, k):
    points = [(r, c) for r in range(n) for c in range(n)]

    def attack(a, b):
        r, c = a
        s, t = b
        return a != b and (r == s or c == t or abs(r-s) == abs(c-t))

    degrees = {a: sum(attack(a, b) for b in points) for a in points}
    candidates = [a for a in points if degrees[a] >= k]
    neighbors = [
        sum(1 << j for j, b in enumerate(candidates) if attack(a, b))
        for a in candidates
    ]
    budgets = [degrees[a] - k for a in candidates]
    counts = Counter()
    witness = 0

    def visit(mask, start):
        nonlocal witness
        counts[mask.bit_count()] += 1
        if mask.bit_count() > witness.bit_count():
            witness = mask
        for j in range(start, len(candidates)):
            extra = 1 << j
            adjacent = mask & neighbors[j]
            if adjacent.bit_count() > budgets[j]:
                continue
            # Only these already selected vertices acquire a new neighbor.
            while adjacent:
                bit = adjacent & -adjacent
                i = bit.bit_length() - 1
                if (mask & neighbors[i]).bit_count() == budgets[i]:
                    break
                adjacent ^= bit
            else:
                visit(mask | extra, j + 1)

    visit(0, 0)
    return {
        "n": n, "k": k, "counts_by_number_of_holes": dict(sorted(counts.items())),
        "max_holes": witness.bit_count(),
        "witness_0_based": [p for j, p in enumerate(candidates) if witness >> j & 1]
    }


if __name__ == "__main__":
    print(json.dumps([enumerate_holes(n, k) for n, k in [(3, 3), (4, 8), (5, 11)]], indent=2))
