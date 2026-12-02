"""Verify small cyclic counts, the period test, and branching under both substitutions."""

from itertools import product

THETA = (
    (("0001",), ("011", "101")),
    (("011", "101"), ("0001",)),
)
PUBLISHED = [2, 2, 6, 8, 10, 6, 28, 0, 36, 120, 132, 168, 364, 112]


def has_fourth(prefix, start, period):
    a = prefix[start+period] - prefix[start]
    return all(prefix[start+(j+1)*period]-prefix[start+j*period] == a for j in (1,2,3))


def sums(word):
    counts = [0]
    for letter in word:
        counts.append(counts[-1]+int(letter))
    return counts


def cyclic(word):
    n = len(word)
    prefix = sums(word * 5)
    return not any(has_fourth(prefix, start, p) for p in range(1,n) for start in range(n))


def triple_free(word):
    prefix = sums(word * 3)
    n = len(prefix)-1
    return not any(has_fourth(prefix, start, p)
                   for p in range(1,n//4+1) for start in range(n-4*p+1))


def update(params, index):
    z,o,e = params
    return (3*z+o, z+2*o, e+o) if index==0 else (z+3*o, 2*z+o, e+z)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact checks")
    observed = []
    for n in range(1,len(PUBLISHED)+1):
        count = 0
        for letters in product("01",repeat=n):
            word = "".join(letters)
            value = cyclic(word)
            assert value == triple_free(word)
            count += value
        observed.append(count)
    assert observed == PUBLISHED
    print("Direct full-period checks agree with the triple test and A334831:", observed)

    for schedule in ((1,1,1),(0,1),(0,0,1)):
        params = (1,0,0)
        family = {"0"}
        for index in schedule:
            family = {
                "".join(image) for word in family
                for image in product(*(THETA[index][int(c)] for c in word))
            }
            params = update(params,index)
        z,o,e = params
        assert len(family) == 2**e
        assert all(w.count("0")==z and w.count("1")==o and cyclic(w) for w in family)
        print(f"Schedule {schedule}: {len(family)} cyclic words of length {z+o}")

    # Certify the simple decimal lower bound B > 1.17229 without transcendental arithmetic.
    # r=(3*sqrt(6)+5)/(13*sqrt(6)+22) > 22934/100000 iff 1858*sqrt(6)>4548.
    assert 1858**2*6 > 4548**2
    assert 2**22934 * 100000**100000 > 117229**100000
    print("Certified closed-form base greater than 1.17229.")


if __name__=="__main__":
    main()
