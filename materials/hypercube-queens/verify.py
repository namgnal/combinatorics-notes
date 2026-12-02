"""Verify two finite witnesses by tracing every queen ray on the ordinary board."""
from itertools import product
from pathlib import Path


def verify(points, dimension):
    occupied = set(points)
    if len(points) != 2**dimension or len(occupied) != len(points):
        raise ValueError("incorrect size or a repeated square")
    if any(len(p) != dimension or any(x not in range(4) for x in p) for p in points):
        raise ValueError("off-board coordinate")
    cubes = {tuple(x // 2 for x in p) for p in occupied}
    if len(cubes) != 2**dimension:
        raise ValueError("some two-cell block has multiple queens")
    for direction in product((-1, 0, 1), repeat=dimension):
        if not any(direction):
            continue
        for source in occupied:
            for distance in range(1, 4):
                target = tuple(x + distance * v for x, v in zip(source, direction))
                if any(x < 0 or x > 3 for x in target):
                    break
                if target in occupied:
                    raise ValueError((source, target))
    # Check domination independently. It also follows from attainment of the upper bound.
    for point in product(range(4), repeat=dimension):
        if point in occupied:
            continue
        own_cube = tuple(x // 2 for x in point)
        if not any(
            tuple(x // 2 for x in q) == own_cube
            and max(abs(x-y) for x,y in zip(point, q)) == 1
            for q in occupied
        ):
            raise ValueError(("undominated", point))
    print(f"d={dimension}, {len(points)} queens, {len(cubes)} occupied blocks, no attacking pair, full domination")


def read_seed():
    words = Path(__file__).with_name("seed5.txt").read_text().split()
    return [tuple(map(int, word)) for word in words]


if __name__ == "__main__":
    verify([(0, 1), (1, 3), (2, 0), (3, 2)], 2)
    verify(read_seed(), 5)
