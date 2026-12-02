"""Reconstruct three short formulas for toroidal queens; check literal move rays."""
from itertools import combinations, product

RULES = {
    3: ("300", "030", "123"),
    5: ("323", "123", "300", "035", "513"),
}
MATRIX = ("1020", "1101", "2011", "0101")


def point(digits):
    dimension = len(digits)
    if dimension == 4:
        upper = [sum(int(m) * a for m, a in zip(row, digits)) % 3 for row in MATRIX]
    else:
        upper = []
        for i, a in enumerate(digits):
            rule = int(RULES[dimension][i][a])
            factor = 1 + rule // 3
            upper.append((factor * digits[i - 1] + rule % 3) % 3)
    return tuple(a + 3 * b for a, b in zip(digits, upper))


def verify(dimension):
    points = [point(a) for a in product(range(3), repeat=dimension)]
    occupied = set(points)
    residues = {tuple(coordinate % 3 for coordinate in p) for p in points}
    if len(occupied) != 3**dimension or len(residues) != len(occupied):
        raise ValueError("expected one point per mod-three class")
    if any(x not in range(9) for p in points for x in p):
        raise ValueError("point outside the board")
    # Start with the primitive direction and step definition in the source paper.
    moves = {tuple(t * x % 9 for x in v)
             for v in product((-1, 0, 1), repeat=dimension) if any(v)
             for t in range(1, 9)}
    for p, q in combinations(points, 2):
        displacement = tuple((x - y) % 9 for x, y in zip(p, q))
        if displacement in moves:
            raise ValueError(f"attacking pair {p}, {q}")
    print(f"d={dimension}: {len(points)} residue classes, "
          f"{len(points) * (len(points) - 1) // 2} pairs, no attacks")


if __name__ == "__main__":
    for d in (3, 4, 5):
        verify(d)
