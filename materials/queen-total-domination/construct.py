"""Construct linearly many holes and check all occupied-neighbor inequalities."""
import argparse
from collections import Counter


def nonattacking_columns(m):
    """Return the column of each queen, zero based, for m >= 4."""
    if m < 4:
        raise ValueError("construction requires at least four rows")
    evens = list(range(2, m+1, 2))
    odds = list(range(1, m+1, 2))
    if m % 6 == 2:
        odds = [3, 1] + odds[3:] + [5]
    elif m % 6 == 3:
        evens = evens[1:] + evens[:1]
        odds = odds[2:] + odds[:2]
    columns = [v-1 for v in evens + odds]
    assert len(set(columns)) == m
    assert len({i-c for i,c in enumerate(columns)}) == m
    assert len({i+c for i,c in enumerate(columns)}) == m
    return columns


def construct(n):
    if n < 16:
        raise ValueError("bound is stated for n >= 16")
    candidates = [[x for x in range(2, n-2) if x % 3 == t]
                  for t in (1,2) if t != (n-1) % 3]
    indices = max(candidates, key=len)
    positions = [(indices[r],indices[c])
                 for r,c in enumerate(nonattacking_columns(len(indices)))]
    assert len(positions) >= (n-4)//3
    return positions


def check(n, positions):
    """Direct line counts; obtains all occupancies without using the mod-3 lemma."""
    holes = set(positions)
    rows, cols, diag, anti = (Counter() for _ in range(4))
    for r,c in holes:
        rows[r] += 1
        cols[c] += 1
        diag[r-c] += 1
        anti[r+c] += 1
    for r in range(n):
        for c in range(n):
            missing = rows[r] + cols[c] + diag[r-c] + anti[r+c] - 4*((r,c) in holes)
            degree = (2*(n-1) + min(r,c) + min(n-1-r,c)
                      + min(r,n-1-c) + min(n-1-r,n-1-c))
            if degree - missing < 3*n - 4:
                raise ValueError((n,r,c,missing,degree))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('lo', type=int)
    parser.add_argument('hi', type=int)
    args = parser.parse_args()
    for n in range(args.lo, args.hi+1):
        check(n, construct(n))
    print(f"Verified all total-domination constraints for n={args.lo}..{args.hi}.")
