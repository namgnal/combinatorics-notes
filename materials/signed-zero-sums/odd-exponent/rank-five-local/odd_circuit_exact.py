"""Exact Fourier obstruction for the circuit (1,1,3) in a putative 13-set."""

from fractions import Fraction
from itertools import product


WEIGHTS = {
    (0, 1): 4720, (1, 1): 1386, (1, 2): 2003, (1, 3): 2772,
    (1, 6): 4995, (2, 2): 6503, (2, 3): 5117, (3, 3): 1881,
}


def orbit(x, y):
    return {(x, y), (y, x), (-x % 7, -y % 7), (-y % 7, -x % 7)}


def cosine_lower_bounds():
    # cos(2k*pi/7), k=1,2,3, are the three roots in decreasing order.
    rough = [62348, -22253, -90097]
    def minimal(x):
        return 8*x**3 + 4*x*x - 4*x - 1
    for a in rough:
        assert minimal(Fraction(a,100000))*minimal(Fraction(a+1,100000)) < 0
    return [100000, *rough, *reversed(rough)]


def main():
    # Relation g1+g2+3g3=0 gives g1=e1, g2=e2, g3=(2,2).
    support = {((a+2*c)%7, (b+2*c)%7) for a,b,c in product((-1,0,1),repeat=3)}
    exponents = {p: weight for g,weight in WEIGHTS.items() for p in orbit(*g)}
    assert set(exponents) == support - {(0,0)}
    lower = cosine_lower_bounds()
    scale = 10000
    at_zero = Fraction(scale+sum(exponents.values()),scale)
    lower_values = [
        Fraction(scale*100000 + sum(c*lower[(x*u+y*v)%7] for (x,y),c in exponents.items()),
                 scale*100000)
        for u,v in product(range(7),repeat=2)
    ]
    assert min(lower_values) > 0
    t = Fraction(3141,7000)
    assert 1 + 1/(1-t**2/2+t**4/24) > Fraction(2109,1000)
    assert at_zero*Fraction(2109,1000)**10 > 7**5
    print("P(0) =", at_zero, "P(chi) >=", min(lower_values), "for every character.")
    print("P(0)*(2109/1000)^10 > 7^5, ruling out this circuit.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact certificate checks")
    main()
