"""Check three exact-value constructions for groups of orders 135, 147, 189."""
from itertools import product

FOUR = ((0, 1, 0, 1), (1, 0, 0, 1), (1, 1, 0, -1), (1, -1, 0, 3))
SETS = (
    ((3, 3, 3, 5), FOUR + ((0, 0, 0, 1), (0, 0, 1, 0))),
    ((3, 3, 3, 7), FOUR + tuple((0, 0, 1, i) for i in (1, 2, 3))),
    ((3, 7, 7), ((1, 1, 0), (1, 0, 1), (1, 0, 3), (1, 1, 1),
                 (1, 2, 4), (1, 3, 0), (1, 5, 5))),
)


def subset_sums(moduli, seq):
    found = {(0,) * len(moduli)}
    for term in seq:
        shifted = {tuple((x + y) % m for x, y, m in zip(el, term, moduli)) for el in found}
        assert not found.intersection(shifted)
        found.update(shifted)
    return found


def check_signed_sums(moduli, seq):
    zero = (0,) * len(moduli)
    for c in product((-1, 0, 1), repeat=len(seq)):
        value = tuple(sum(k * term[i] for k, term in zip(c, seq)) % m for i, m in enumerate(moduli))
        assert value != zero or not any(c)


def main():
    for moduli, seq in SETS:
        found = subset_sums(moduli, seq)
        check_signed_sums(moduli, seq)
        assert len(found) == 2 ** len(seq)
        print(moduli, len(found), "distinct subset sums; only trivial signed zero")
        if moduli == (3, 7, 7):
            for a in range(3):
                print("Missing (u,v) at first coordinate", a, ":",
                      [(u, v) for u, v in product(range(7), repeat=2) if (a, u, v) not in found])


if __name__ == "__main__":
    main()
