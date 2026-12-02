"""Exact certificate for the small rows of Roy’s Conjecture 3.2 on partitions into squares."""

SMALL = (1, 4, 9, 16, 25, 36)
START = 49
WORST_ROWS = {7: 2, 8: 3, 11: 4}
EXPECTED_EQUALITIES = {
    1: {1, 2, 4, 5, 6, 9, 10, 13, 14, 18, 22},
    2: {4, 5, 9, 13},
    3: {4},
    4: {5, 6, 7},
    5: {5, 6, 8, 11, 15},
    6: {8, 10, 12, 14},
    7: {8, 9, 12, 13, 19},
}
EXPECTED_FAILURES = {4: set(), 5: {7}, 6: {6, 7, 11, 15}, 7: {7, 10, 11, 14, 15}}


def coefficients(limit, parts):
    values = [1] + [0] * limit
    for part in parts:
        for s in range(part, limit + 1):
            values[s] += values[s - part]
    return values


def kernel(shift, multiplier):
    # (1-q^w) times the kernel with part w equals the previous kernel.
    # Nonnegativity propagates from START along each progression of step w.
    limit = START + max(SMALL) - 1
    h = [1] + [0] * limit
    minima = []
    for w in SMALL:
        for t in range(w, limit + 1):
            h[t] += h[t - w]
        defect = [multiplier * (h[t - shift] if t >= shift else 0) - h[t]
                  for t in range(limit + 1)]
        minima.append(min(defect[START:START+w]))
    weights = [-v for v in defect[:START] if v < 0]
    assert min(minima) >= 0
    assert minima[-1] > sum(weights)
    print(f"s={shift}, c={multiplier}, step minima={minima}, "
          f"deficit mass={sum(weights)}")


def small_cases():
    # Once n plus the worst representative reaches START, strictness follows
    # from the kernel. Monotonicity then covers its smaller group members.
    # For m <= 3, n >= 24 is strict by the 4,9 coin argument.
    p = coefficients(48, SMALL)
    for m in range(1, 12):
        representative = 7 if m <= 7 else 8 if m == 8 else 11
        stop = START - representative if m >= 4 else 24
        values = {n: p[m] * p[n] - p[m+n] for n in range(m, stop)}
        equal = {n for n, v in values.items() if v == 0}
        assert equal == EXPECTED_EQUALITIES.get(m, set())
        if m >= 4:
            assert {n for n, v in values.items() if v < 0} == EXPECTED_FAILURES.get(m, set())
        else:
            assert all(v <= 0 for v in values.values())
    print("All eleven small rows agree with Roy, including the equality cases.")


if __name__ == "__main__":
    for shift, multiplier in WORST_ROWS.items():
        kernel(shift, multiplier)
    small_cases()
