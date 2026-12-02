"""Exclude four columns in a plane without an LP or lists of isomorphism classes."""

from fractions import Fraction
from itertools import combinations, product


def sums(columns, scalars):
    return {tuple(sum(a*g[i] for a,g in zip(mask,columns)) % 7 for i in (0,1))
            for mask in product(scalars, repeat=len(columns))}


def main():
    plane = set(product(range(7), repeat=2))
    nonzero = sorted(plane - {(0,0)})
    representatives = [x for x in nonzero if x <= tuple(-v % 7 for v in x)]
    total = 0
    for u,v in combinations(representatives,2):
        columns = [(1,0),(0,1),u,v]
        if any((x*Y-X*y)%7 == 0 for (x,y),(X,Y) in combinations(columns,2)):
            continue
        if len(sums(columns,(0,1))) != 16:
            continue
        total += 1
        difference = sums(columns,(-1,0,1))
        holes = plane - difference
        for a,b in nonzero:
            if all((a*x+b*y)%7 in (1,6) for x,y in holes):
                clique = {(x,y) for x,y in plane if (a*x+b*y)%7 in (0,2,4)}
                assert len(clique)==21
                assert all(((x-X)%7,(y-Y)%7) in difference for (x,y),(X,Y) in combinations(clique,2))
                break
        else:
            raise ValueError(f"no clique certificate for {columns}")
    assert 21*Fraction(2109,1000)**9 > 7**5
    print(f"Every one of {total} normalized planar four-sets has a 21-point clique certificate.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact certificate checks")
    main()
