"""Directly recover and measure permutations in the inverse-coefficient-two family."""
from verify import lift, seed_word, windows


def construct_inverse_two(h, k, e):
    assert h >= 5 and h % 2 and k % 4 == 3 and e in (-1, 1)
    n = (h*k-e)//2
    n0 = (3*h-e)//2
    assert n0 % 2 == 0
    # The length-3 seed is recovered from its old step ordering, then re-encoded
    # with the desired h. Its digit list depends on the seed permutation only.
    residue = 1 if n0 % 3 == 1 else -1
    q0 = (n0-residue)//3
    digits = seed_word(q0, 3, residue)
    for _ in range(3, k, 4):
        digits = lift(digits, h)
    min_sum = (k*(n+1) - (k+3)//2)//2
    total = n*(n+1)//2
    perm = [0]*n
    for j, weight in enumerate(windows(digits,h)):
        subtotal = weight + h*min_sum
        index = j*k if e == 1 else j*k-1
        perm[index % n] = subtotal-2*total if e == 1 else 2*total-subtotal
    assert sorted(perm) == list(range(1,n+1)), (h,k,e)
    sums = windows(perm,k)
    assert max(sums)-min(sums) == (k+3)//2, (h,k,e)
    assert max(sums)+min(sums) == k*(n+1), (h,k,e)


if __name__ == "__main__":
    count = 0
    for h in range(5, 72, 2):
        for e in (-1,1):
            if (3*h-e) % 4:
                continue
            for k in range(3, 80, 4):
                construct_inverse_two(h,k,e)
                count += 1
    print(f"Reconstructed and directly measured {count} two-coefficient cases.")
