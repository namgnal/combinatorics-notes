"""Regenerate the orbit transform and verify the three rational certificates."""
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

DIRECTORY = Path(__file__).resolve().parent
LENGTH = 13
SIZE = 7**8
FLAT_CAPS = (0, 1, 3, 6, 9, 13)


def transform():
    with TemporaryDirectory() as temp:
        executable = Path(temp) / "generate"
        run(["c++", "-std=c++17", "-O2", DIRECTORY / "matrix.cpp",
             "-o", executable], check=True)
        rows = [[int(x) for x in line.split()]
                for line in check_output([executable], text=True).splitlines()]
    types = [tuple(row[:3]) for row in rows]
    matrix = [row[3:] for row in rows]
    assert len(types) == 190 and types[0] == (0, 0, 0)
    assert all(len(row) == len(types) for row in matrix)
    valencies = matrix[0]
    for (a, b, c), valency in zip(types, valencies):
        count = factorial(LENGTH) // (
            factorial(LENGTH-a-b-c) * factorial(a) * factorial(b) * factorial(c))
        orbit_size = 1 if a == b == c else 3
        assert valency == count * 2**(a+b+c) * orbit_size
    assert sum(valencies) == 7**LENGTH
    columns = list(zip(*matrix))
    for i, row in enumerate(matrix):
        for j, col in enumerate(columns):
            assert dot(row, col) == (7**LENGTH if i == j else 0)
    return types, matrix, columns


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def read_certificate(name, dimension):
    lines = (DIRECTORY / name).read_text().splitlines()
    denominator = int(lines[0])
    assert denominator > 0
    numerators = [0] * dimension
    for line in lines[1:]:
        i, numerator = map(int, line.split())
        assert 0 <= i < dimension and numerators[i] == 0 and numerator > 0
        numerators[i] = numerator
    return denominator, numerators


def check_distribution(filename, size, types, columns):
    den, words = read_certificate(filename, len(types))
    assert words[0] == den and sum(words) == size*den
    for t, w in zip(types[1:], words[1:]):
        if sum(c > 0 for c in t) == 1:
            assert w == 0
    transformed = [dot(words, col) for col in columns]
    assert transformed[0] == size*den and min(transformed) >= 0
    assert sum(transformed) == 7**LENGTH * den
    return den, words, transformed


def check_flat_moments(types, words, denominator):
    weights = [sum(t) for t in types]
    for s in range(LENGTH+1):
        lower_rank = next(r for r, capacity in enumerate(FLAT_CAPS) if capacity >= s)
        upper_rank = min(s, 5)
        supported = sum(a*comb(LENGTH-w, s-w) for a, w in zip(words, weights) if w <= s)
        scale = denominator*comb(LENGTH, s)
        assert scale*7**(s-upper_rank) <= supported <= scale*7**(s-lower_rank)


def check_quotient_types(types, dual):
    for t, word_count in zip(types[1:], dual[1:]):
        weight = sum(t)
        counts = [1]+[0]*6
        for value, multiplicity in enumerate(t, 1):
            for _ in range(multiplicity):
                counts = [z+counts[(i-value) % 7] for i, z in enumerate(counts)]
        if weight <= 3 or max(counts)*2**(LENGTH-weight) > 7**4:
            assert word_count == 0


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact certificate checks")
    types, matrix, columns = transform()
    valencies = matrix[0]
    check_distribution("near-optimum.txt", 5_887_605, types, columns)
    upper_den, upper = read_certificate("upper.txt", len(types))
    assert upper[0] == 0
    for t, row in zip(types, matrix):
        if sum(c > 0 for c in t) >= 2:
            assert dot(row, upper) <= -upper_den
    bound = 1 + Fraction(dot(upper, valencies), upper_den)
    assert bound < Fraction(5_887_605_328, 1000)
    print("Unstrengthened LP optimum in [5887605, 5887605.328).")

    den, words, dual = check_distribution("cuts-feasible.txt", SIZE, types, columns)
    for t, count in zip(types, words):
        if 1 <= sum(t) <= 2 or t == (0, 1, 2):
            assert count == 0
    check_quotient_types(types, dual)
    check_flat_moments(types, words, den)
    budget = (1-SIZE)*upper_den + dot(upper, valencies)
    forced = [i for i in range(1, len(types)) if 6*SIZE*upper[i] > budget]
    assert len(forced) == 44 and all(dual[i] == 0 for i in forced)
    assert sum(x > 0 for x in words) == 175 and sum(x > 0 for x in dual) == 145
    print("Target 7^8 satisfies the additional rank, quotient and orbit constraints.")


if __name__ == "__main__":
    main()
