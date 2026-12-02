"""Independent exact checks for the two signed progressions and the 2002 AFG order."""


def windows(word, length):
    return [sum((word + word)[j:j+length]) for j in range(len(word))]


def encode(perm, k):
    n = len(perm)
    sums = windows(perm, k)
    return [sums[j*k % n] - n*k//2 for j in range(n)]


def decode(word, k, q, sign):
    n = len(word)
    m = n*k//2
    total = n*(n+1)//2
    perm = [0]*n
    for j, weight in enumerate(windows(word, q)):
        if sign == 1:
            perm[(j*k-1) % n] = total-q*m-weight
        else:
            perm[j*k % n] = weight+q*m-total
    assert sorted(perm) == list(range(1, n+1))
    assert encode(perm, k) == word
    return perm


def splice(word, q, after):
    old_weights = windows(word, q)
    top = old_weights.index(max(old_weights))
    cut = (top + int(after)) % len(word)
    cycle = word[cut:]+word[:cut]
    peak = (word + word)[top:top+q]
    missing = 0 if after else q-1
    increments = [2]*q+[1] if after else [1]+[2]*q
    increments += [0]*(q-1)
    extra = [peak[(missing+j) % q]+d for j, d in enumerate(increments)]
    new = cycle[:q-1]+extra+cycle[q-1:]
    assert sorted(windows(new, q)) == sorted(old_weights)+list(range(max(old_weights)+1, max(old_weights)+2*q+1))
    return new


def afg(n, k):
    """The construction in the proof of AFG Theorem 13, already meaningful for k=3 here."""
    a = n//k
    up = list(range(1, 3*a+2, 3)) + list(range(3*a+3, n+1, 2))
    sigma = up + sorted(set(range(1,n+1))-set(up), reverse=True)
    perm = [0]*n
    for j, value in enumerate(sigma):
        perm[j*k % n] = value
    return perm


def complemented(perm, sign):
    return [len(perm)+1-v for v in perm] if sign == 1 else perm


def cyclic_shift_equal(left, right):
    first = left.index(min(left))
    return any(right[i:]+right[:i] == left[first:]+left[:first] for i,v in enumerate(right) if v == left[first])


def run():
    total_decodings = 0
    afg_lifts = 0
    complements = 0
    largest = 0
    for q in range(1, 21):
        for sign in (1,-1):
            if q == 1 and sign == -1:
                continue
            for seed in (2,3):
                k = seed
                n = q*k+sign
                if seed == 2:
                    perm = [i+1 if i%2 == 0 else n-i for i in range(n)]
                else:
                    perm = complemented(afg(n, k), sign)
                word = encode(perm, k)
                for generation in range(9):
                    p = (k*n)%2
                    assert 0 <= min(word) <= max(word) <= k+p
                    observed = decode(word, k, q, sign)
                    largest = max(n,largest)
                    total_decodings += 1
                    if q == 2 and sign == -1:
                        h = k-1
                        if h == 1:
                            short = list(range(1,n+1))
                        elif h % 2 == 0:
                            short = [i+1 if i%2 == 0 else n-i for i in range(n)]
                        else:
                            short = afg(n,h)
                        sums = windows(short,k)
                        assert max(sums)-min(sums) == k-(k%2)
                        assert max(sums)+min(sums) == k*(n+1)
                        complements += 1
                    else:
                        assert max(word)-min(word) == k+p
                    if generation == 8:
                        break
                    # Both orientations must extend every old word.
                    for after in (False, True):
                        nxt = splice(word, q, after)
                        assert min(nxt) >= 0 and max(nxt) <= k+p+2
                        decode(nxt, k+2, q, sign)
                        total_decodings += 1
                    if seed == 3:
                        after = (n - n//k) % 2 == 1
                        word = splice(word, q, after)
                        next_afg = complemented(afg(n+2*q, k+2), sign)
                        assert cyclic_shift_equal(word, encode(next_afg,k+2))
                        afg_lifts += 1
                    else:
                        word = splice(word, q, after=True)
                    k += 2
                    n += 2*q
    print(f'{total_decodings} exact permutation round trips; {afg_lifts} AFG-to-AFG identity checks; '
          f'{complements} sharp complementary witnesses at q=2 minus; maximum n={largest}.')


if __name__ == '__main__':
    run()
