"""Independent raw-orbit oracle for the primary factorization of torus caps."""

from functools import lru_cache
from itertools import combinations, product
from math import gcd


@lru_cache(maxsize=None)
def directions(width, height):
    """List all cyclic subgroups by enumerating the orbit of every group element."""
    seen = set()
    membership = [[0] * height for _ in range(width)]
    for dx, dy in product(range(width), range(height)):
        x = y = 0
        orbit = []
        while True:
            orbit.append((x, y))
            x, y = (x + dx) % width, (y + dy) % height
            if (x, y) == (0, 0):
                break
        group = frozenset(orbit)
        if group in seen:
            continue
        bit = 1 << len(seen)
        seen.add(group)
        for x, y in group:
            membership[x][y] |= bit
    return membership


def collinear(width, height, a, b, c):
    lookup = directions(width, height)
    def mask(point):
        return lookup[(point[0] - a[0]) % width][(point[1] - a[1]) % height]
    return bool(mask(b) & mask(c))


def check_cap(width, height, points):
    assert len(set(points)) == len(points)
    for triple in combinations(points, 3):
        assert not collinear(width, height, *triple), (width, height, triple)


def maximum_base(width, height):
    """Translation symmetry fixes 0 in a maximum cap of a nonempty base."""
    candidates = list(product(range(width), range(height)))[1:]
    best = [(0, 0)]

    def search(chosen, remaining):
        nonlocal best
        if len(chosen) > len(best):
            best = chosen[:]
        for i, c in enumerate(remaining):
            if len(chosen) + len(remaining) - i <= len(best):
                return
            allowed = [d for d in remaining[i + 1:]
                       if all(not collinear(width, height, a, c, d) for a in chosen)]
            search(chosen + [c], allowed)

    search([(0, 0)], candidates)
    return best


def ceil_log(p, s):
    e = 0
    while p**e < s:
        e += 1
    return e


def tags_and_digits(p, a, x):
    digits = [(x // p**j) % p for j in range(a)]
    if p == 2:
        return sum(4**j * digit for j, digit in enumerate(digits[:-1]))
    return sum(p**(3*j) * ((digit**2) % p + p * digit)
               for j, digit in enumerate(digits))


def crt_pair(x, m, y, n):
    assert gcd(m, n) == 1
    return next(value for value in range(x, m*n, m) if value % n == y)


def verify_case(w, N, p, a, full_search=False):
    base = maximum_base(w, N)
    s = len(base)
    d = 2*a-2 if p == 2 else 3*a-2
    M = ceil_log(p, s)
    px, py = p**a, p**(M+d)
    points = []
    for tag, (u, v) in enumerate(base):
        for x in range(px):
            y = (tag + p**M * tags_and_digits(p, a, x)) % py
            points.append((crt_pair(x, px, u, w), crt_pair(y, py, v, N)))
    check_cap(w*px, N*py, points)
    if full_search:
        assert len(maximum_base(w*px, N*py)) == len(points)
    return f"{w}x{N} has {s}; {w*px}x{N*py} has {len(points)}"


def main():
    cases = [(3,1,2,1,True), (5,1,2,1,True), (3,3,2,1,False),
             (3,1,2,2,False), (3,1,2,3,False), (5,5,2,1,False),
             (2,1,3,1,False), (2,2,3,1,False), (2,1,5,1,False)]
    for case in cases:
        print(verify_case(*case))
    # Audit projected coincidences and the two-point exception by brute force.
    # Fix one local x on G0 times a cyclic 2^2 column.
    for w, N in [(3,1),(3,3)]:
        base_size = len(maximum_base(w, N))
        slice_points = list(product(range(w), range(N*4)))
        for a, b, c in combinations(slice_points, 3):
            projection = {(u, v % N) for u, v in (a,b,c)}
            if len(projection) < 3:
                assert collinear(w, N*4, a, b, c)
        assert len(maximum_base(w, N*4)) == base_size
    print("All constructed triples, two global exhaustive optima, and two sliced maxima passed.")


if __name__ == "__main__":
    main()
