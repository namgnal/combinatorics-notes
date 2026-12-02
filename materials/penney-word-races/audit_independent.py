"""Independent automata audit and exact conditional boundary counting."""
from fractions import Fraction
from itertools import product

A, B = "00011", "00101"


def middles(k):
    return (format(i, f'0{k}b') for i in range(2**k))


def pairs(n):
    for a in middles(n-10):
        for b in middles(n-10):
            if a.count('1') != b.count('1'):
                continue
            v, w = A+a+B, B+b+A
            good=True
            for left,right in product((v,w),repeat=2):
                actual={k for k in range(1,n) if left[n-k:]+right[k:]==right}
                good &= actual == ({5} if left!=right else set())
            if good:
                yield v,w


def advance(prefix, block, patterns):
    """Search all new endpoints directly, returning first hit and its time."""
    full = prefix + block
    for end in range(len(prefix)+1,len(full)+1):
        for pat in patterns:
            if full[:end].endswith(pat):
                return pat,end-len(prefix)
    return None


def check_automaton(n):
    count=tests=0
    for v,w in pairs(n):
        count+=1
        pref={z[:i] for z in (v,w) for i in range(n)}
        for a,b in [(v,w),(w,v)]:
            small=a[:-5]
            forbidden=b[:-5]
            for state in pref:
                first=advance(state,a,(v,w))
                before=advance(state,small,(v,w))
                blocked=state.endswith(forbidden)
                assert (first!=(a,n)) == blocked and (before is not None) == blocked
                assert not blocked or (first==(b,5) and before==(b,5))
                tests+=1
        assert w not in v+v
    return count,tests


def exact_boundary(t):
    # Node indices [0,4t) represent the four independent endpoint strings.
    # The remaining two distinguished nodes are forced to zero and one.
    size=4*t
    def find(parent,j):
        while parent[j]!=j: j=parent[j]
        return j

    def join(parent,i,j):
        a,b=find(parent,i),find(parent,j)
        if a==b:return 0
        if a>b:a,b=b,a
        parent[a]=b
        return 1

    base=list(range(size+2))
    for part,marker in enumerate((A,B,B,A)):
        start=part*t+(t-5 if part>=2 else 0)
        for j,bit in enumerate(marker):
            join(base,start+j,size+int(bit))
    free=size-20
    def event(k,source,target):
        return [(source*t+t-k+i,target*t+i) for i in range(k)]

    def apply(parent,eq):
        joined=0
        for a,b in eq:
            joined+=join(parent,a,b)
        return -1 if find(parent,size)==find(parent,size+1) else joined
    eqs=[]
    for k in range(1,t+1):
        for source in (2,3):
            for target in (0,1):
                eq=event(k,source,target)
                rank=apply(base.copy(),eq)
                if k<10:
                    assert rank==(0 if k==5 and target==3-source else -1)
                else:
                    assert rank==k
                    eqs.append(eq)

    def inc_exc(j,parent,remaining):
        if j==len(eqs):return 1<<remaining
        total=inc_exc(j+1,parent,remaining)
        other=parent.copy()
        r=apply(other,eqs[j])
        if r>=0:total-=inc_exc(j+1,other,remaining-r)
        return total
    return Fraction(inc_exc(0,base,free),1<<free)


if __name__=='__main__':
    for n in range(11,16):
        count,tests=check_automaton(n)
        print(f'n={n} pairs={count} complete state-direction tests={tests}')
    p=exact_boundary(13)
    print('No extra boundary overlap through length 13, given markers:',p)
    print('Rigorous interval for conditional limit:',p-Fraction(4,2**13),p)
