"""Construct prime-field quarter-turn templates and verify their boundary ports."""
import argparse
from functools import lru_cache
from math import isqrt

from prime_exceptions import EVEN_SEEDS_17, ODD_TEMPLATE, orbit


def prescribed_seeds(p, d):
    """Find the slope templates accepted by small_primes.cpp for this prime."""
    exponent = (p - 1) // d
    for generator in range(2, p):
        root = pow(generator, exponent, p)
        if pow(root, d // 2, p) != 1 and (d != 6 or pow(root, d // 3, p) != 1):
            break
    else:
        raise ValueError("the quotient has no generator of the requested order")
    root_labels = {pow(root, i, p): i for i in range(d)}

    @lru_cache(maxsize=None)
    def label(x):
        return root_labels[pow(x, exponent, p)]

    # Because p equals 1 modulo 2d, -1 has label zero. The labels of
    # s-1 and 1-s therefore agree at either index.
    if d == 4:
        for s in range(2, p-1):
            c, plus, minus = label(s), label(1+s), label(s-1)
            if len({0, c, plus, minus}) == 4:
                # Scale so the diagonal r+rs takes class zero. Since all four
                # classes differ, neither coordinate can then equal ±1.
                r = pow(generator, (-plus) % d, p)
                return [(r, r*s % p)]
    else:
        # (class of r, classes of s,1+s,1-s, parity of r, parity of c).
        # The scan includes both s and -s, so the diagonal labels can appear
        # in either order in the sieve, which tests unordered diagonal pairs.
        triples = [(1, (5, 5, 1), 1, 0),
                   (3, (4, 1, 2), 1, 0),
                   (2, (1, 2, 3), 0, 0)]
        seeds = []
        for r_label, target, parity_r, parity_c in triples:
            for s in range(2, p-1):
                if (label(s), label(1+s), label(s-1)) == target:
                    r = pow(generator, r_label, p)
                    c = r*s % p
                    seeds.append((r if r%2 == parity_r else r+p,
                                  c if c%2 == parity_c else c+p))
                    break
            else:
                raise ValueError("no prescribed slope template")
        return seeds
    raise ValueError("no prescribed slope template")


def construct(p, d):
    if d not in (4, 6):
        raise ValueError("the coset index must be 4 or 6")
    if p < 3 or any(p % k == 0 for k in range(2, isqrt(p)+1)):
        raise ValueError("p must be an odd prime")
    if (p-1) % (2*d):
        raise ValueError(f"p must equal 1 modulo {2*d} for this coset index")

    if d == 4 and p == 17:
        holes = [point for r, c in EVEN_SEEDS_17 for point in orbit(p, r, c)]
        return p, holes, list(EVEN_SEEDS_17)

    modulus = p if d == 4 else 2*p
    seeds = list(ODD_TEMPLATE[p]) if d == 6 and p in ODD_TEMPLATE else prescribed_seeds(p, d)
    holes = [] if d == 4 else [(p, p)]
    for h in range(1, p//2+1):
        if pow(h, (p-1)//d, p) != 1:
            continue
        multiplier = h if d == 4 or h%2 else h+p
        for r, c in seeds:
            holes.extend(orbit(modulus, multiplier*r, multiplier*c))
    return modulus, holes, seeds


def check(m,holes):
    assert len(holes)==len(set(holes))==m//2
    assert all(2<=r<=m-2 and 2<=c<=m-2 for r,c in holes)
    for k in (lambda r,c:r,lambda r,c:c,lambda r,c:r+c,lambda r,c:r-c):
        assert len({k(r,c) for r,c in holes})==len(holes)
    endpoints=set()
    for r,c in holes:
        for dr,dc in [(1,1),(-1,-1),(-1,1),(1,-1),(-1,0),(1,0),(0,-1),(0,1)]:
            step=min(m-r if dr>0 else r if dr<0 else m,
                     m-c if dc>0 else c if dc<0 else m)
            b=(r+dr*step,c+dc*step)
            assert b not in endpoints
            endpoints.add(b)
    assert len(endpoints)==8*len(holes)
    missing=4*m-len(endpoints)
    assert missing==(4 if m%2 else 0)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('p',type=int)
    parser.add_argument('index',type=int,choices=(4,6))
    args=parser.parse_args()
    m,holes,seeds=construct(args.p,args.index)
    check(m,holes)
    print(f"p={args.p} coset_index={args.index} seeds={seeds}"
          f" n={m+1} holes={len(holes)} distinct_endpoints={8*len(holes)}")
