"""Test necessary fixed-corner and XOR conditions for an invariant 89-queen packing."""
from functools import reduce
from itertools import combinations
from operator import xor

DIMENSION = 9
SIZE = 1 << DIMENSION
ALL_ONES = SIZE - 1


def permutation(prime, count):
    axes = list(range(DIMENSION))
    for block in range(count):
        cycle = list(range(block * prime, (block + 1) * prime))
        for i, axis in enumerate(cycle):
            axes[axis] = cycle[(i + 1) % prime]
    return [sum(1 << axes[i] for i in range(DIMENSION) if x & 1 << i) for x in range(SIZE)]


def orbit(x, perm):
    points = [x]
    while perm[points[-1]] != x:
        points.append(perm[points[-1]])
    return points


def eligible_direction(mask, perm):
    # Test all translated faces of this direction, looking for a disjoint orbit
    # that uses each of its directions only once.
    masks = orbit(mask, perm)
    for base in range(SIZE):
        if base & mask:
            continue
        faces = []
        image_base = base
        for image_mask in masks:
            faces.append((image_mask, image_base))
            image_base = perm[image_base]
        if image_base != base:
            continue
        if all((a ^ b) & ~(first | second) for (first, a), (second, b) in combinations(faces, 2)):
            return True
    return False


def moving_hole_xors(perm, prime, hole_budget):
    # possible[t] holds the XORs of unions of t different moving corner orbits.
    possible = [{0}] + [set() for _ in range(hole_budget // prime)]
    for corner in range(SIZE):
        points = orbit(corner, perm)
        if len(points) == 1 or min(points) != corner:
            continue
        value = reduce(xor, points, 0)
        for t in range(len(possible) - 1, 0, -1):
            possible[t].update(prev ^ value for prev in possible[t - 1])
    return possible


def survivors(prime, count, omit_square):
    perm = permutation(prime, count)
    edges = [1 << i for i in range(DIMENSION)]
    squares = [x for x in range(SIZE) if x.bit_count() == 2]
    triples = [x for x in range(SIZE) if x.bit_count() == 3]
    cycles = [sum(orbit(edge, perm)) for edge in edges if edge == min(orbit(edge, perm))]
    representatives = {x: min(orbit(x, perm)) for x in edges + squares + triples}
    good = {x for x in set(representatives.values()) if eligible_direction(x, perm)}
    invariant_triples = [x for x in triples if x == perm[x] and x in good]
    moving_triple_orbits = sum(x != perm[x] and x in good for x in triples)
    hole_budget, required_triples = (2, 44) if omit_square else (6, 43)
    omitted_masks = [x for x in squares if x == perm[x]] if omit_square else [None]
    hole_xors = moving_hole_xors(perm, prime, hole_budget)

    def footprint(mask):
        parts = [cycle for cycle in cycles if cycle & mask]
        assert sum(parts) == mask  # every invariant direction is a union of cycles
        return 1 << len(parts), mask if len(parts) == 1 else 0

    compatible = 0
    for omitted in omitted_masks:
        mandatory = edges + [x for x in squares if x != omitted]
        if any(representatives[x] not in good for x in mandatory):
            continue
        small = [footprint(x) for x in mandatory if x == perm[x]]
        for used in range(len(invariant_triples) + 1):
            moving = required_triples - used
            if moving % prime or not 0 <= moving // prime <= moving_triple_orbits:
                continue
            for chosen in combinations(invariant_triples, used):
                occupied = small + [footprint(x) for x in chosen]
                fixed_holes = (1 << len(cycles)) - sum(volume for volume, _ in occupied)
                moving_holes = hole_budget - fixed_holes
                # The zero corner is an exceptional fixed vertex after normalizing the singleton.
                if not 1 <= fixed_holes <= hole_budget or moving_holes % prime:
                    continue
                fixed_xor = reduce(xor, (value for _, value in occupied), 0)
                if ALL_ONES ^ fixed_xor in hole_xors[moving_holes // prime]:
                    compatible += 1
    return compatible


if __name__ == "__main__":
    for prime in (2, 3, 5, 7):
        for count in range(1, 1 + DIMENSION // prime):
            profiles = [survivors(prime, count, omit) for omit in (False, True)]
            print(f"prime={prime}, cycles={count}, remaining profiles={profiles}")
            if profiles != [0, 0]:
                raise ValueError("a prime-order symmetry passed the necessary conditions")
