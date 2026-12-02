"""Verify the order-456 basis list in the dihedral group law."""
rotations = list(range(0, 228, 19))
reflections = (23, 24, 27, 38, 40, 70, 109, 117, 134, 140,
               162, 163, 167, 183, 207, 215, 218, 225, 227)
basis = [(r, 0) for r in rotations] + [(r, 1) for r in reflections]
# (r^i s^f)(r^j s^g)^-1 = r^(i - (-1)^(f+g) j) s^(f+g).
quotients = {((i - (-1)**(f+g)*j) % 228, (f+g) % 2)
             for i, f in basis for j, g in basis}
expected = {(i, f) for i in range(228) for f in (0, 1)}
if len(set(basis)) != 31 or quotients != expected:
    raise RuntimeError("failed to cover the group")
print("31 distinct elements, 961 quotients, all 456 group elements covered.")
