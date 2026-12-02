"""Quarter-turn packing attaining Burchett's bound for n=2*13^a+1."""
import argparse
from collections import Counter


TEMPLATES = {13: ((2, 10), (3, 4), (32, 11)),
             17: ((3, 4), (12, 14), (9, 15), (5, 16))}


def folded(x, modulus):
    return min(x % modulus, -x % modulus)


def orbit(r, c, modulus):
    return [(r,c), (c,modulus-r), (modulus-r,modulus-c), (modulus-c,r)]


def construct(a, b=0):
    """Lift the modulus-26 and modulus-34 motifs, outermost 13 factors first."""
    if min(a,b)<0 or a+b==0:
        raise ValueError("choose nonnegative exponents with a+b>0")
    modulus = 2*13**a*17**b
    holes = [(modulus//2,modulus//2)]
    scale = 1
    for prime in [13]*a + [17]*b:
        reduced_modulus = modulus//scale
        for t in range(reduced_modulus//(2*prime)):
            multiplier=1+2*prime*t
            for r0,c0 in TEMPLATES[prime]:
                r = scale * folded(multiplier*r0, reduced_modulus)
                c = scale * folded(multiplier*c0, reduced_modulus)
                holes.extend(orbit(r, c, modulus))
        scale *= prime
    return modulus+1, holes


def check(n, holes):
    """Check line adjacency and actual finite-board ray endpoints directly."""
    N=n-1
    assert len(holes)==len(set(holes))==N//2
    assert all(2<=r<=N-2 and 2<=c<=N-2 for r,c in holes)
    assert all(len({key(r,c) for r,c in holes})==len(holes) for key in (
        lambda r,c:r,lambda r,c:c,lambda r,c:r+c,lambda r,c:r-c))
    border=Counter()
    for r,c in holes:
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr==dc==0:
                    continue
                steps=min((N-r if dr>0 else r if dr<0 else N),
                          (N-c if dc>0 else c if dc<0 else N))
                point=(r+dr*steps,c+dc*steps)
                assert 0 in point or N in point
                border[point]+=1
    assert len(border)==4*N and min(border.values())==max(border.values())==1
    return n,len(holes),len(border)


if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('a',type=int)
    ap.add_argument('b',type=int,nargs='?',default=0)
    args=ap.parse_args()
    for a,b in [(i,j) for i in range(args.a+1) for j in range(args.b+1) if i+j]:
        n,holes=construct(a,b)
        board,q,perimeter=check(n,holes)
        print(f"a={a} b={b} n={board} holes={q} singly hit border squares={perimeter}")
