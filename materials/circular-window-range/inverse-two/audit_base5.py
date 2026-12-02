"""Certify consecutive five-sum bounds for two old/new step-5 orders over all q."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Affine:
    """The exact affine polynomial c + u*x + v*y over all x,y >= 0."""
    c: int
    u: int = 0
    v: int = 0

    def __add__(self, other):
        if isinstance(other, int):
            other = Affine(other)
        return Affine(self.c+other.c, self.u+other.u, self.v+other.v)

    __radd__ = __add__

    def __mul__(self, factor):
        return Affine(self.c*factor, self.u*factor, self.v*factor)

    __rmul__ = __mul__

    def __sub__(self, other):
        return self + other*(-1)

    def __floordiv__(self, divisor):
        assert self.u % divisor == self.v % divisor == 0
        return Affine(self.c//divisor, self.u//divisor, self.v//divisor)

    def negative(self):
        if self.c < 0 and self.u <= 0 and self.v <= 0:
            return True
        if min(self.c,self.u,self.v) >= 0:
            return False
        raise AssertionError(f'Undecidable sign {self}')


def afg(rank, q, c):
    # Ascending by 3, ascending by 2, descending by 2, then the unused low labels.
    d = (c-1)//2
    if (rank-q-1).negative():
        return 1+3*rank
    if (rank-2*q-d-1).negative():
        return 3*q+1+2*(rank-q)
    if (rank-3*q-d-2).negative():
        return 5*q+2-2*(rank-2*q-d-1)
    return 3*q-(3*(rank-3*q-d-2))//2


def residue_order(rank, q, c):
    if (rank-2*q-1).negative():
        return 5*(rank//2) + (2,5)[rank.c%2]
    down = 5*q+c-1-rank
    return 5*(down//3) + (1,3,4)[down.c%3]


def pieces():
    # Partition N into 0,..,11 and the six infinite progressions starting at 12,..,17.
    return [(v,0) for v in range(12)] + [(v,6) for v in range(12,18)]


def check():
    counts = [0,0]
    bag = {}
    for small_a,step_a in pieces():
        for small_b,step_b in pieces():
            a = Affine(small_a, step_a, 0)
            b = Affine(small_b, 0, step_b)
            q = a+b
            if q.c == 0:
                continue
            for c in (2,3):
                n = 5*q+c
                sign = 1 if c == 2 else -1
                h = 2*q+1
                for r in range(c if b.c == 0 else 5):
                    ranks = []
                    for offset in range(r, r+5):
                        rank = a + sign*offset*h
                        while rank.negative():
                            rank += n
                        while not (rank-n).negative():
                            rank -= n
                        ranks.append(rank)
                    for pos,order in enumerate((afg,residue_order)):
                        centered = 2*sum(order(t,q,c) for t in ranks) - 5*(n+1)
                        assert centered.u == centered.v == 0
                        cap = 4 if n.c%2 else 5
                        lower = -cap
                        upper = cap
                        if pos == 0 and n.c%2 == 0:
                            if c == 2: lower = -3
                            else: upper = 3
                        assert lower <= centered.c <= upper, (q,c,a,r,centered)
                        bag.setdefault((order.__name__,c,n.c%2),set()).add(centered.c)
                        counts[pos] += 1
    for key,xs in sorted(bag.items()):
        print(*key, 'twice-centered bounds', min(xs),max(xs))
    print('Affine pieces/windows per order:', *counts)


if __name__ == '__main__':
    check()
