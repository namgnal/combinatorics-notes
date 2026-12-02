"""Verify D_104 directly in its group law, including all 256 ordered quotients."""
ROTATIONS = (0, 1, 9, 13, 16, 29, 40, 48)
REFLECTIONS = (0, 4, 10, 12, 26, 30, 36, 38)
basis = [(k, 0) for k in ROTATIONS] + [(k, 1) for k in REFLECTIONS]


def multiply(left, right):
    i, f = left
    j, g = right
    return (i + (-1)**f * j) % 52, (f + g) % 2


def inverse(x):
    i, f = x
    return (-(-1)**f * i) % 52, f


quotients = {multiply(x, inverse(y)) for x in basis for y in basis}
expected = {(i, f) for i in range(52) for f in (0, 1)}
if len(set(basis)) != 16 or quotients != expected:
    raise RuntimeError("incomplete difference basis")
print("16 distinct elements; 256 ordered quotients cover all 104 symmetries.")
