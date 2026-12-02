"""Verify all three labels for a 15-column ternary kernel construction and its lift."""
from collections import Counter
from itertools import product
from pathlib import Path


def read_witness():
    rows = Path(__file__).with_name("seed_5_15.txt").read_text().splitlines()
    return [(tuple(map(int, digits)), int(color))
            for digits, color in (row.split() for row in rows)]


def value(columns, x):
    answer = 0
    for v, color in columns:
        if sum(a*b for a, b in zip(x, v)) % 3:
            answer ^= color
    return answer


def verify_columns(columns):
    k = len(columns[0][0])
    directions = set()
    for v, c in columns:
        assert len(v) == k and all(0 <= a < 3 for a in v)
        assert c in {1, 2, 3} and any(v)
        scale = next(a for a in v if a)
        directions.add(tuple((scale*a) % 3 for a in v))
    assert len(directions) == len(columns)
    outputs = Counter(value(columns, x) for x in product(range(3), repeat=k))
    assert outputs[0] == 1
    print(f"dimension {k}, {len(columns)} columns, output counts {sorted(outputs.items())}")
    return outputs


def lift(columns):
    # The three lines become active, respectively, at y1+y2=0, y2=0, y1=0.
    line_generators = {1: (1, 1), 2: (0, 1), 3: (1, 0)}
    k = len(columns[0][0])
    extended = []
    for v, color in columns:
        t = line_generators[color]
        for a in range(3):
            extended.append((v + tuple((a*z) % 3 for z in t), color))
    extended.append(((0,)*k + (1, 0), 1))
    extended.append(((0,)*k + (0, 1), 2))
    return extended


if __name__ == "__main__":
    columns = read_witness()
    assert len(columns) == 15
    verify_columns(columns)
    verify_columns(lift(columns))
