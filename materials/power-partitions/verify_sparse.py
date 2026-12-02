"""Check finite regions of the sparse-set theorem and the cubic obstruction."""


def partitions(limit, parts):
    counts = [1] + [0] * limit
    for part in parts:
        for n in range(part, limit + 1):
            counts[n] += counts[n-part]
    return counts


def check(a, b):
    threshold = 2*a if b >= 4*a-1 else 3*a
    last = max(b, threshold + a - 1)
    # The fourth part can only be used once, and the fifth cannot fit.
    # Taking the fourth equal to 2b maximizes the base-region upper bound.
    p = partitions(2*last, [1, a, b, 2*b])
    for m in range(threshold, last+1):
        for n in range(m, last+1):
            assert p[m]*p[n] > p[m+n], (a, b, m, n)
    assert p[threshold-1]**2 <= p[2*threshold-2]
    return (last-threshold+1)*(last-threshold+2)//2


if __name__ == '__main__':
    cases = [(a,b) for a in range(2,21) for b in range(3*a,9*a+1)]
    pairs = sum(check(a,b) for a,b in cases)
    print(f"Checked {pairs} argument pairs over {len(cases)} finite sparse-set cases.")
    p = partitions(62, [1,8,27])
    assert (p[23],p[46],p[24],p[62]) == (3,9,4,15)
    print("Cubic obstruction and base bounds:", p[23],p[46],p[24],p[62])
