"""Small exact base computation in the F3^2 subset-sum projection bound."""
from itertools import product


def projection_excess(k):
    best=None
    opt=None
    for a in range(k//4+1):
        for b in range(a,(k-a)//3+1):
            for c in range(b,(k-a-b)//2+1):
                d=k-a-b-c
                line_counts=(a,b,c,d)
                coeff=[(-1 if (k-n)%2 else 1)*(1<<n) for n in line_counts]
                total=sum(coeff)
                excess=max(2*total,3*max(coeff)-total)
                if best is None or excess<best:
                    best=excess
                    opt=line_counts
    return best,opt


def direct(k,counts):
    cols=[]
    for v,a in zip(((1,0),(0,1),(1,1),(1,2)),counts):
        cols.extend([v]*a)
    mult=[0]*9
    for b in product((0,1),repeat=k):
        x,y=(sum(t*v[j] for t,v in zip(b,cols))%3 for j in range(2))
        mult[3*x+y]+=1
    return max(mult)


def main():
    base=[projection_excess(n)[0] for n in range(52)]
    assert base[:17]==[8,7,5,10,2,4,8,16,14,28,20,22,8,16,32,64,56]
    assert base[17:25]==[94,80,88,32,64,128,256,224]
    assert all(base[k]==4*base[k-8] for k in range(25,52))
    for k in range(10):
        t,c=projection_excess(k)
        assert 9*direct(k,c)-(1<<k)==t
    print('Verified the 52 base cases; M7=16 and M8=30; T_(k+8)=4 T_k for k≥17.')


if __name__=='__main__':
    main()
