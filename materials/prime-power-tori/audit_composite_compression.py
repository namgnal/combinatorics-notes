"""Check triple collinearity globally via the index of an integer lattice."""

from itertools import combinations, product
from math import gcd, lcm
from random import Random


def collinear(z,n,P,Q,R):
    u,v = Q[0]-P[0],Q[1]-P[1]
    s,t = R[0]-P[0],R[1]-P[1]
    index = gcd(z*n,z*v,z*t,n*u,n*s,u*t-v*s)
    order = z*n//index
    exp = lcm(z//gcd(z,u), n//gcd(n,v), z//gcd(z,s), n//gcd(n,t))
    return order == exp


def compress_column(p,a,b,orig):
    """Mark each refinement of the actual residue partition of the point list."""
    cuts=[]
    old=1
    for j in range(b):
        new=len({y%p**(j+1) for y in orig})
        if new>old:
            cuts.extend(range(j,min(j+a,b)))
        old=new
    keep=sorted(set(cuts))
    values=[sum((y//p**j%p)*p**i for i,j in enumerate(keep)) for y in orig]
    assert len(set(values))==len(set(orig)) and len(keep)<=a*(len(set(orig))-1)
    return p**len(keep),values


def check(factors,points):
    z=n=1
    for p,a,b in factors:
        z*=p**a
        n*=p**b
    compressed_y=[0]*len(points)
    new_n=1
    for p,a,b in factors:
        q,res=compress_column(p,a,b,[y%p**b for _,y in points])
        if q>1:
            for i,y in enumerate(res):
                compressed_y[i]+=new_n*((y-compressed_y[i])*pow(new_n,-1,q)%q)
            new_n*=q
    after=[(x,y) for (x,_),y in zip(points,compressed_y)]
    assert len(set(points))==len(set(after))
    count=0
    for i,j,k in combinations(range(len(points)),3):
        assert collinear(z,n,points[i],points[j],points[k])==collinear(
            z,new_n,after[i],after[j],after[k])
        count+=1
    return count


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    count=0
    # Verify the lattice-index characterization against direct cyclic subgroup
    # generation for every triple containing the origin, including nonprimitive pairs.
    for z,n in ((2,8),(4,8),(6,12),(12,18)):
        group=list(product(range(z),range(n)))
        oracle=set()
        for u,v in group:
            multiples={(i*u%z,i*v%n) for i in range(lcm(z,n))}
            oracle.update(combinations(sorted(multiples),2))
        for Q,R in combinations(group,2):
            assert collinear(z,n,(0,0),Q,R)==((Q,R) in oracle)
            count+=1
    print(count,"lattice-index tests agreed with enumerated projected lines")

    rng=Random(112730)
    checks=0
    for factors in (((2,1,8),(3,1,5)),((2,3,23),(3,1,12)),((2,3,1),(5,1,19)),
                    ((3,2,0),(5,2,12)),((2,2,18),(3,1,12),(5,1,7))):
        z=n=1
        for p,a,b in factors:
            z*=p**a; n*=p**b
        for trial in range(300):
            # Combine shared low digits, multiple split levels, ties within one
            # prime component, arbitrary translated lists, and duplicate points.
            values=[0]*9
            q=1
            for p,a,b in factors:
                h=p**b
                if h==1:
                    continue
                levels=rng.sample(range(b),min(3,b))
                translation=rng.randrange(h)
                ys=[(translation+sum(p**j*rng.randrange(p) for j in levels))%h for _ in values]
                ys[-1]=ys[0]
                for i,y in enumerate(ys):
                    values[i]+=q*((y-values[i])*pow(q,-1,h)%h)
                q*=h
            points=[(rng.randrange(z),y) for y in values]
            points+=points[:1]
            checks+=check(factors,points)
    print(checks,"global composite-width collinearity comparisons agreed")


if __name__=="__main__":
    main()
