"""Check the closed form behind the finite bound and the self-contained pairing recursion."""

def extend(pairs):
    h = len(pairs)
    y = 2*h + 1
    return pairs + [(4*h+1-i, 4*h+2+(i+h) % y) for i in range(y)]


def weight(x, d):
    if d <= 5*x + 3:
        return 3*max(d, x) - 13*x - 6
    return max(26*x + 12 - 3*d, 5*x + 3)


if __name__ == "__main__":
    pairs = [(1, 2)]
    for _ in range(9):
        h = len(pairs)
        assert {b-a for a, b in pairs} == set(range(1, h+1))
        assert {p for pair in pairs for p in pair} == set(range(1, 2*h+1))
        pairs = extend(pairs)
    for x in range(1, 257):
        assert sum(weight(x, d) for d in range(1, 9*x+4)) == -9*x
    print("Verified nine recursive pairings and the finite weight sum for x=1 through 256.")
