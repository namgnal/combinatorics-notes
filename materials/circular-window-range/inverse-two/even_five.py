"""Prove sharp even-order five-sum bounds by exact affine breakpoint checks."""


def data(t,c):
    n=10*t+c
    end=3*t+(c==8)
    if c==2:
        low,high=((2,1),(1,2))[t%2]
    else:
        low,high=((2,0),(0,2))[t%2]
    chunks=[[],[],[],[],[],[]]
    for x in range(1,n+1):
        if x<=end:
            zone=0
            selected=x%3==low
        elif n+1-x<=end:
            zone=2
            selected=(n+1-x)%3==high
        else:
            zone=1
            selected=x%2==0
        chunks[zone if selected else 5-zone].append(x)
    for k in (3,4,5):
        chunks[k].reverse()
    starts=[0]
    for chunk in chunks:
        starts.append(starts[-1]+len(chunk))
    path=sum(chunks,[])
    p=[0]*n
    for j,x in enumerate(path):
        p[j*5%n]=x
    assert sorted(p)==list(range(1,n+1))
    return p,starts


def offsets(t,c):
    n=10*t+c
    if c==2:
        h=4*t+1
        return [0,h,2*h,3*h-n,4*h-n]
    h=4*t+3
    return [0,n-h,n-2*h,2*n-3*h,2*n-4*h]


def lines(c,e,r):
    # Parameter s in t=2s+e. The slope of each rank boundary follows from
    # the six consecutive zones, which gain 2,4,2,4,4,4 ranks under s -> s+1.
    slopes=(0,2,6,8,12,16,20)
    rho_slopes=(0,8,16,4,12) if c==2 else (0,12,4,16,8)
    n0=10*e+c
    amax0=(n0-1-r)//5
    _,base_starts=data(e,c)
    rho=offsets(e,c)
    forms={(0,0),(4,amax0+1)}
    for j in range(5):
        extra,rr=divmod(r+j,5)
        # Raw rank a+extra+rho[rr] can enter a second cyclic copy at the end.
        for lap in (0,1):
            for slope,base in zip(slopes,base_starts):
                forms.add((slope+20*lap-rho_slopes[rr],
                           base+n0*lap-rho[rr]-extra))
    return sorted(forms)


def centered(p,i):
    return 2*sum(p[(i+j)%len(p)] for j in range(5))-5*(len(p)+1)


def main():
    for c in (2,8):
        for e in (0,1):
            charts=[lines(c,e,r) for r in range(5)]
            all_forms={f for forms in charts for f in forms}
            max_intercept=max(b for _,b in all_forms)-min(b for _,b in all_forms)
            s0=max_intercept+6
            cases=0
            for s in range(s0+2):
                p,starts=data(2*s+e,c)
                _,base=data(e,c)
                assert starts==[v+d*s for v,d in zip(base,(0,2,6,8,12,16,20))]
                if len(p)<5: # The formal base with c=2,e=0 gives n=2.
                    continue
                assert all(abs(centered(p,i))<=3 for i in range(len(p)))
            left,_=data(2*s0+e,c)
            right,_=data(2*(s0+1)+e,c)
            for r,forms in enumerate(charts):
                for slope,b in forms:
                    for delta in range(-2,3):
                        a=slope*s0+b+delta
                        aa=a+slope
                        if 0<=5*a+r<len(left):
                            assert 0<=5*aa+r<len(right)
                            assert centered(left,5*a+r)==centered(right,5*aa+r)
                            cases+=1
            print(f'c={c}, parity={e}, finite rows through s={s0+1}, '
                  f'{cases} stabilized boundary checks')

if __name__=='__main__':
    main()
