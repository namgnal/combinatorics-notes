"""Decide feasibility by covering a boundary position or charging it to slack."""
import argparse
import time


def visible(y, x, r, c):
    return (y,x) != (r,c) and (y == r or x == c or abs(y-r)==abs(x-c))


def packing(n, target):
    if target < 3:
        raise ValueError("interior reduction requires target >= 3")
    geom = [(r,c) for r in range(n) for c in range(n)]
    depth = lambda r,c: min(r,c,n-1-r,n-1-c)
    border = [(r,c) for r,c in geom if depth(r,c)==0]
    near = [(r,c) for r,c in geom if depth(r,c)==1]
    candidates = [(r,c) for r,c in geom if depth(r,c)>0]
    border_hit = []
    near_hit = []
    at_boundary = [0 for _ in border]
    for j,(r,c) in enumerate(candidates):
        ends = 0
        for i,(y,x) in enumerate(border):
            if visible(y,x,r,c):
                ends |= 1 << i
                at_boundary[i] |= 1 << j
        assert ends.bit_count()==8
        border_hit.append(ends)
        near_hit.append(sum(1<<i for i,(y,x) in enumerate(near) if visible(y,x,r,c)))
    conflict=[]
    for e in border_hit:
        b=0
        while e:
            bit=e & -e
            b |= at_boundary[bit.bit_length()-1]
            e ^= bit
        conflict.append(b)

    calls=0
    def search(left,unseen,need,slack,one,two,three):
        nonlocal calls
        calls+=1
        if need == 0: return []
        if left.bit_count()<need: return None
        best=(left.bit_count()+1,None,None)
        working=unseen
        while working:
            p=working & -working
            coverage=at_boundary[p.bit_length()-1] & left
            working ^= p
            size=coverage.bit_count()
            if size==0:
                if slack==0: return None
                slack-=1
                unseen ^= p
            elif size<best[0]:
                best=(size,p,coverage)
        _,point,cover=best
        if point is None: return None
        while cover:
            b=cover & -cover
            i=b.bit_length()-1
            near_i=near_hit[i]
            if not (near_i & three):
                found=search(left & ~conflict[i], unseen & ~border_hit[i], need-1,slack,
                             one|near_i,two|(one&near_i),three|(two&near_i))
                if found is not None: return [candidates[i]]+found
            cover ^= b
        if slack:
            return search(left & ~at_boundary[point.bit_length()-1], unseen ^ point,
                          need,slack-1,one,two,three)
        return None

    slack=len(border)-8*target
    if slack<0: return None,0
    found=search((1<<len(candidates))-1,(1<<len(border))-1,target,slack,0,0,0)
    return found,calls


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('n',type=int)
    p.add_argument('holes',type=int)
    args=p.parse_args()
    t=time.perf_counter()
    out,calls=packing(args.n,args.holes)
    print(args.n,args.holes,out,calls,round(time.perf_counter()-t,3),flush=True)
