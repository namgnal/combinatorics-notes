"""Check all invariant-factor types and growth of every ordinary subset-sum set."""

import json
from math import prod
from pathlib import Path


# The upper bounds for these groups are proved in README.md.
EXCEPTIONS = {
    (3, 3): 3, (3, 3, 3): 4, (5, 15): 6, (3, 3, 3, 3): 5,
    (3, 3, 9): 6, (3, 3, 15): 7, (3, 45): 7, (3, 3, 3, 6): 7,
}


def invariant_factors(limit, prefix=()):
    yield prefix
    start = prefix[-1] if prefix else 2
    step = prefix[-1] if prefix else 1
    for m in range(start, limit + 1, step):
        yield from invariant_factors(limit // m, prefix + (m,))


def main():
    rows = json.loads(Path(__file__).with_name("witnesses-200.json").read_text())
    seen = set()
    for row in rows:
        moduli = tuple(row["factors"])
        order = prod(moduli)
        terms = row["witness"]
        value = EXCEPTIONS.get(moduli, order.bit_length())
        if moduli in seen or row["order"] != order or len(terms) + 1 != value or row["Dpm"] != value:
            raise ValueError(f"inconsistent or repeated row for {moduli}")
        seen.add(moduli)
        sums = {(0,) * len(moduli)}
        for term in terms:
            if len(term) != len(moduli) or any(not 0 <= x < m for x, m in zip(term, moduli)):
                raise ValueError(f"invalid coordinates for {moduli}: {term}")
            shifted = {tuple((a + b) % m for a, b, m in zip(x, term, moduli)) for x in sums}
            if sums & shifted:
                raise ValueError(f"subset sums collide for {moduli}")
            sums.update(shifted)
        if len(sums) != 2 ** len(terms):
            raise ValueError(f"incorrect subset count for {moduli}")
    if seen != set(invariant_factors(200)) or not set(EXCEPTIONS) <= seen:
        raise ValueError("group table has extra or missing types")
    print(f"Verified all {len(seen)} invariant-factor types and their lower witnesses, "
          f"with {len(EXCEPTIONS)} exceptions to the counting bound.")


if __name__ == "__main__":
    main()
