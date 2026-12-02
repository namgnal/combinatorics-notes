"""Audit the side-nine formulas without generating whole queen placements."""
from itertools import permutations, product


def check_cyclic(rows):
    # If the residues differ on a nonempty proper set of coordinates, follow
    # its boundary around the cycle. A changed predecessor followed by an
    # unchanged coordinate gives a nonzero multiple of three there (each
    # local high digit is bijective in the predecessor). A changed residue
    # also gives a difference prime to three. Such a pair cannot attack.
    # Thus only pairs differing at every coordinate still need testing.
    states = tuple(permutations(range(3), 2))
    for step in (1, 2, 4):
        for start in states:
            paths = {start}
            for row in rows:
                next_paths = set()
                for x, y in paths:
                    for a, b in states:
                        h, j = int(row[a]), int(row[b])
                        left = a + 3 * ((1 + h // 3) * x + h)
                        right = b + 3 * ((1 + j // 3) * y + j)
                        if (left - right) % 9 in (step, 9 - step):
                            next_paths.add((a, b))
                paths = next_paths
            if start in paths:
                raise ValueError(("cyclic attack", rows, step, start))
    print(f"d={len(rows)}: no closed attacking path")


def check_matrix():
    rows = ((1, 0, 2, 0), (1, 1, 0, 1), (2, 0, 1, 1), (0, 1, 0, 1))
    for v in product((-1, 0, 1), repeat=4):
        if not any(v):
            continue
        image = [sum(r * s for r, s in zip(row, v)) % 3 for row in rows]
        if any(s == 0 and h != 0 for s, h in zip(v, image)):
            continue
        # After reversing direction if necessary, a candidate step is 1+3k
        # times v. In a changing coordinate, a' = a+v-3c with c/v in {0,1}.
        # Thus (Mv)/v must lie in {k,k+1} at every changing coordinate.
        ratios = {h * s % 3 for s, h in zip(v, image) if s}
        if ratios != {0, 1, 2}:
            raise ValueError(("unexcluded displacement", v, image))
    print("d=4: each of 80 possible residue directions excluded")


if __name__ == "__main__":
    check_cyclic(("300", "030", "123"))
    check_matrix()
    check_cyclic(("323", "123", "300", "035", "513"))
