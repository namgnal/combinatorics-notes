"""Finite cross-checks for the large constant-symmetry family in Problem 27."""

from collections import Counter
from fractions import Fraction
from itertools import product

A, B = "00011", "00101"
D = len(A)


def words(length):
    return map("".join, product("01", repeat=length))


def overlaps(source, target, *, include_full=False):
    limit = min(len(source), len(target)) + int(include_full)
    return [size for size in range(1, limit) if source[-size:] == target[:size]]


def belongs(v, w):
    return (
        len(v) == len(w) > 2 * D and v.startswith(A) and v.endswith(B)
        and w.startswith(B) and w.endswith(A) and v.count("1") == w.count("1")
        and all(overlaps(x, y) == ([] if x == y else [D])
                for x, y in product((v, w), repeat=2))
    )


def stopped(z, v, w):
    return z.endswith(v) and v not in z[:-1] and w not in z[:-1]


def swap(z, v, w):
    assert stopped(z, v, w)
    x = z[:-len(v)]
    v_block, w_block = v[:-D], w[:-D]
    copies = 0
    while x.endswith(v_block):
        x = x[:-len(v_block)]
        copies += 1
    return x + w_block * copies + w


def race_probability(v, w, p):
    def correlation(source, target):
        return sum(1 / (p ** target[:i].count("1")
                        * (1 - p) ** target[:i].count("0"))
                   for i in overlaps(source, target, include_full=True))

    winning = correlation(w, w) - correlation(w, v)
    losing = correlation(v, v) - correlation(v, w)
    return winning / (winning + losing)


def check_automaton(v, w):
    """Count all stopped words by length and weight via an absorbing automaton."""
    prefixes = {word[:i] for word in (v, w) for i in range(len(word))}
    states = sorted(prefixes, key=len, reverse=True)
    transitions = {}
    for state in prefixes:
        for bit in "01":
            extended = state + bit
            transitions[state, bit] = (
                extended if extended in (v, w)
                else next(prefix for prefix in states if extended.endswith(prefix))
            )

    unfinished = Counter({("", 0): 1})
    for _ in range(3 * len(v) + 1):
        next_unfinished, v_hits, w_hits = Counter(), Counter(), Counter()
        for (state, weight), count in unfinished.items():
            for bit in "01":
                reached = transitions[state, bit]
                new_weight = weight + int(bit)
                if reached == v:
                    v_hits[new_weight] += count
                elif reached == w:
                    w_hits[new_weight] += count
                else:
                    next_unfinished[reached, new_weight] += count
        assert v_hits == w_hits
        unfinished = next_unfinished


def check_paths(v, w):
    for first, second in [(v, w), (w, v)]:
        block = first[:-D]
        for i in range(len(v) + 2):
            for past in words(i):
                for j in range(3):
                    z = past + block * j + first
                    if stopped(z, first, second):
                        paired = swap(z, first, second)
                        assert stopped(paired, second, first)
                        assert swap(paired, second, first) == z
                        assert sorted(paired) == sorted(z)
        for p in (Fraction(1, 8), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
            assert race_probability(first, second, p) == Fraction(1, 2)


def main():
    assert all(not overlaps(x, y) for x, y in product((A, B), repeat=2))
    examples = []
    counts = []
    for length in range(11, 19):
        middles = list(words(length - 2 * D))
        count = 0
        for x, y in product(middles, repeat=2):
            v, w = A + x + B, B + y + A
            if belongs(v, w):
                count += 1
                if not examples or (len(examples) == 1 and x != y):
                    examples.append((v, w))
                assert w not in v + v
                assert stopped(v[:-D] + v, v, w) and not stopped(v[:-D] + w, w, v)
        counts.append(count)
    for v, w in examples:
        check_paths(v, w)
        check_automaton(v, w)
    print("Exact counts for lengths 11 through 18:", counts)
    print("Two-way path map, overlap odds and exact automaton counts verified for:", examples)


if __name__ == "__main__":
    main()
