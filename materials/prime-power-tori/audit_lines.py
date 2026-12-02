"""Independent line-coset bucket count on the digit caps; no scalar-pair tests."""
from collections import Counter
from math import gcd


def cap(p,a):
    m = p**a
    n = p**(3*a-1)
    design = set()
    for x in range(m):
        digits = [(x//p**j) % p for j in range(a)]
        y = sum(((d*d)%p + p*d)*p**(3*j+1) for j,d in enumerate(digits)) % n
        design.add((x,y))
        design.add((x,(y+1)%n))
    assert len(design)==2*m
    return m,n,design


def check(p,a):
    m,n,design = cap(p,a)
    tested = 0
    def occupancy(keys):
        nonlocal tested
        tested += 1
        if max(Counter(keys).values()) > 2:
            raise ValueError((p,a,tested))
    # Unit second coordinate: all lines are cosets of some (s,1).
    for s in range(m):
        occupancy((x-s*y)%m for x,y in design)
    # Unit first coordinate, nonunit second: cosets of (1,s).
    for s in range(0,n,p):
        modulus = gcd(n,m*s)
        occupancy((y-s*x)%modulus for x,y in design)
    return (p,a),len(design),tested


if __name__=="__main__":
    for pair in ((2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(5,2),(5,3),(7,2),(11,2)):
        print(check(*pair),flush=True)
