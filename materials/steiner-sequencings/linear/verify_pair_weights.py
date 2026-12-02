"""Validate the three-tenths bound without optimization software."""
from itertools import combinations_with_replacement
from pathlib import Path


def main():
    m, threshold = 90, 27
    path = Path(__file__).with_name("pair_weights_90.txt")
    weights = [list(map(int, row.split())) for row in path.read_text().splitlines()]
    assert len(weights) == m and all(len(row) == m for row in weights)
    assert all(weights[i][j] == weights[j][i] for i in range(m) for j in range(m))
    total = sum(map(sum, weights))
    assert total == -12
    checked = 0
    minimum = min(weights[i][j] + weights[i][k] + weights[j][k]
                  for i, j, k in combinations_with_replacement(range(m), 3)
                  if k - i >= threshold)
    assert minimum == 0
    for i in range(m - threshold):
        for k in range(i + threshold, m):
            checked += k - i + 1
    print(f"{checked} admissible index triples, least triangle weight {minimum}.")
    print(f"Sum of ordered entries in the symmetric matrix: {total}.")


if __name__ == "__main__":
    main()
