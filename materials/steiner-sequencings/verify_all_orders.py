"""Construct cyclic Steiner systems and directly check each unordered vertex pair."""
from collections import Counter
from functools import lru_cache
from itertools import combinations


GAP = {
    0: (),
    2: ((1, 2),),
    10: ((1, 4), (2, 6), (3, 8), (5, 7), (9, 10)),
}


@lru_cache(maxsize=None)
def tail_pairs(m, defect):
    """Return shifted-ready Langford pairs and the hook flag, using exact cover."""
    ordinary = (0, 1) if defect % 2 else (0, 3)
    hooked = m % 4 not in ordinary
    assert m >= 2 * defect - 1
    slots = set(range(1, 2 * m + 1))
    if hooked:
        slots.remove(2 * m)
        slots.add(2 * m + 1)
    labels = set(range(defect, defect + m))

    def search(free, unused):
        if not unused:
            return ()
        options = {("label", k): [] for k in sorted(unused)}
        options.update({("slot", p): [] for p in sorted(free)})
        for k in sorted(unused):
            for p in sorted(free):
                q = p + k
                if q in free:
                    entry = (p, q, k)
                    options["label", k].append(entry)
                    options["slot", p].append(entry)
                    options["slot", q].append(entry)
        for p, q, k in min(options.values(), key=len):
            rest = search(free - {p, q}, unused - {k})
            if rest is not None:
                return ((p, q),) + rest
        return None

    result = search(slots, labels)
    assert result is not None
    return result, hooked


def build(v, improved=False):
    """Return the regular starters, the hook flag, and the expected minimum width."""
    d, residue = divmod(v, 6)
    assert residue in (1, 3)
    odd_core = int(residue == 1)
    gaps = dict(GAP)
    if improved:
        gaps.pop(10)
        gaps[4] = ((1, 4), (2, 3))
    e = next(e for e in gaps if (d - odd_core - e) % 3 == 0)
    h = (d - e - odd_core) // 3
    y = 2 * h + odd_core
    assert h >= e // 2 + 1
    if odd_core:
        offsets = [(i + h) % y for i in range(y)]
    else:
        offsets = [i + h + 1 if i < h else i - h for i in range(y)]
    core = [(y - i, y + e + 1 + offset) for i, offset in enumerate(offsets)]
    center = [(y + p, y + q) for p, q in gaps[e]]
    tail_start = 2 * y + e + int(residue == 3)
    fixed = ()
    if e == 4:
        fixed = ((1, 9), (3, 10), (5, 11), (2, 7), (8, 12), (4, 6))
        tail, hooked = tail_pairs(h - 4, 9)
    else:
        tail, hooked = tail_pairs(h + e // 2, e // 2 + 1)
    tail = fixed + tuple((len(fixed) * 2 + p, len(fixed) * 2 + q) for p, q in tail)
    positions = core + center + [(tail_start + p, tail_start + q) for p, q in tail]

    expected_slots = set(range(1, 2 * d + 1 + int(residue == 3)))
    if residue == 3:
        expected_slots.remove(d + 1)
    if hooked:
        end = max(expected_slots)
        expected_slots.remove(end)
        expected_slots.add(end + 1)
    assert sorted(pos for pair in positions for pos in pair) == sorted(expected_slots)
    assert sorted(q - p for p, q in positions) == list(range(1, d + 1))
    critical_slot = {0: 1, 2: 2, 4: 3, 10: 4}[e]
    return [(0, d + p, d + q) for p, q in positions], hooked, d + y + critical_slot


def check(v, improved=False):
    starters, hooked, expected = build(v, improved)
    regular_dists = Counter(min(b - a, v - b + a)
                            for block in starters for a, b in combinations(block, 2))
    missing = {v // 3} if v % 6 == 3 else set()
    assert regular_dists == Counter(set(range(1, (v + 1) // 2)) - missing)
    orbits = [(block, v) for block in starters]
    if missing:
        jump = v // 3
        orbits.append(((0, jump, 2 * jump), jump))
    covered = bytearray(v * v)
    blocks = 0
    min_width = v
    for block, length in orbits:
        for shift in range(length):
            a, b, c = sorted((x + shift) % v for x in block)
            min_width = min(min_width, v - max(b - a, c - b, v + a - c))
            for p, q in ((a, b), (a, c), (b, c)):
                key = v * p + q
                assert p < q and not covered[key], (v, block, shift, p, q)
                covered[key] = 1
            blocks += 1
    assert sum(covered) == v * (v - 1) // 2 and blocks == v * (v - 1) // 6
    assert min_width == expected
    return hooked, blocks, min_width, (5 * v + 19) // 18 - min_width


if __name__ == "__main__":
    for residue in (1, 3):
        for e in GAP:
            for h in (6, 7, 8, 9):
                d = 3 * h + e + int(residue == 1)
                v = 6 * d + residue
                hooked, count, lower, gap = check(v)
                print(f"v={v} e={e:2} h={h} hooked={int(hooked)} "
                      f"blocks={count} min_width={lower} gap_to_upper={gap}")
    for residue in (1, 3):
        for h in (21, 22, 23, 24):
            d = 3 * h + 4 + int(residue == 1)
            v = 6 * d + residue
            hooked, count, lower, gap = check(v, improved=True)
            print(f"v={v} e= 4 h={h} hooked={int(hooked)} "
                  f"blocks={count} min_width={lower} gap_to_upper={gap}")
