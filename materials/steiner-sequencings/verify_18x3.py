"""Develop the cyclic triples and check the exact upper bound for orders 18x+3."""

from collections import Counter
from itertools import combinations


def successor(x):
    low, high = 0, x-1
    path = []
    while low <= high:
        path.append(low)
        if low < high:
            path.append(high)
        low += 1
        high -= 1
    cycle = path + [i+x for i in reversed(path)]
    return dict(zip(cycle, cycle[1:] + cycle[:1]))


def middle(x):
    return [(0, x+1+i, 6*x+1+i-j) for i,j in successor(x).items()]


def small_skolem(x):
    points = set(range(1, 2*x+1))
    if x % 4 in (2, 3):
        points.remove(2*x)
        points.add(2*x+1)

    def pair(unused, d):
        if d == 0:
            return []
        for a in sorted(unused):
            b = a+d
            if b in unused:
                tail = pair(unused-{a,b}, d-1)
                if tail is not None:
                    return [(a,b)] + tail
        return None

    result = pair(points, x)
    assert result is not None
    return result


def distance(a,b,n):
    return min((a-b)%n,(b-a)%n)


def span(block,n):
    a,b,c = sorted(block)
    return n - max(b-a,c-b,n+a-c)


def weights(x):
    return [0] + [
        3*max(d,x)-(13*x+4) if d <= 5*x+1 else max(26*x+8-3*d,5*x+2)
        for d in range(1,9*x+2)
    ]


def check_development(x):
    n = 18*x+3
    hole, target = n//3, 5*x+1
    ordinary = middle(x) + [(0,7*x+1+a,7*x+1+b) for a,b in small_skolem(x)]
    differences = Counter(distance(a,b,n) for t in ordinary for a,b in combinations(t,2))
    expected = set(range(1,n//2+1)) - {hole}
    assert differences == Counter(expected)
    starters = ordinary + [(0,hole,2*hole)]
    blocks = {tuple(sorted((i+j)%n for j in block)) for block in starters for i in range(n)}
    pair_counts = Counter(pair for block in blocks for pair in combinations(block,2))
    assert len(blocks) == n*(n-1)//6
    assert len(pair_counts) == n*(n-1)//2 and set(pair_counts.values()) == {1}
    assert min(span(block,n) for block in blocks) == target
    weight = weights(x)
    for a,b in combinations(range(1,n),2):
        triple = (0,a,b)
        if span(triple,n) >= target+1:
            assert sum(weight[distance(u,v,n)] for u,v in combinations(triple,2)) >= 0
    return n, target


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact checks")
    for x in range(1,513):
        sigma = successor(x)
        allowed = set(range(2*x))
        assert set(sigma) == set(sigma.values()) == allowed
        assert {i-j for i,j in sigma.items()} == set(range(-x,x+1))-{0}
        assert sum(weights(x)) == -x-1
    verified = [check_development(x) for x in range(1,13)]
    print("Order, exact cyclic goodness:", verified)
    print("Successor differences and total edge weights verified at all 1 <= x <= 512.")


if __name__=="__main__":
    main()
