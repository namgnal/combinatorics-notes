"""Verify the seven-element block in C_3^3 + C_9 using only Python."""
from itertools import product

MODULI = (3, 3, 3, 9)
BLOCK = (
    (-1, 1, -1, 4),
    (-1, -1, 0, 2),
    (1, 0, 0, 1),
    (0, 1, 0, 1),
    (0, 0, -1, -1),
    (0, 0, 1, -1),
    (0, 0, 0, -1),
)


def group_sum(coefficients):
    return tuple(
        sum(c * g[j] for c, g in zip(coefficients, BLOCK)) % m
        for j, m in enumerate(MODULI)
    )


def signed(n):
    return (n + 1) % 3 - 1


def main():
    subset_sums = {group_sum(c) for c in product((0, 1), repeat=7)}
    assert len(subset_sums) == 128
    zero = (0, 0, 0, 0)
    vanishing = [c for c in product((-1, 0, 1), repeat=7) if group_sum(c) == zero]
    assert vanishing == [(0,) * 7]
    print("Subset sums:", len(subset_sums), "distinct of 128")
    print("Signed sums:", len(vanishing), "zero of 2187, from the zero tuple")

    table = []
    for x, y, z in product((0, 1, -1), repeat=3):
        if next((t for t in (x, y, z) if t), 0) != 1:
            continue
        c = (z, y, signed(y + z), signed(y - z), x, signed(x + z), signed(x + y))
        v = group_sum(c)
        assert v[:3] == (0, 0, 0) and v[3] in (3, 6)
        table.append(v[3])
    print("C_9 residues at 13 projective tests:", table)


if __name__ == "__main__":
    main()
