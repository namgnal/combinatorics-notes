"""Check each ordered arc-color equation in both positive rational certificates."""
from fractions import Fraction
from gzip import open as gzip_open
from itertools import permutations
from pathlib import Path


def verify(m, threshold, filename):
    totals = [[Fraction(0) for _ in range(m)] for _ in range(m)]
    patterns = set()
    path = Path(__file__).with_name(filename)
    open_input = gzip_open if path.suffix == ".gz" else open
    with open_input(path, "rt") as stream:
        rows = stream.read().splitlines()
    for line in rows:
        i, j, k, numerator, denominator = map(int, line.split())
        weight = Fraction(numerator, denominator)
        assert 0 <= i <= j <= k < m and k-i >= threshold and weight > 0
        for bins in {(i, j, k), (m-1-k, m-1-j, m-1-i)}:
            assert bins not in patterns
            patterns.add(bins)
            # Vertices are the three slots, including when two have equal labels.
            for a, b in permutations(range(3), 2):
                totals[bins[a]][bins[b]] += weight
    assert totals == [[2] * m for _ in range(m)]
    print(f"{m} bins: {len(rows)} positive rows, {len(patterns)} distinct triangles, "
          f"all {m*m} ordered arc colors have total weight 2.")


if __name__ == "__main__":
    verify(43, 13, "fractional_43.txt")
    verify(97, 29, "fractional_97.txt.gz")
