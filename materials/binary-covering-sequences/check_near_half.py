"""Exhaustively test binary windows by Hamming-distance coverage."""
from functools import lru_cache


def mask_windows(word, period, n):
    return {
        sum(((word >> ((start + j) % period)) & 1) << j for j in range(n))
        for start in range(period)
    }


@lru_cache(maxsize=None)
def ball_masks(n, radius):
    return tuple(x for x in range(1 << n) if x.bit_count() <= radius)


def covers(word, period, n):
    centers = mask_windows(word, period, n)
    r = n // 2 - 1
    if min(x.bit_count() for x in centers) > r:
        return False
    if n - max(x.bit_count() for x in centers) > r:
        return False
    covered = bytearray(1 << n)
    ball = ball_masks(n, r)
    for center in centers:
        for offset in ball:
            covered[center ^ offset] = 1
    return all(covered)


def minimum_formula(n):
    return next(m for m in range(2, n + 3, 2) if n % m)


if __name__ == '__main__':
    for n in range(2, 13, 2):
        formula = minimum_formula(n)
        feasible = []
        for m in range(1, 11):
            exists = any(covers(w, m, n) for w in range(1 << m))
            if exists:
                feasible.append(m)
            if m % 2 == 0:
                assert exists == bool(n % m), (n, m)
        assert min(feasible) == formula
        print(f'n={n:2} minimum={formula} feasible lengths to 10={feasible}')
    for n in range(2,17,2):
        for m in range(2,21,2):
            wave = (1 << (m // 2)) - 1
            assert covers(wave,m,n) == bool(n % m), (n, m)
    assert minimum_formula(120) == 14
    print('Square wave checked for 80 even dimension/length pairs.')
