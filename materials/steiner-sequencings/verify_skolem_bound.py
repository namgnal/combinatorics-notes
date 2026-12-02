"""Independently build every developed block and check all unordered pairs."""
from collections import Counter
from fractions import Fraction


def skolem_orders(h):
    if h==1:
        return [(1,2)]
    if h % 3 == 1 and ((h-1)//3) % 4 in (0,1) and h>3:
        u=(h-1)//3
        previous=skolem_orders(u)
        y=2*u+1
        return previous+[(4*u+1-i, 4*u+2+(i+u)%y) for i in range(y)]
    used=[False]*(2*h+1)
    def fill(k):
        if k==0:
            return []
        for a in range(1,2*h-k+1):
            if used[a] or used[a+k]:
                continue
            used[a]=used[a+k]=True
            rest=fill(k-1)
            if rest is not None:
                return [(a,a+k)]+rest
            used[a]=used[a+k]=False
        return None
    pairs=fill(h)
    assert pairs is not None
    return pairs


def check(x):
    v=18*x+7
    lower=5*x+3
    skolem=skolem_orders(x)
    assert sorted(t for e in skolem for t in e)==list(range(1,2*x+1))
    assert sorted(b-a for a,b in skolem)==list(range(1,x+1))
    triples=[(0,7*x+3+a,7*x+3+b) for a,b in skolem]
    y=2*x+1
    for i in range(y):
        a=x+i+1
        b=x+y+1+(i+x)%y
        triples.append((0,a,a+b))

    covered=bytearray(v*v)
    blocks=0
    min_span=v
    for target in triples:
        for shift in range(v):
            a,b,c=sorted((z+shift)%v for z in target)
            gaps=(b-a,c-b,v+a-c)
            assert min(gaps)>0
            min_span=min(min_span,v-max(gaps))
            for r,s in ((a,b),(a,c),(b,c)):
                key=v*r+s
                assert not covered[key], (x,target,r,s)
                covered[key]=1
            blocks+=1
    assert min_span==lower and blocks==v*(v-1)//6 and sum(covered)==v*(v-1)//2
    print(f"x={x}, v={v}, blocks={blocks}, unused pairs=0, minimum covering arc={min_span}")


def weights(v,l):
    m=(v-1)//2
    r=Fraction(l-1)-Fraction(m,3)
    q=Fraction(2*m,3)-l+1
    p=1+q.__floor__()
    z=l+r.__floor__()
    t=Fraction(2*z-p,3)
    return [max(d,p)-t if d<l else max(2*t-d,(t-p)/2) for d in range(1,m+1)]


def check_finite():
    for v in range(13,1000,2):
        if v%6 not in (1,3) or v==15:
            continue
        l=(5*v+19)//18+1
        w=weights(v,l)
        formula=Fraction(-(5*v+19-18*l)*(v+5-6*l),72)
        if v%6==3:
            formula-=Fraction(2,9)
        assert sum(w)==formula<0
        if v<=157:
            for a in range(1,v-1):
                for b in range(1,v-a):
                    c=v-a-b
                    if max(a,b,c)>v-l:
                        continue
                    assert sum(w[min(k,v-k)-1] for k in (a,b,c))>=0
    w=weights(21,7)
    print('v=21, l=7:', [str(x) for x in w], 'sum', sum(w))


if __name__=='__main__':
    for x in (1,4,5,8,9,13,40,121):
        check(x)
    check_finite()
