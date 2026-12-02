"""Construct a permutation and check its window sums directly (standard library only)."""
from itertools import permutations


def windows(word, length):
    """All circular sums in the original order, in linear time."""
    total = sum(word[:length])
    result = []
    for index, leaving in enumerate(word):
        result.append(total)
        total += word[(index + length) % len(word)] - leaving
    return result


def seed_word(q, k, sign):
    n = q * k + sign
    # Anstee--Ferguson--Griggs, proof of Theorems 3 and 4, coprime case.
    # Read this loop by steps of k in the permutation.
    ascending = list(range(1, n + 1, k))
    remaining = [j for j in range(n, 0, -1) if (j - 1) % k]
    perm = [0] * n
    for j, value in enumerate(ascending + remaining):
        perm[j * k % n] = value
    sums = windows(perm, k)
    return [sums[j * k % n] - k * n // 2 for j in range(n)]


def lift(word, q):
    weights = windows(word, q)
    top = weights.index(max(weights))
    rotated = word[top:] + word[:top]
    baseline = rotated[:q]
    increments = [2] * q + [1] + [0] * (q - 1)
    extra = [baseline[(q - 1 + j) % q] + a for j, a in enumerate(increments)]
    return rotated[:q-1] + extra + rotated[q-1:]


def construct(q, k, sign):
    n = q * k + sign
    if sign not in (-1, 1) or q < 1 or not 2 <= k < n:
        raise ValueError("require sign ±1, q≥1 and 2≤k<n")
    if q == 1:
        return list(range(1, n + 1))
    if sign == -1 and q == 2:
        # Complement windows give the same range.
        return construct(2, k - 1, 1) if k > 2 else [1, 2, 3]
    base_k = 2 + k % 2
    word = seed_word(q, base_k, sign)
    for _ in range(base_k, k, 2):
        word = lift(word, q)
    weights = windows(word, q)
    total = n * (n + 1) // 2
    offset = k * n // 2
    perm = [0] * n
    for j, weight in enumerate(weights):
        if sign == 1:
            perm[(j*k - 1) % n] = total - q*offset - weight
        else:
            perm[(j*k) % n] = weight + q*offset - total
    return perm


def predicted(q, k, sign):
    n = q * k + sign
    if (q, sign) == (2, -1) and k % 2:
        return k - 1
    return k + (k*n % 2)


def test():
    instances = 0
    windows_checked = 0
    for q in range(1, 36):
        for k in range(2, 35):
            for sign in (-1, 1):
                n = q*k + sign
                if n <= k:
                    continue
                perm = construct(q, k, sign)
                assert sorted(perm) == list(range(1, n + 1)), (q,k,sign)
                sums = windows(perm,k)
                assert max(sums)-min(sums) == predicted(q,k,sign), (q,k,sign)
                instances += 1
                windows_checked += n
    exact = 0
    for n in range(3, 11):
        cases = [(k,sign,(n-sign)//k) for k in range(2,n) for sign in (-1,1)
                 if (n-sign)%k == 0]
        optima = {k: n*n for k,_,_ in cases}
        for tail in permutations(range(2,n+1)):
            if tail[0] >= tail[-1]:
                continue
            perm = (1,) + tail
            for k in optima:
                sums = windows(perm,k)
                optima[k] = min(optima[k],max(sums)-min(sums))
        for k,sign,q in cases:
            assert optima[k] == predicted(q,k,sign), (n,k,q,sign)
            exact += 1
    print(f"{instances} constructed permutations, {windows_checked} windows, "
          f"{exact} parameter triples checked against exhaustive optima")


if __name__ == "__main__":
    test()
