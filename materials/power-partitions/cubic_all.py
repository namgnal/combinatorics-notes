"""Certify all exceptional pairs for partitions into cubes (m,n at least eight)."""
from check_power_threshold import partitions, powers


def check_errors(h, c, s, threshold):
    def error(t):
        return c*(h[t-s] if t >= s else 0)-h[t]
    assert all(h[t+216] == h[t]+t+126 for t in range(300))
    intervals = ((0, 38), (39, threshold-1), (threshold, threshold+215), (64, 279))
    minima = [min(error(t) for t in range(lo, hi+1)) for lo, hi in intervals]
    expected = [-2, 0, 1, 4] if c == 2 else [-3, 0, 2, 8]
    assert minima == expected
    print(f"c={c}, s={s}, minima={minima}")


if __name__ == "__main__":
    h = partitions((1, 8, 27), 600)
    check_errors(h, 2, 15, 42)
    check_errors(h, 3, 23, 47)
    p = partitions(powers(3, 64), 64)
    totals = [0, 0]
    for m in range(8, 24):
        stop = 27 if m < 16 else 24
        comparisons = {n: p[m]*p[n]-p[m+n] for n in range(m, stop)}
        failures = [n for n, diff in comparisons.items() if diff < 0]
        equalities = [n for n, diff in comparisons.items() if diff == 0]
        totals[0] += len(failures)
        totals[1] += len(equalities)
        print(f"m={m:2}, reversed={failures}, equal={equalities}")
    assert totals == [16, 37]
    print("Unordered pairs are counted once:", totals)
