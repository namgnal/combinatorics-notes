"""Verify all-width filled tori by the order/exponent criterion for a generated subgroup."""
from itertools import combinations
from math import gcd, lcm, prod


def prime_powers(z):
    factors = []
    divisor = 2
    while divisor * divisor <= z:
        exponent = 0
        while z % divisor == 0:
            z //= divisor
            exponent += 1
        if exponent:
            factors.append((divisor, exponent))
        divisor += 1
    if z > 1:
        factors.append((z, 1))
    return factors


def precision(p, a):
    return 2*a-2 if p == 2 else 3*a-2


def local_code(p, a, x):
    if p == 2:
        return sum(((x >> j) & 1) << (2*j) for j in range(a-1))
    value = 0
    for j in range(a):
        x, digit = divmod(x, p)
        value += p**(3*j) * (digit*digit % p + p*digit)
    return value % p**(3*a-2)


def construct(width):
    factors = prime_powers(width)
    local = []
    prefix_count = 2
    for p, a in factors:
        scale = 1
        while scale < prefix_count:
            scale *= p
        local.append((p, a, scale, scale * p**precision(p,a)))
        prefix_count *= p**a
    n = prod(data[3] for data in local)
    crt = [n//m * pow(n//m, -1, m) for _,_,_,m in local]
    points = []
    for x in range(width):
        for epsilon in range(2):
            prefix = epsilon
            y = 0
            for (p,a,scale,_), coeff in zip(local,crt):
                xp = x % p**a
                y += (prefix + scale*local_code(p,a,xp))*coeff
                prefix = prefix*p**a + xp
            points.append((x,y%n))
    return n, points


def cyclic(m, n, u, v):
    x,y = u
    z,w = v
    # Index of the integer lattice spanned by (m,0),(0,n),u,v.
    index = gcd(m*n, m*y, n*x, m*w, n*z, x*w-y*z)
    order = m*n // index
    exponent = lcm(m//gcd(m,x), n//gcd(n,y), m//gcd(m,z), n//gcd(n,w))
    return order == exponent


def verify_set(width, n, points):
    assert len(set(points)) == len(points)
    count = 0
    for i,(x,y) in enumerate(points):
        disp = [(xx-x,yy-y) for xx,yy in points[i+1:]]
        for u,v in combinations(disp,2):
            assert not cyclic(width,n,u,v), (width,i,u,v)
            count += 1
    return count


def join(x, m, y, n):
    return (x + m*((y-x)*pow(m,-1,n) % n)) % (m*n)


def nonsaturated_base(q, p, a):
    # A nonsingular anisotropic conic in the affine plane of odd prime order q.
    squares = {i*i%q for i in range(q)}
    delta = next(d for d in range(1,q) if d not in squares)
    base = [(u,v) for u in range(q) for v in range(q) if (u*u-delta*v*v)%q == 1]
    assert len(base) == q+1
    scale = 1
    while scale < len(base):
        scale *= p
    m, n = p**a, scale*p**precision(p,a)
    points = [(join(u,q,x,m),join(v,q,tag+scale*local_code(p,a,x),n))
              for tag,(u,v) in enumerate(base) for x in range(m)]
    assert len(set(points)) == m*(q+1)
    return m*q, n*q, points


def main():
    for width in (2,6,10,12,15,18,20,21,24,30,36,42,60,70):
        n, points = construct(width)
        assert len(set(points)) == 2*width
        count = verify_set(width,n,points)
        print(f'width {width}, height {n}, cap {len(points)}, all {count} triples passed')
    for q,p,a in [(3,2,1),(5,2,2),(7,3,1),(11,5,1)]:
        m,n,points = nonsaturated_base(q,p,a)
        count = verify_set(m,n,points)
        print(f'base {q} by {q} gives {m} by {n}, cap {len(points)}, {count} triples passed')


if __name__ == '__main__':
    main()
