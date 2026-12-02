"""Maximum hole sets in a (3n-4)-tuple total dominating set of queens."""
import argparse
import time


def adjacent(a, b):
    r, c = a
    s, t = b
    return a != b and (r == s or c == t or abs(r-s) == abs(c-t))


def valid(n, holes):
    points = [(r,c) for r in range(n) for c in range(n)]
    occupied = set(points) - set(holes)
    return all(sum(adjacent(a,b) for b in occupied) >= 3*n-4 for a in points)


def search(n):
    board = [(r,c) for r in range(n) for c in range(n)]
    def depth(p):
        r,c = p
        return min(r,c,n-1-r,n-1-c)
    def hits(p, ring):
        return sum(1<<i for i,b in enumerate(ring) if adjacent(p,b))
    outer = [p for p in board if depth(p)==0]
    second = [p for p in board if depth(p)==1]
    interior = [p for p in board if depth(p)>0]
    endpoints = [hits(p,outer) for p in interior]
    next_ring = [hits(p,second) for p in interior]
    compatibles = []
    all_cells = (1<<len(interior)) - 1
    for i, ep in enumerate(endpoints):
        compatibles.append(sum(1<<j for j in range(i+1,len(interior))
                               if not ep & endpoints[j]))
    visits=0
    def find(left, need, one, two, three):
        nonlocal visits
        visits+=1
        if need==0: return []
        while left.bit_count()>=need:
            bit=left & -left
            i=bit.bit_length()-1
            left ^= bit
            touched=next_ring[i]
            if touched & three: continue
            tail=find(left & compatibles[i],need-1,
                      one|touched,two|(one&touched),three|(two&touched))
            if tail is not None: return [interior[i]]+tail
        return None
    for target in range((n-1)//2,2,-1):
        witness=find(all_cells,target,0,0,0)
        if witness is not None:
            if not valid(n,witness): raise ValueError(witness)
            return target,witness,visits
    # A border hole restricts all sets to size <=2, as proved in the report.
    for i,a in enumerate(board):
        for b in board[i+1:]:
            if valid(n,[a,b]): return 2,[a,b],visits
    for a in board:
        if valid(n,[a]): return 1,[a],visits
    return 0,[],visits


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('lower',type=int)
    parser.add_argument('upper',type=int)
    args=parser.parse_args()
    for n in range(args.lower,args.upper+1):
        start=time.perf_counter()
        k,w,visits=search(n)
        print(n,k,n*n-k,visits,round(time.perf_counter()-start,3),w,flush=True)
