"""Independently build and check the cyclic Skolem family for small orders."""
from collections import Counter
from itertools import combinations

def small_pairing(x):
    positions = list(range(1,2*x+1))
    if x % 4 in (2,3):
        positions[-1] += 1
    def visit(unused, d):
        if d == 0:
            return []
        for a in sorted(unused):
            if a + d in unused:
                rest = visit(unused - {a, a+d}, d-1)
                if rest is not None:
                    return [(a,a+d)] + rest
        return None
    pairing = visit(set(positions), x)
    assert pairing is not None
    return pairing

def check(x):
    n, target = 18*x+7, 5*x+3
    y = 2*x+1
    starters=[(0,7*x+3+a,7*x+3+b) for a,b in small_pairing(x)]
    for i in range(y):
        a = x+1+i
        b = x+y+1+(i+x)%y
        starters.append((0,a,a+b))
    def distance(a,b):return min((a-b)%n,(b-a)%n)
    differences = Counter(distance(a,b) for t in starters for a,b in combinations(t,2))
    assert differences == Counter(range(1,n//2+1))
    assert min(n-max(b-a,c-b,n+a-c) for a,b,c in starters)==target
    blocks = {tuple(sorted((s+j)%n for s in t)) for j in range(n) for t in starters}
    pair_counts = Counter(p for b in blocks for p in combinations(b,2))
    assert len(pair_counts)==n*(n-1)//2 and set(pair_counts.values())=={1}
    upper = target+1
    assert -(6*upper-n)*(18*upper-5*n)+204*upper-44*n+13 == -216*x-108
    return n,target

if __name__=="__main__":
    print([check(x) for x in range(13)])
