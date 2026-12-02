"""Independent direct-target and Fourier-character tests, standard library only."""

from functools import reduce
from operator import xor


def windows_as_ints(signs, n):
    return [sum(int(signs[(j + i) % len(signs)] == -1) << i for i in range(n))
            for j in range(len(signs))]


def direct_cover(signs, n, required):
    """Ask whether every sign target has correlation at least 'required'."""
    windows = windows_as_ints(signs, n)
    radius = (n - required) // 2
    return all(any((x ^ w).bit_count() <= radius for w in windows) for x in range(1 << n))


def powers_of_primitive_element(a):
    """Search for a binary polynomial making its residue X a multiplicative generator."""
    q = 1 << a
    for polynomial in range(q + 1, 2 * q, 2):
        powers = []
        seen = set()
        x = 1
        while x not in seen:
            seen.add(x)
            powers.append(x)
            x <<= 1
            if x & q:
                x ^= polynomial
        if len(powers) == q - 1 and x == 1:
            return powers
    raise ValueError("No generator found")


def candidate_test(powers, r):
    support = powers[:r]
    tau = reduce(xor, support)
    negatives = [None]
    if r % 4 == 1 and tau in support:
        negatives.append(tau)
    for negative in negatives:
        for g in range(1, len(powers) + 1):
            total = sum((1 if (g & u).bit_count() % 2 == 0 else -1)
                        * (-1 if u == negative else 1) for u in support)
            if total >= 3:
                break
        else:
            return False
    return True


def main():
    wave_tests = 0
    for n in range(2, 15, 2):
        for m in range(1, 20, 2):
            wave = [1] * (m // 2) + [-1] * (m - m // 2)
            assert direct_cover(wave, n, 2) == (m >= n + 3)
            wave_tests += 1
    print("Direct unrestricted-target tests of the odd square wave:", wave_tests)

    small_reductions = small_full = analytic = 0
    for a in (2, 3, 4, 5, 6, 7, 8):
        powers = powers_of_primitive_element(a)
        m = len(powers)
        s = [(-1) ** (x & 1) for x in powers]
        assert sum(s) == -1
        assert all(sum(x * y for x, y in zip(s, s[d:] + s[:d])) == -1
                   for d in range(1, m))
        for r in range(1, m, 2):
            result = candidate_test(powers, r)
            if m <= 31 and r <= 15:
                assert result == direct_cover(s, r, 3), (a, r)
                small_reductions += 1
            if m + r <= 20:
                assert result == direct_cover(s, m + r, 2), (a, r)
                small_full += 1
            in_short = a >= 4 and (3 <= r < a or a <= r <= 2 * a - 5)
            in_central = (r * (m + 1 - r)) ** 2 > 2 * (3 * m + r) ** 3
            if in_short or in_central:
                assert result, (a, r)
                analytic += 1
    powers = powers_of_primitive_element(12)
    m = len(powers)
    for r in (1535, 2047, 2501):
        assert (r * (m + 1 - r)) ** 2 > 2 * (3 * m + r) ** 3
        assert candidate_test(powers, r)
        analytic += 1
    print("Central sufficient inequality checked at m=4095 on 3 dimensions.")
    print("All-target reduced tests:", small_reductions)
    print("All-target tests in original dimension:", small_full)
    print("Analytic positive instances in parameter audit:", analytic)


if __name__ == "__main__":
    main()
