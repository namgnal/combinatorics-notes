"""Classify small finite abelian groups by independent partitions of prime exponents."""

from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
import json
from math import prod
from pathlib import Path


def factorize(n):
    factors = {}
    for prime in range(2, n + 1):
        while n % prime == 0:
            factors[prime] = factors.get(prime, 0) + 1
            n //= prime
        if n == 1:
            break
    return factors


def primary_type(cyclic_orders):
    exponents = defaultdict(list)
    for order in cyclic_orders:
        for prime, exponent in factorize(order).items():
            exponents[prime].append(exponent)
    return tuple((p, tuple(sorted(sizes))) for p, sizes in sorted(exponents.items()))


def primary_types(order):
    choices = []
    for prime, exponent in factorize(order).items():
        partitions = []
        for length in range(1, exponent + 1):
            for sizes in combinations_with_replacement(range(1, exponent + 1), length):
                if sum(sizes) == exponent:
                    partitions.append((prime, sizes))
        choices.append(partitions)
    return set(product(*choices))


def cyclic_presentations(order, minimum=2):
    if order == 1:
        yield ()
        return
    for divisor in range(minimum, order + 1):
        if order % divisor == 0:
            for tail in cyclic_presentations(order // divisor, divisor):
                yield (divisor,) + tail


def powers_of_two(cyclic_orders):
    columns = []
    for i, order in enumerate(cyclic_orders):
        for power in range(order.bit_length() - 1):
            column = [0] * len(cyclic_orders)
            column[i] = 2 ** power
            columns.append(column)
    return columns


def count_distinct_sums(cyclic_orders, columns):
    """Evaluate every binary word from scratch, using coordinate arithmetic."""
    residues = {
        tuple(sum(bit * column[j] for bit, column in zip(bits, columns)) % m
              for j, m in enumerate(cyclic_orders))
        for bits in product((0, 1), repeat=len(columns))
    }
    if len(residues) != 2 ** len(columns):
        raise ValueError(f"subset sums collide for {cyclic_orders}, {columns}")
    return len(residues)


def main():
    rows = json.loads(Path(__file__).with_name("witnesses-200.json").read_text())
    per_order = defaultdict(dict)
    for row in rows:
        moduli = tuple(row["factors"])
        key = primary_type(moduli)
        order = prod(moduli)
        if key in per_order[order] or row["order"] != order or not 1 <= order <= 200:
            raise ValueError(f"invalid or repeated group {moduli}")
        per_order[order][key] = row

    exceptions = {}
    for first, last in [(1, 100), (101, 200)]:
        groups = Counter()
        subset_counts = Counter()
        for order in range(first, last + 1):
            types = primary_types(order)
            best_presentation = {}
            for moduli in cyclic_presentations(order):
                key = primary_type(moduli)
                length = sum(m.bit_length() - 1 for m in moduli)
                if key not in best_presentation or length > best_presentation[key][0]:
                    best_presentation[key] = (length, moduli)
            if types != set(best_presentation) or types != set(per_order[order]):
                raise ValueError(f"incomplete group types for order {order}")

            for key in types:
                row = per_order[order][key]
                moduli = tuple(row["factors"])
                length = len(row["witness"])
                count = count_distinct_sums(moduli, row["witness"])
                if length + 1 != row["Dpm"] or length >= order.bit_length():
                    raise ValueError(f"invalid value for {moduli}")
                best_length, presentation = best_presentation[key]
                if best_length > length:
                    raise ValueError(f"larger direct lower bound for {moduli}")
                if length + 1 < order.bit_length():
                    status = "exception"
                    exceptions[moduli] = length + 1
                elif length > best_length:
                    status = "supplied"
                else:
                    status = "direct"
                    count_distinct_sums(presentation, powers_of_two(presentation))
                groups[status] += 1
                subset_counts[status] += count
        print(f"Orders {first}..{last}, {sum(groups.values())} types")
        for status in ("direct", "supplied", "exception"):
            print(f"  {status}: {groups[status]} types, {subset_counts[status]} subset sums")
    print("Exceptions requiring upper-bound proofs:")
    for moduli in sorted(exceptions, key=lambda m: (prod(m), m)):
        print(f"  order {prod(moduli)}: {moduli} -> {exceptions[moduli]}")


if __name__ == "__main__":
    main()
