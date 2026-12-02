"""Small instances of prime-primary saturation, checked by enumerating actual lines."""

from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm


@lru_cache(None)
def line_members(m, n):
    # Each bit identifies one cyclic subgroup generator. At each point store all
    # generators whose integer multiples include that point. No local criterion.
    origin_lines = [0] * (m * n)
    for dx, dy in product(range(m), range(n)):
        bit = 1 << (dx*n + dy)
        order = lcm(m // gcd(dx, m), n // gcd(dy, n))
        for k in range(order):
            origin_lines[(k*dx % m)*n + k*dy % n] |= bit
    return origin_lines


def verify(m, n, cap):
    assert len(cap) == len(set(cap))
    members = line_members(m, n)
    count = 0
    for (x, y), (v, w), (r, s) in combinations(cap, 3):
        d1 = (v-x) % m * n + (w-y) % n
        d2 = (r-x) % m * n + (s-y) % n
        assert not members[d1] & members[d2], (m, n, (x, y), (v, w), (r, s))
        count += 1
    return count


def merge(first, mod1, second, mod2):
    return next(k for k in range(first, mod1*mod2, mod1) if k % mod2 == second)


def case(p, a, w, n, cap, extra=0):
    verify(w, n, cap)
    M = 0
    while p**M < len(cap):
        M += 1
    d = (2*a-2) if p == 2 else (3*a-2)
    height = p**(d+M+extra)
    points = []
    # Use descending tags, including the top tag of the entire available range.
    for tag_index, (u, v) in enumerate(cap):
        tag = p**M - 1 - tag_index
        for x in range(p**a):
            digits = [x//p**j % p for j in range(a)]
            if p == 2:
                h = sum(4**j * digit for j, digit in enumerate(digits[:-1]))
            else:
                h = sum(p**(3*j)*((digit*digit) % p + p*digit)
                        for j, digit in enumerate(digits))
            # At extra>0 deliberately use a non-homomorphic section (at the
            # level of ambient groups), yet retain reduction to the seed cap.
            y = (tag + p**M*h) % p**(d+M)
            if extra:
                y += p**(d+M) * ((x + tag_index) % p**extra)
            points.append((merge(u, w, x, p**a), merge(v, n, y, height)))
    checked = verify(w*p**a, n*height, points)
    print(w*p**a, n*height, len(points), checked)
    return checked


if __name__ == '__main__':
    square = list(product(range(2), repeat=2))
    cases = [(2, 1, 3, 3, square), (2, 2, 3, 1, [(0, 0), (2, 0)]),
             (2, 2, 3, 3, square), (2, 3, 3, 1, [(0, 0), (1, 0)]),
             (3, 1, 2, 2, square), (5, 1, 2, 2, square),
             (2, 2, 3, 1, [(0, 0), (1, 0)], 1),
             (3, 1, 2, 2, square, 1)]
    print('width height size triples')
    print('Total triples:', sum(case(*args) for args in cases))
