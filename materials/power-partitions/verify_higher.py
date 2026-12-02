"""Compare all predicted signs to an independent ordinary partition recurrence."""
from bisect import bisect_left


def partition_counts(k, limit):
    p = [1] + [0]*limit
    j = 1
    while j**k <= limit:
        w = j**k
        for n in range(w, limit+1):
            p[n] += p[n-w]
        j += 1
    return p


def check(k):
    a, b, c = 2**k, 3**k, 5**k
    limit = 2*b + 4*a
    p = partition_counts(k, limit)
    # The least attainable value with no 1 in each residue.
    inv = pow(b, -1, a)
    least = [min(z*c+b*((r-z*c)*inv % a) for z in range(a)) for r in range(a)]
    attainable = [n for n in range(1, limit+1) if n >= least[n % a]]
    assert attainable == [n for n in range(1, limit+1) if p[n] > p[n-1]]
    # Sample every point through the short-argument thresholds, then both
    # sides of the first large part and the next two multiples of a.
    arguments = sorted(set(range(1, 4*a+1)) |
                       set(range(b-2*a, b+2*a+1)))
    checked = 0
    for i, m in enumerate(arguments):
        for n in arguments[i:]:
            difference = p[n]*p[m]-p[n+m]
            if m < a:
                expected = -int(bisect_left(attainable, n+1)
                                < bisect_left(attainable, n+m+1))
            else:
                expected = int(not (m < 2*a and n < 2*a and m+n >= 3*a))
            assert (difference > 0) - (difference < 0) == expected, (k,m,n)
            checked += 1
    print(f"k={k}: {checked} signs verified through total weight {limit}.")


if __name__ == "__main__":
    for exponent in range(4, 8):
        check(exponent)
