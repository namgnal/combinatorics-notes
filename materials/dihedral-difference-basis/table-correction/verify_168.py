"""Verify the order-168 difference basis using the group law only."""
rotations = (0, 12, 24, 36, 48, 60, 72)
reflections = (0, 1, 7, 8, 16, 23, 51, 53, 58, 74, 78, 81)
basis = [(r, 0) for r in rotations] + [(r, 1) for r in reflections]


def multiply(x, y):
    i, flip = x
    j, other_flip = y
    return (i + (-1)**flip * j) % 84, (flip+other_flip) % 2


def inverse(x):
    i, flip = x
    return (-(-1)**flip * i) % 84, flip


quotients = {multiply(x, inverse(y)) for x in basis for y in basis}
expected = {(i, flip) for i in range(84) for flip in (0, 1)}
if len(set(basis)) != 19 or quotients != expected:
    raise RuntimeError("failed to cover the group")
print("19 distinct elements, 361 quotients, all 168 group elements covered.")
