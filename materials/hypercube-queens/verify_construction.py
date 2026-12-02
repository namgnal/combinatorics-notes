"""Check the explicit queens construction on the ordinary board {0,1,2,3}^d."""

from itertools import combinations, product
from math import comb


def even_layer(dimension):
    """Rotate the input bits and complement the first low bit."""
    if dimension < 2 or dimension % 2:
        raise ValueError("even_layer needs a positive even dimension")
    points = []
    for high in product((0, 1), repeat=dimension):
        low = [*high[1:], high[0]]
        low[0] = 1 - low[0]
        points.append(tuple(2 * h + b for h, b in zip(high, low)))
    return points


def placement(dimension):
    if dimension % 2 == 0:
        return even_layer(dimension)
    if dimension < 5:
        raise ValueError("the odd-dimensional construction starts at five")
    bottom = [p + q + (0,) for p, q in product(even_layer(2), even_layer(dimension - 3))]
    top = [r + (3,) for r in even_layer(dimension - 1)]
    return bottom + top


def check(dimension, points):
    # The check uses only the rules of the board; it does not use the parity argument.
    if any(len(p) != dimension or any(v not in range(4) for v in p) for p in points):
        raise ValueError("invalid grid coordinate")
    if len(points) != 2**dimension or len(set(points)) != len(points):
        raise ValueError("wrong number of distinct points")
    if len({tuple(v // 2 for v in p) for p in points}) != 2**dimension:
        raise ValueError("two points in a single small box")
    for p, q in combinations(points, 2):
        distances = {abs(u - v) for u, v in zip(p, q) if u != v}
        if len(distances) < 2:
            raise ValueError(f"attack between {p} and {q}")
    print(f"d={dimension}: {len(points)} queens, {comb(len(points), 2)} pairs, no attack")


if __name__ == "__main__":
    for d in (2, 4, 5, 6, 7, 8, 9):
        check(d, placement(d))
