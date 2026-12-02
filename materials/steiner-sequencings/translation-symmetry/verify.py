"""Directly validate finite Steiner orderings and the two arithmetic identities."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path

def check_family(x, offset):
    v = 18*x + offset
    ell = (5*v+19)//18
    p = x+1
    t = Fraction(13*x+(5 if offset==9 else 11),3)
    def weight(d):
        if d<ell:
            return max(d,p)-t
        return max(2*t-d,(t-p)/2)
    assert 0<=p<=t and 3*(ell-1)<v
    assert sum(weight(d) for d in range(1,(v+1)//2))-weight(v//3)==(
        -x if offset==9 else -2*x-2)

def check(path):
    v = int(path.stem.removeprefix('step3-v'))
    ell = (5*v+19)//18
    blocks = []
    for line in path.read_text().splitlines():
        source = tuple(map(int, line.split()))
        assert len(set(source))==3 and all(0<=x<v for x in source)
        orbit = {tuple(sorted((x+j)%v for x in source)) for j in range(0,v,3)}
        blocks.extend(orbit)
    pairs = [edge for block in blocks for edge in combinations(block,2)]
    assert sorted(pairs)==list(combinations(range(v),2))
    window = min(v-max(b-a,c-b,v+a-c) for a,b,c in blocks)
    assert window==ell
    print(f'v={v}, blocks={len(blocks)}, covered pairs={len(pairs)}, optimum={window}')

if __name__=='__main__':
    for x in range(75):
        for offset in (9,15):
            check_family(x,offset)
    for v in (27,33,45,51,63,69):
        check(Path(__file__).parent / f'step3-v{v}.txt')
