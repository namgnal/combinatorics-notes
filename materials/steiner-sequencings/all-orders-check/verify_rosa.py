"""Independent exact-cover construction and direct cyclic-design checks of all residue cases."""
from collections import Counter
from itertools import combinations
from pathlib import Path

GAP4_PAIRS = {1: (2, 3), 3: (1, 4)}
TAIL_PREFIX = {2: (4, 6), 4: (8, 12), 5: (2, 7), 6: (5, 11), 7: (3, 10), 8: (1, 9)}
GAP10_PAIRS = {1: (9, 10), 2: (2, 4), 3: (5, 8), 4: (3, 7), 5: (1, 6)}


def langford(order, defect):
    regular = order % 4 in ((0, 1) if defect % 2 else (0, 3))
    slots = set(range(1, 2*order + (1 if regular else 2)))
    if not regular:
        slots.remove(2*order)
    labels = list(range(defect, defect+order))
    options = []
    by_constraint = {}
    for d in labels:
        for p in sorted(slots):
            if p+d not in slots:
                continue
            row = (p, p+d, -d)
            idx = len(options)
            options.append(row)
            for x in row:
                by_constraint.setdefault(x, set()).add(idx)

    def cover(remaining, active_options):
        if not remaining:
            return []
        choices = min((active_options & by_constraint[x] for x in remaining), key=len)
        for i in sorted(choices):
            row = options[i]
            blocked = set().union(*(by_constraint[x] for x in row))
            trail = cover(remaining - set(row), active_options - blocked)
            if trail is not None:
                return [row] + trail
        return None

    if order == 2*defect-1:
        # Explicit extremal Langford permutation with all closers in the second half.
        pairs = [(order-i, order+1+((i+defect-1) % order)) for i in range(order)]
    else:
        solved = cover(slots | {-j for j in labels}, set(range(len(options))))
        if solved is None:
            raise ValueError((order, defect, regular))
        pairs = [(p, q) for p, q, unused in solved]
    assert {q-p for p, q in pairs} == set(labels)
    assert {x for pair in pairs for x in pair} == slots
    return pairs, not regular


def test_case(class_mod6, h, e, new, short_tail=None):
    rosa = class_mod6 == 3
    d = 3*h+e+(not rosa)
    v = 6*d+class_mod6
    y = 2*h+(not rosa)
    gap = {} if e == 0 else {1: (1, 2)} if e == 2 else GAP4_PAIRS if new else GAP10_PAIRS
    pairs = []
    if rosa:
        for j in range(h):
            pairs.append((1+j, y+e+h-j))
            pairs.append((1+h+j, y+e+2*h+1-j))
    else:
        for j in range(y):
            pairs.append((y-j, y+e+1+((j+h)%y)))
    pairs.extend((p+y, q+y) for p, q in gap.values())
    offset = 2*y+e+rosa
    if short_tail is not None:
        tail, hooked = short_tail
        expected = set(range(2,h+5)) - {3}
        assert len(tail) == h+2 and {q-p for p,q in tail} == expected
    elif e==4:
        pairs.extend((offset+p, offset+q) for p,q in TAIL_PREFIX.values())
        offset += 12
        order, defect = h-4, 9
    else:
        order, defect = h+e//2,e//2+1
    if short_tail is None:
        tail, hooked = langford(order, defect)
    pairs.extend((offset+p, offset+q) for p,q in tail)
    min_span = check_development(v, pairs, hooked)
    g = {0:1,2:2,4:3,10:4}[e]
    assert min_span == d+y+g
    print(v, 'hooked' if hooked else 'ordinary', min_span, flush=True)


def check_development(v, pairs, hooked):
    d, residue = divmod(v, 6)
    assert residue in (1, 3)
    rosa = residue == 3
    assert len(pairs) == d and sorted(q-p for p,q in pairs) == list(range(1,d+1))
    end = 2*d+rosa
    positions = set(range(1,end+1))
    if rosa:
        positions.remove(d+1)
    if hooked:
        positions.remove(end)
        positions.add(end+1)
    assert sorted(x for pq in pairs for x in pq) == sorted(positions)

    starters = [(0,d+p,d+q) for p,q in pairs]
    all_dist = Counter()
    for tri in starters:
        for a,b in combinations(tri,2):
            all_dist[min((a-b)%v,(b-a)%v)] += 1
    expected = set(range(1,v//2+1))
    if rosa:
        expected.remove(v//3)
    assert all_dist == Counter({x:1 for x in expected})
    blocks = {tuple(sorted((t+a)%v for a in tri)) for tri in starters for t in range(v)}
    if rosa:
        blocks.update((t, t+v//3,t+2*(v//3)) for t in range(v//3))
    # Check every pair exactly once using the unordered-pair index a*v+b.
    pair_counts = Counter(a*v+b for tri in blocks for a,b in combinations(tri,2))
    assert len(pair_counts) == v*(v-1)//2 and all(t == 1 for t in pair_counts.values())
    min_span = min(v-max(b-a,c-b,v+a-c) for a,b,c in blocks)
    return min_span


def short_certificates():
    text = Path(__file__).with_name("small_tails.txt").read_text()
    seen = set()
    for line in text.splitlines():
        h, hook, *words = line.split()
        h = int(h)
        if h < 2:
            continue
        pairs = [tuple(map(int, item.split(','))) for item in words]
        for mod in (1, 3):
            test_case(mod, h, 4, True, (pairs, bool(int(hook))))
        seen.add(h)
    assert seen == set(range(2,21))
    for h in (0,1):
        for mod in (1,3):
            # The m=1,2 hooked Langford sequences of defect 2.
            test_case(mod,h,2,False)
    special = {
        13:(True, [(1,2),(3,5)]),
        27:(False,[(8,9),(1,3),(4,7),(2,6)]),
        31:(False,[(9,10),(2,4),(5,8),(3,7),(1,6)]),
        45:(False,[(13,14),(3,5),(12,15),(7,11),(1,6),(4,10),(2,9)]),
        49:(False,[(14,15),(4,6),(13,16),(8,12),(2,7),(5,11),(3,10),(1,9)]),
    }
    for v,(hook,pairs) in special.items():
        width = check_development(v,pairs,hook)
        assert width >= (5*v+8)//18
        print('special',v,width)
    # d=1 or 0 and e=0 in the other rows give v=7,3, respectively.
    assert check_development(7,[(1,2)],False) == 3
    assert check_development(3,[],False) == 2
    # For v=9 use AG(2,3), whose every cyclic ordering is at least 2-good.
    blocks = set()
    for x in range(3):
        for y in range(3):
            for a,b in ((1,0),(0,1),(1,1),(1,2)):
                blocks.add(tuple(sorted(3*((x+t*a)%3)+(y+t*b)%3 for t in range(3))))
    pairs9 = Counter(p for tri in blocks for p in combinations(tri,2))
    assert len(pairs9)==36 and all(c==1 for c in pairs9.values())
    print('special orders 3, 7, 9 checked')


if __name__ == '__main__':
    # Four consecutive h sample every tail order modulo four for each defect.
    for e, start in ((0,2), (2,2), (10,6), (4,21)):
        for h in range(start,start+4):
            for mod in (1,3):
                test_case(mod,h,e,True if e==4 else False)
    short_certificates()
