"""Check the random-tree collision identity and the numerical constants of the rank bound."""
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product
from math import ceil, comb


def ordered_collisions(n, k):
    m = n - k
    per_leaf = 1 + sum((Fraction(1 << j, comb(k + j, k)) for j in range(m)), Fraction())
    return (1 << m) * per_leaf


def leaf_masks(available, depth):
    if depth == 0:
        yield (available,)
        return
    for axis in range(available.bit_length()):
        if available & 1 << axis:
            subtrees = tuple(leaf_masks(available ^ (1 << axis), depth - 1))
            for left, right in product(subtrees, repeat=2):
                yield left + right


def check_small_trees(n, depth):
    collisions = tree_count = 0
    for leaves in leaf_masks((1 << n) - 1, depth):
        tree_count += 1
        collisions += sum(multiplicity**2 for multiplicity in Counter(leaves).values())
    observed = Fraction(collisions, tree_count)
    expected = ordered_collisions(n, n - depth)
    if observed != expected:
        raise ValueError(f"tree collision mismatch in dimension {n}, depth {depth}")
    print(f"n={n} depth={depth}: {tree_count} trees, mean ordered collisions {observed}")


def print_constants():
    getcontext().prec = 65
    one, two = Decimal(1), Decimal(2)
    log_two = two.ln()
    lo, hi = Decimal("0.2"), Decimal("0.25")
    for _ in range(190):
        p = (lo + hi) / two
        entropy = -(p * p.ln() + (one - p) * (one - p).ln()) / log_two
        if entropy > one - p:
            hi = p
        else:
            lo = p
    p = (lo + hi) / two
    rate = one - p
    derivative = (rate / p).ln() / log_two
    beta = one / (two * (one + derivative))
    for name, value in (("p", p), ("R", rate), ("2^R", two ** rate), ("beta", beta)):
        print(f"{name} = {value:.50f}")


if __name__ == "__main__":
    for n, depth in ((1, 0), (2, 1), (3, 2), (4, 2), (4, 3), (5, 3), (6, 3)):
        check_small_trees(n, depth)
    for n in (9, 16, 32, 64, 128, 256):
        k = next(i for i in range(n + 1) if comb(n, i) >= 1 << (n - i))
        leaves = 1 << (n - k)
        lower = ceil(Fraction(leaves**2, ordered_collisions(n, k)))
        print(f"n={n}, k={k}: rank lower {lower}, rank upper {min(comb(n, k), leaves)}")
    print_constants()
