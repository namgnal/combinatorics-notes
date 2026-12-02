"""Check toric lines using simultaneous linear congruences for the scalar multiple."""
from itertools import combinations
from math import gcd


def digit_cap(p, a):
    height = p ** (3 * a - 1)
    result = []
    for x in range(p ** a):
        remainder, y = x, 0
        for j in range(a):
            remainder, digit = divmod(remainder, p)
            code = digit * digit % p + p * digit
            y += p ** (3 * j + 1) * code
        result.extend(((x, y % height), (x, (y + 1) % height)))
    return result


def congruence(coefficient, modulus):
    divisor = gcd(coefficient, modulus)
    reduced = modulus // divisor
    inverse = pow(coefficient // divisor, -1, reduced)
    return divisor, inverse, reduced


def solves(target, first, second):
    x, y = target
    dx, ix, mx = first
    dy, iy, my = second
    if x % dx or y % dy:
        return False
    return (x // dx * ix - y // dy * iy) % gcd(mx, my) == 0


def verify(p, a):
    m, n = p ** a, p ** (3 * a - 1)
    points = digit_cap(p, a)
    assert len(set(points)) == 2 * m
    for i, (x, y) in enumerate(points):
        directions = []
        for xx, yy in points[i+1:]:
            difference = ((xx - x) % m, (yy - y) % n)
            directions.append((difference, congruence(difference[0], m),
                               congruence(difference[1], n)))
        for (u, ux, uy), (v, vx, vy) in combinations(directions, 2):
            assert not solves(v, ux, uy) and not solves(u, vx, vy), (p, a, i, u, v)
    return m, n, len(points)


if __name__ == '__main__':
    for pair in [(2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),
                 (5,1),(5,2),(5,3),(7,2),(11,2)]:
        print(pair, verify(*pair), flush=True)
