"""Verify ordinary queen attacks, binary-cube coverage, and the full geometric stabilizer."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path


DIMENSION = 9
CORNER_COUNT = 1 << DIMENSION
DIRECTORY = Path(__file__).resolve().parent


def read_faces(path):
    faces = []
    for line in path.read_text().splitlines():
        mask, base = map(int, line.split())
        if not (0 <= mask < CORNER_COUNT and 0 <= base < CORNER_COUNT) or mask & base:
            raise ValueError(f"invalid wildcard mask and base: {line}")
        faces.append((mask, base))
    return faces


def queen_coordinates(mask, base):
    return tuple(1 if mask & 1 << i else 2 * ((base >> i) & 1) for i in range(DIMENSION))


def stabilizer(faces):
    # A reflection sends the unique point face to zero. An automorphism in
    # the new coordinates must fix zero and is therefore a pure permutation.
    origin, = (base for mask, base in faces if mask == 0)
    normalized = {(mask, (base ^ origin) & ~mask) for mask, base in faces}
    edge_bases = dict(normalized)
    # The unique edge parallel to coordinate i has a fixed number of 1 bits.
    # An automorphism maps it to an edge with the same weight.
    classes = {}
    for i in range(DIMENSION):
        weight = edge_bases[1 << i].bit_count()
        classes.setdefault(weight, []).append(i)
    for parts in product(*(permutations(indices) for indices in classes.values())):
        perm = dict(zip((i for group in classes.values() for i in group),
                        (i for group in parts for i in group)))
        def change(bits):
            return sum(1 << perm[i] for i in range(DIMENSION) if bits & 1 << i)
        if all((change(mask), change(base)) in normalized for mask, base in normalized):
            yield tuple(perm[i] for i in range(DIMENSION))


def verify(count, required_stabilizer_order, required_volume):
    faces = read_faces(DIRECTORY / f"witness-{count}.txt")
    if len(faces) != count or len({mask for mask, base in faces}) != count:
        raise ValueError("unexpected face count or repeated direction")
    points = [queen_coordinates(mask, base) for mask, base in faces]
    for first, second in combinations(points, 2):
        distances = {abs(x - y) for x, y in zip(first, second)}
        if not {1, 2} <= distances:
            raise ValueError(f"ordinary-board attack between {first} and {second}")
    occupancy = Counter(corner for mask, base in faces for corner in range(CORNER_COUNT)
                        if corner & ~mask == base)
    if max(occupancy.values()) != 1 or len(occupancy) != required_volume:
        raise ValueError("incorrect binary-cube coverage")
    symmetries = set(stabilizer(faces))
    if len(symmetries) != required_stabilizer_order:
        raise ValueError("unexpected stabilizer order")
    if count == 88 and (1, 2, 0, 4, 5, 3, 7, 8, 6) not in symmetries:
        raise ValueError("missing stated simultaneous three-cycle")
    ranks = dict(sorted(Counter(mask.bit_count() for mask, base in faces).items()))
    print(f"{count} queens: {comb(count, 2)} nonattacking pairs, {len(occupancy)} distinct corners, "
          f"stabilizer order {len(symmetries)}, ranks {ranks}")


if __name__ == "__main__":
    verify(89, 1, 507)
    verify(88, 3, 499)
    volumes = sorted(1 << mask.bit_count() for mask in range(CORNER_COUNT))
    assert sum(volumes[:89]) == 507 and sum(volumes[:90]) == 515 > CORNER_COUNT
    print("90 distinct directions require at least 515 corners. The exact unrestricted maximum is 89.")
