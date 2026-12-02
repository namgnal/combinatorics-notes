"""Direct finite checks of the minimum-interior classification for Problem 1."""

from itertools import combinations, permutations, product
from math import factorial


def cyclic_weights(word, k):
    return [sum(word[(i + j) % len(word)] for j in range(k))
            for i in range(len(word))]


def reconstructed(word, k):
    n = len(word)
    a = [0] * n
    for j, x in enumerate(word):
        a[j*k % n] = x
    permutation = [0] * n
    for i in range(n):
        permutation[(i-1) % n] = n - sum(a[(i+j*k) % n] for j in range(k))
    assert set(permutation) == set(range(1, n+1))
    assert cyclic_weights(permutation, k) == [k*n//2 + x for x in a]


def anchored(word):
    i = word.index(1)
    return tuple(word[i:] + word[:i])


def classified(k):
    result = set()
    for first_color in [0, k]:
        colors = [first_color if j%2 == 0 else k-first_color for j in range(k)]
        for long_zero in [j for j in range(k) if colors[j] == 0]:
            for long_high in [j for j in range(k) if colors[j] == k]:
                for order in permutations(range(1, k)):
                    word = []
                    for j, color in enumerate(colors):
                        word.extend([color] * (k-1+int(j in (long_zero, long_high))))
                        if j < k-1:
                            word.append(order[j])
                    assert set(cyclic_weights(word, k)) == set(range(k*k+1))
                    reconstructed(word, k)
                    assert anchored(word) not in result
                    result.add(anchored(word))
    return result


def equality_search(k):
    """Use only the incidence lower bound and total weight to prune, no run normal form."""
    n = k*k+1
    out = set()
    for rest in combinations(range(1, n), k-2):
        marks = (0,) + rest
        distances = [(marks[(i+1)%len(marks)] - v) % n or n for i,v in enumerate(marks)]
        if min(distances) < k:
            continue
        endpoints = set(range(n))-set(marks)
        high_count = (n*k//2-sum(range(1,k)))//k
        for label_order in permutations(range(2,k)):
            word = [0]*n
            for pos, label in zip(marks, (1,)+label_order):
                word[pos] = label
            for high_positions in combinations(endpoints, high_count):
                for j in high_positions:
                    word[j] = k
                seen = set()
                total = sum(word[:k])
                for i in range(n):
                    if total in seen:
                        break
                    seen.add(total)
                    total += word[(i+k)%n] - word[i]
                if len(seen) == n:
                    out.add(tuple(word))
                for j in high_positions:
                    word[j] = 0
    return out


def gap_test(k):
    for length in range(k-1, 2*k+1):
        for gap in product((0,1), repeat=length):
            if len(set(gap[:k-1])) != 1 or len(set(gap[-k+1:])) != 1:
                continue
            sums = [sum(gap[j:j+k]) for j in range(length-k+1)]
            if len(sums) != len(set(sums)):
                continue
            changes = sum(i != j for i,j in zip(gap,gap[1:]))
            if gap[0] == gap[-1]:
                assert changes == 0
            else:
                assert changes == 1 and set(range(1,k)).issubset(sums)


if __name__ == "__main__":
    for k in range(2,8):
        gap_test(k)
    assert not equality_search(3)
    for k in (2,4,6):
        got = classified(k)
        assert len(got) == k*k*factorial(k-1)//2
        if k <= 4:
            assert got == equality_search(k)
        print("k =",k,"oriented equality classes =",len(got))
    print("Direct binary gap checks passed for k=2..7; no equality at k=3.")
