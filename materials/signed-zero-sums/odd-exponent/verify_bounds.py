"""Exact checks for the odd-exponent bounds, using only integer/rational arithmetic."""

from fractions import Fraction
from itertools import product


def cos_upper(x):
    return 1 - x*x/2 + x**4/24


def distinct_sums(order, terms):
    dimension = len(terms[0])
    residues = {tuple(sum(s * g[i] for s, g in zip(bits, terms)) % order
                      for i in range(dimension))
                for bits in product(range(2), repeat=len(terms))}
    if len(residues) != 2 ** len(terms):
        raise ValueError(f"subset sums collide modulo {order}")
    return len(residues)


def mixed_threshold():
    b = Fraction(201128, 100000)
    # 3.141 < pi < 22/7; cos(x) <= cos_upper(x) on [0,1] and
    # cos_upper decreases there. The lower cosine bound is 1 - x^2/2.
    assert 1 + 1 / cos_upper(Fraction(3141, 21000)) > b
    assert (b / 2)**124 > 2
    checked = []
    u = 26
    while (3**u * 7**26).bit_length() - 1 < 124:
        v = 26
        while (n := 3**u * 7**v).bit_length() - 1 < 124:
            length = n.bit_length() - 1
            assert b**length > n
            checked.append((u, v))
            v += 1
        u += 1
    assert len(checked) == 16
    # The exponent-only bound cannot give the threshold 25.
    cosine_lower = 1 - Fraction(22, 147)**2 / 2
    ceiling = 1 + 1 / cosine_lower
    n = 3**27 * 7**25
    assert ceiling**(n.bit_length()-1) < n
    return checked


def main():
    for m, bound in ((7, Fraction(21, 10)), (21, Fraction(201, 100))):
        assert 1 + 1 / cos_upper(Fraction(31, 10*m)) > bound
    assert 21**21 > 10**21 * 7**8 and 7**5 > 2**14
    assert (7**3).bit_length()-1 == 8
    assert (7**4).bit_length()-1 == 11
    assert (7**5).bit_length()-1 == 14
    assert Fraction(7*6, 40) > 1
    assert 21**50 > 2**200 and 201**200 > 2 * 200**200
    print("Original strict bounds for C7^r (r >= 3) and N=50 verified.")
    block = [(1,0),(0,1),(1,-2),(1,2),(3,-2)]
    for dimension in range(1, 7):
        terms = []
        for start in range(0, dimension-1, 2):
            terms.extend((0,)*start + pair + (0,)*(dimension-start-2) for pair in block)
        if dimension % 2:
            terms.extend((0,)*(dimension-1)+(v,) for v in (1,2))
        sums = distinct_sums(7, terms)
        upper = (21*dimension - 1)//8
        print(f"C7^{dimension}: {sums} distinct subsets; dissociated length {len(terms)}..{upper}")
    terms = [(v,0) for v in (1,2,4,8)] + [(0,v) for v in (1,2,4,8)]
    assert distinct_sums(23, terms) == 256 and 2**9 > 23*22
    print("C23^2: 256 distinct subset sums at length 8; length 9 excluded by 512 > 506.")
    print("N=26: the only pairs below the L=124 cutoff are", mixed_threshold())


if __name__ == "__main__":
    main()
