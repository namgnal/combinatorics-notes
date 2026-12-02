"""Check the finite trapezoid and triangle identities in exact rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations

def check(v, ell):
    s = F(ell, v)
    q = F(1, 3) - s
    t = 5 * s / 3 - F(2, 9)
    def weight(x):
        if x < s:
            return max(q, x) - t
        return max(2 * t - x, (t - q) / 2)
    weights = [weight(F(d, v)) for d in range(v // 2 + 1)]
    total = sum(weights[1:])
    remainder = 13 if v % 6 == 1 else 9
    rhs = -(6 * ell - v) * (18 * ell - 5 * v) + 204 * ell - 44 * v + remainder
    assert 72 * v * total == rhs
    for a in range(1, v // 3 + 1):
        for b in range(max(a, ell-a), (v-a)//2+1):
            c = v-a-b
            assert sum(weights[min(d, v-d)] for d in (a,b,c)) >= 0

if __name__ == "__main__":
    cases = 0
    for v in range(9, 124, 2):
        if v % 6 in (1, 3):
            for ell in range((5*v+17)//18, v//3+1):
                check(v, ell)
                cases += 1
    print(f"All admissible triangle weights and exact identities hold for {cases} cases.")
