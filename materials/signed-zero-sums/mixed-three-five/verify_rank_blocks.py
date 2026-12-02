"""Independently verify the finite certificates for both higher-rank counterexamples."""
from itertools import product
import json
from pathlib import Path


def verify_terms(block):
    r,s=block['ternary_rank'],block['quinary_rank']
    seq=block['terms']
    moduli=(3,)*r+(5,)*s
    assert all(len(v)==len(moduli) and all(0<=x<m for x,m in zip(v,moduli)) for v in seq)
    residues=set()
    for binary in product((0,1),repeat=len(seq)):
        a=tuple(sum(b*g[j] for b,g in zip(binary,seq)) % m for j,m in enumerate(moduli))
        assert a not in residues
        residues.add(a)
    assert len(residues)==2**len(seq)
    print(f"C3^{r} x C5^{s}: {len(seq)} terms, {len(residues)} distinct subset sums.")
    return r,s,len(seq)


def check_sum(name,blocks,expected):
    actual=tuple(map(sum,zip(*blocks)))
    assert actual==expected
    r,s,n=actual
    print(f"{name}: C3^{r} x C5^{s}, {n} terms, {2**n} distinct subset sums.")


def main():
    rows=json.loads(Path(__file__).with_name('rank-blocks.json').read_text())
    a,b,c,five=map(verify_terms,rows)
    check_sum("First higher rank",[c,five],(4,5,17))
    check_sum("Second higher rank",[a,b,five],(4,8,23))
    check_sum("Second higher rank, alternative",[c]+[five]*4,(4,8,23))


if __name__=='__main__':
    main()
