"""Exact checks of the toric-cap digit deletion, using an independent gcd oracle."""
from itertools import combinations, permutations, product
from math import gcd
from random import Random


def retain(p, a, b, coordinates):
    keep = set()
    for y, z in combinations(coordinates, 2):
        difference = abs(y-z)
        if not difference:
            continue
        j = 0
        while difference % p == 0:
            difference //= p
            j += 1
        keep.update(range(j, min(b, j+a)))
    kept = sorted(keep)
    result = [sum((y // p**j % p) * p**i for i, j in enumerate(kept)) for y in coordinates]
    assert len(set(result)) == len(set(coordinates))
    assert len(kept) <= min(b, a*(len(set(coordinates))-1))
    return len(kept), result


def allowable(xmod, ymod, y0, y1, y2):
    # A residue t mod xmod lifts iff h*xmod*(y1-y0) == (y2-y0)-t*(y1-y0)
    # mod ymod for some integer h. This one-variable congruence is a gcd test.
    d, v = y1 - y0, y2 - y0
    g = gcd(ymod, xmod*d)
    return tuple(t for t in range(xmod) if (v-t*d) % g == 0)


def check(p, a, b, coords):
    c, after = retain(p, a, b, coords)
    xmod, before_mod, after_mod = p**a, p**b, p**c
    checks = 0
    for anchor, left, right in permutations(range(len(coords)),3):
        ix = (anchor,left,right)
        assert allowable(xmod,before_mod,*(coords[i] for i in ix)) == allowable(
            xmod,after_mod,*(after[i] for i in ix))
        checks += 1
    return checks, b-c


def main():
    checks = 0
    deleted = 0
    for p, a, b in [(2,1,4),(2,2,4),(2,2,5),(3,1,3)]:
        # Translation of all three preserves the original relation; include all anchors,
        # ordered directions, repeated coordinates and every pair observed from zero.
        for y,z in product(range(p**b),repeat=2):
            count, d = check(p,a,b,[0,y,z])
            checks += count
            deleted += d
    rng = Random(9007)
    for p, a, b in [(2,3,40),(3,3,45),(5,2,32),(7,2,30)]:
        for _ in range(90):
            # Long common prefixes, negative differences and near-top split levels.
            levels = sorted(rng.sample(range(b), 5))
            ys = [sum(rng.randrange(p)*p**i for i in levels) for _ in range(7)]
            ys.extend((ys[0],(ys[0]+p**(b-1))%p**b))
            count, d = check(p,a,b,ys)
            checks += count
            deleted += d
    print(f'{checks} exact scalar-residue sets agreed; {deleted} digit columns deleted.')


if __name__ == '__main__':
    main()
