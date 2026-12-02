"""An independent infinite-parameter certificate for the three-region even seed."""

from audit_base5 import Affine


def mod_smallest(r):
    return r or 3


def selected_rank(j, residue):
    return 3*j + mod_smallest(residue)


def missing_rank(j, residue):
    choices = [x for x in (1,2,3) if x%3 != residue]
    assert j.u%2 == j.v%2 == 0
    return 3*(j//2) + choices[j.c%2]


def label(j, n, t, cap):
    ell = 3*t + int(cap == 8)
    if cap == 2:
        lres, rres = (2,1) if t.c%2 == 0 else (1,2)
    else:
        lres, rres = (2,0) if t.c%2 == 0 else (0,2)
    ls = (ell+3-mod_smallest(lres))//3
    rs = (ell+3-mod_smallest(rres))//3
    ms = (n-ell)//2 - ell//2
    ru = ell-rs
    mu = n-2*ell-ms
    lu = ell-ls
    if (j-ls).negative():
        return selected_rank(j,lres)
    j = j-ls
    if (j-ms).negative():
        return 2*(ell//2+1+j)
    j = j-ms
    if (j-rs).negative():
        return n+1-selected_rank(rs-1-j,rres)
    j = j-rs
    if (j-ru).negative():
        return n+1-missing_rank(j,rres)
    j = j-ru
    if (j-mu).negative():
        # Odd integers at most n-ell, largest first.
        return 2*((n-ell+1)//2-1-j)+1
    j = j-mu
    assert (j-lu).negative()
    return missing_rank(lu-1-j,lres)


def split():
    return [(i,0) for i in range(12)] + [(i,12) for i in range(12,24)]


def check():
    count=0
    for am,da in split():
        for bm,db in split():
            a,b = Affine(am,da),Affine(bm,0,db)
            t = a+b
            for cap in (2,8):
                n = 10*t+cap
                if n.c < 5:
                    continue
                q = 2*t+int(cap == 8)
                h = 2*q+1
                sign = 1 if cap == 2 else -1
                choices=[(a,5),(t+a,2 if (cap == 2 and b.c == 0) else 5)]
                if cap == 2 and t.c == 0:
                    choices = [(a,2)]
                if cap == 8 and b.c == 0:
                    choices.append((2*t+1,3))
                for row,limit in choices:
                    if (q-row) == Affine(0): limit = 2 if cap == 2 else 3
                    for r in range(limit):
                        entries=[]
                        for d in range(r,r+5):
                            rank = row+sign*d*h
                            while rank.negative(): rank += n
                            while not (rank-n).negative(): rank -= n
                            entries.append(label(rank,n,t,cap))
                        twice=2*sum(entries)-5*(n+1)
                        assert twice.u == twice.v == 0
                        assert -3 <= twice.c <= 3, (t,cap,row,r,twice)
                        count+=1
    print(count,'affine window classes verified over all even orders.')

if __name__ == '__main__':
    check()
