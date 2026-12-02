"""Check the colored-projective identity at small rank independently of Fourier algebra."""
from itertools import combinations, product


def point(v):
    for value in v:
        if value:
            return tuple((x * value) % 3 for x in v)
    return None


def projective_points(k):
    return sorted({point(v) for v in product(range(3), repeat=k) if any(v)})


def scaled_sum(a, b, sign):
    return point(tuple((x + sign * y) % 3 for x, y in zip(a, b)))


def evaluate(directions, indices, colors):
    nonzero_outputs = set()
    for x in directions:
        value = 0
        for i, color in zip(indices, colors):
            if sum(a * b for a, b in zip(x, directions[i])) % 3:
                value ^= color
        if value:
            nonzero_outputs.add(x)
    coefficients = set(directions[i] for i in indices)
    for a, b in combinations(range(len(indices)), 2):
        if colors[a] == colors[b]:
            continue
        v, w = directions[indices[a]], directions[indices[b]]
        for sign in (-1, 1):
            coefficients.symmetric_difference_update([scaled_sum(v, w, sign)])
    return nonzero_outputs, coefficients


def all_masks_rank_two():
    directions = projective_points(2)
    for labels in product(range(4), repeat=len(directions)):
        indices = [i for i, color in enumerate(labels) if color]
        colors = [labels[i] for i in indices]
        nonzero, coefficients = evaluate(directions, indices, colors)
        for x in directions:
            # For an arbitrary label pattern, Fourier transform of 1_{f!=0} at x
            # equals the mod-2 count of nonzero-output projective points not in x-perp.
            count = sum(sum(a * b for a, b in zip(x, y)) % 3 != 0
                        for y in nonzero)
            assert (count % 2 == 1) == (x in coefficients)
    print("Rank two: verified every coefficient for all 256 labelings")


def enumerate_rank_three():
    directions = projective_points(3)
    # For a fixed support, color permutations preserve all zero tests.
    support_tests = 0
    for size in range(1, 5):
        for indices in combinations(range(len(directions)), size):
            nonorthogonal_masks = []
            for x in directions:
                mask = tuple(j for j, i in enumerate(indices)
                             if sum(a * b for a, b in zip(x, directions[i])) % 3)
                nonorthogonal_masks.append(mask)
            if any(not mask for mask in nonorthogonal_masks):
                continue
            for rest in product((1, 2, 3), repeat=size-1):
                colors = (1,) + rest
                if next((c for c in rest if c != 1), 2) == 3:
                    continue
                support_tests += 1
                possible = True
                for mask in nonorthogonal_masks:
                    value = 0
                    for j in mask:
                        value ^= colors[j]
                    if not value:
                        possible = False
                        break
                assert not possible
    # Direct sum of the complete projective lines of a 1-space and a 2-space.
    indices = [i for i, v in enumerate(directions) if not v[0] or sum(v[1:]) == 0]
    colors = [1 if directions[i][0] else 2 for i in indices]
    nonzero, coefficients = evaluate(directions, indices, colors)
    assert len(indices) == 5 and nonzero == coefficients == set(directions)
    print(f"Rank three: all supports below five excluded ({support_tests} color tests)")
    print("Rank three: five columns attain the bound")


def endpoints():
    for k in range(2, 15):
        block = (3**(k//2) + 3**((k+1)//2) - 2)//2
        if k >= 5 and k % 2:
            block = 16 * 3**((k-5)//2) - 1
        target = (3**(k+1)-1)//2
        r_min = max(0, block-k)
        r_max = r_min - 1
        while True:
            r = r_max + 1
            m = r + k + 1
            s = m - ((m-k-1) % 2)
            if k == 4 and m < 15:
                r_max = r
                continue
            if s + 2*(s*s//3) >= target:
                break
            r_max = r
        print(f"kernel k={k}: exact for {r_min} <= r <= {r_max}")


if __name__ == "__main__":
    all_masks_rank_two()
    enumerate_rank_three()
    endpoints()
