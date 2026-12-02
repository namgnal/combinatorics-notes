"""Construct and independently check sharp total-domination examples on 17^a + 1 boards."""

from itertools import product


def fourth_root(power):
    """Lift 4 mod 17 to a square root of -1 modulo 17^power."""
    root, modulus = 4, 17
    for _ in range(1, power):
        next_modulus = 17 * modulus
        root = next(r for r in range(root, next_modulus, modulus)
                    if (r * r + 1) % next_modulus == 0)
        modulus = next_modulus
    return root


def placement(power):
    if power < 1:
        raise ValueError("the exponent must be positive")
    m = 17 ** power
    i = fourth_root(power)

    def orbit_key(x):
        return min(x % m, -x % m, i*x % m, -i*x % m)

    def fold(x):
        return min(x % m, -x % m)

    unseen = {orbit_key(x) for x in range(1, m)}
    holes = set()
    while unseen:
        # Process the cycle containing 1 first. Choose its odd-indexed cosets
        # for the hole coordinates, reserving the coset of 1 for diagonals.
        start = min(unseen)
        cycle = []
        key = start
        while key in unseen:
            unseen.remove(key)
            cycle.append(key)
            key = orbit_key((1 + i) * key)
        if key != start or len(cycle) % 2:
            raise ArithmeticError("cosets did not form an even cycle")
        for x in cycle[1::2]:
            r, c = sorted((fold(x), fold(i*x)))
            holes.update(((r, c), (c, m-r), (m-r, m-c), (m-c, r)))
    return m + 1, sorted(holes)


def direct_check(n, holes):
    """Count occupied neighbors of every square by physical lines on the board."""
    if len(holes) != (n-2)//2 or len(set(holes)) != len(holes):
        raise AssertionError("incorrect size")
    if not all(0 <= r < n and 0 <= c < n for r, c in holes):
        raise AssertionError("hole outside board")
    # Sum four complete line counts. Each occupied vertex occurs four times at
    # its own location and zero times there in its open neighborhood.
    rows = [0] * n
    cols = [0] * n
    plus = [0] * (2*n-1)
    minus = [0] * (2*n-1)
    empty = set(holes)
    for r, c in product(range(n), repeat=2):
        if (r, c) not in empty:
            rows[r] += 1
            cols[c] += 1
            plus[r+c] += 1
            minus[r-c+n-1] += 1
    least = min(rows[r] + cols[c] + plus[r+c] + minus[r-c+n-1]
                - 4*((r,c) not in empty)
                for r, c in product(range(n), repeat=2))
    if least < 3*n-4:
        raise AssertionError((n, least, 3*n-4))
    print(f"n={n}, holes={len(holes)}, occupied={n*n-len(holes)}, minimum occupied neighbors={least}")
    return least


if __name__ == "__main__":
    for exponent in (1, 2):
        direct_check(*placement(exponent))
