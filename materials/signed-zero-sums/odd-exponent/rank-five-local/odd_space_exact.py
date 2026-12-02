"""Enumerate six-column rank-three configurations and verify local obstructions."""

from argparse import ArgumentParser
from fractions import Fraction
from math import comb
from itertools import combinations, permutations, product
import json
from pathlib import Path

N = 7**3
VECTORS = [tuple(t // 7**i % 7 for i in range(3)) for t in range(N)]


def encode(coords):
    x, y, z = coords
    return x % 7 + 7*(y % 7) + 49*(z % 7)


NEG = [encode(-v for v in x) for x in VECTORS]
SIGN = [min(i, r) for i, r in enumerate(NEG)]
REPS = [i for i in range(1, N) if SIGN[i] == i]
ADD = [[encode(a+b for a,b in zip(x,y)) for y in VECTORS] for x in VECTORS]
SCALE = [[encode(s*a for a in x) for x in VECTORS] for s in range(7)]
DOT = [[sum(a*b for a,b in zip(x,y)) % 7 for y in VECTORS] for x in VECTORS]


def determinant(i,j,k):
    a,b,c=VECTORS[i]
    d,e,f=VECTORS[j]
    g,h,l=VECTORS[k]
    return (a*(e*l-f*h)+b*(f*g-d*l)+c*(d*h-e*g))%7


def canonical_images(block):
    """Every signed, unordered realization having e1,e2,e3 as columns."""
    images=set()
    for u,v,w in permutations(block,3):
        det=determinant(u,v,w)
        if det==0:
            continue
        d=pow(det,-1,7)
        inverse=[(d*determinant(g,v,w)%7, d*determinant(u,g,w)%7, d*determinant(u,v,g)%7)
                 for g in block]
        for s,t in product((1,-1),repeat=2):
            images.add(tuple(sorted(SIGN[encode((x,s*y,t*z))] for x,y,z in inverse)))
    return images


def signed_sums(block):
    sums={0}
    for g in block:
        sums |= {ADD[a][h] for a in sums for h in (g,NEG[g])}
    return sums


def can_extend(block,z):
    if any(z in (SCALE[s][g] for s in range(1,7)) for g in block):
        return False
    if NEG[z] in signed_sums(block):
        return False
    for a,b in combinations(block,2):
        if determinant(a,b,z)!=0:
            continue
        triple=(a,b,z)
        for i in range(3):
            u,v,w=triple[i],triple[(i+1)%3],triple[(i+2)%3]
            if any(SIGN[SCALE[2][ADD[v][h]]]==u for h in (w,NEG[w])):
                return False
        if any(determinant(a,b,t)==0 for t in block if t not in (a,b)):
            return False
    return True


def group_classes():
    classes=[(1,7,49)]
    for size in (4,5,6):
        seen=set()
        found=[]
        for block in classes:
            for z in REPS:
                candidate=tuple(sorted((*block,z)))
                if candidate in seen:
                    continue
                if not can_extend(block,z):
                    continue
                orbit=canonical_images(candidate)
                assert candidate in orbit
                seen.update(orbit)
                found.append(min(orbit))
        print(f"{size} columns: {len(found)} classes")
        classes=found
    return classes


def check_polynomial(terms, delta):
    scale=10**9
    rough=[623489801,-222520934,-900968868]
    def minimal(x):
        return 8*x**3+4*x**2-4*x-1
    for a in rough:
        assert minimal(Fraction(a,scale))*minimal(Fraction(a+1,scale))<0
    bounds=[scale,*rough,*reversed(rough)]
    assert all(x in delta and NEG[x] in delta and x!=0 for x,_ in terms)
    assert len({SIGN[x] for x,_ in terms})==len(terms)
    for chi in range(N):
        lo=10**6*scale
        for x,w in terms:
            j=DOT[x][chi]
            lo+=2*w*(bounds[j]+int(j!=0 and w<0))
        assert lo>0
    p0=1+Fraction(2*sum(w for _,w in terms),10**6)
    assert p0*Fraction(2109,1000)**7>7**5


def check_lp_moments():
    path = Path(__file__).resolve().parent.parent / "rank-five-lp" / "cuts-feasible.txt"
    lines = path.read_text().splitlines()
    denominator = int(lines[0])
    # Indices are ordered by the least cyclic rotation of each Lee composition.
    types = sorted({
        min((a,b,c), (b,c,a), (c,a,b))
        for a,b,c in product(range(14), repeat=3) if a+b+c <= 13
    })
    assert len(types) == 190 and denominator > 0
    words = [0] * len(types)
    for line in lines[1:]:
        index, numerator = map(int, line.split())
        assert 0 <= index < len(types) and words[index] == 0 and numerator > 0
        words[index] = numerator
    assert words[0] == denominator and sum(words) == 7**8 * denominator
    assert words[types.index((0,1,2))] == 0
    caps = (0,1,3,5,9,13)
    for size in range(14):
        supported = sum(
            multiplicity * comb(13-sum(t), size-sum(t))
            for multiplicity,t in zip(words,types) if sum(t) <= size
        )
        mean = Fraction(supported, denominator * comb(13, size))
        min_rank = next(r for r, cap in enumerate(caps) if cap >= size)
        max_rank = min(size, 5)
        assert 7**(size-max_rank) <= mean <= 7**(size-min_rank)
        if size == 6:
            print(f"LP six-coordinate shortening mean: {mean} (required interval [7,49]).")
    print("The LP target distribution satisfies all 14 strengthened moment bounds.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check-lp", action="store_true", help="check the adjacent LP distribution")
    args = parser.parse_args()
    # Projection along a nonzero linear form to C7. When all missing differences
    # avoid three consecutive residues -1,0,1, two whole affine planes may be used.
    rows=json.loads(Path(__file__).with_name('odd_flat3_sizesix.json').read_text())
    certificates={tuple(row['columns']):row['terms'] for row in rows}
    used=set()
    for block in group_classes():
        delta=signed_sums(block)
        holes=set(range(N))-delta
        if any(all(DOT[h][u] not in (0,1,6) for h in holes) for u in REPS):
            continue
        check_polynomial(certificates[block],delta)
        used.add(block)
    assert used==set(certificates)
    assert 98*Fraction(2109,1000)**7>7**5
    print(f"All size-six classes excluded; {len(used)} used explicit Fourier polynomials.")
    if args.check_lp:
        check_lp_moments()


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact certificate checks")
    main()
