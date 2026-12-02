"""Exact finite arithmetic certificate for both order parities of the k=5 subfamilies."""
def up(j):
    return 5*(j//2)+(2,5)[j%2]

def down(j):
    return 5*(j//3)+(1,3,4)[j%3]

def row(q,c,a):
    if c==2:
        return (up(a),down(3*q-a),down(q-1-a),up(q+1+a),down(2*q-1-a))
    return (up(a),down(2*q-a),up(q+1+a),down(q-1-a),down(3*q-a))

def tail(q,c):
    if c==2:return (up(q), down(2*q))
    return (up(q), down(q), down(3*q+1))

def perm(q,c):
    return sum((list(row(q,c,a)) for a in range(q)),[]) + list(tail(q,c))

def centered(q,c,word):
    return sum(word)*2-5*(5*q+c+1)

def interior(q,c,a,j):
    word=row(q,c,a)+row(q,c,a+1)
    return centered(q,c,word[j:j+5])

def boundary(q,c):
    suffix=row(q,c,q-1)+tail(q,c)
    word=suffix+row(q,c,0)
    return [centered(q,c,word[i:i+5]) for i in range(len(suffix))]

for c in (2,3):
    for q in range(1,14):
        limit=4 if (5*q+c)%2 else 5
        for a in range(6):
            for j in range(5):
                x=interior(q,c,a,j)
                assert x==interior(q+6,c,a,j)==interior(q,c,a+6,j)
                assert abs(x)<=limit
        b=boundary(q,c)
        assert b==boundary(q+6,c) and max(map(abs,b))<=limit
    for q in range(1,301):
        limit=4 if (5*q+c)%2 else 5
        x=perm(q,c)
        n=len(x)
        assert sorted(x)==list(range(1,n+1))
        step=[x[j*5%n] for j in range(n)]
        upvals=[v for v in range(1,n+1) if v%5 in (0,2)]
        assert step==upvals+[v for v in range(n,0,-1) if v%5 not in (0,2)]
        doubled=x+x
        vals={centered(q,c,doubled[j:j+5]) for j in range(n)}
        assert min(vals)>=-limit and max(vals)<=limit
    print(f'n=5q+{c}, both parities: period-six formulas and direct permutations passed')
