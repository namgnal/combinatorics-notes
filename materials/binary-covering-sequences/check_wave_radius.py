"""Direct Hamming-space oracle for the radius of circular words."""


def radius(cycle, dimension):
    window_words = []
    for start in range(len(cycle)):
        digits = (cycle[(start + j) % len(cycle)] for j in range(dimension))
        window_words.append(int("".join(digits), 2))
    return max(min((x ^ w).bit_count() for w in window_words)
               for x in range(1 << dimension))


def main():
    checks = 0
    for n in range(1, 15):
        for m in range(2, 21, 2):
            cycle = "0" * (m // 2) + "1" * (m // 2)
            expected = n // 2 - int(n % 2 == 0 and n % m != 0)
            assert radius(cycle, n) == expected, (cycle, n)
            checks += 1
    print("Direct exact square-wave radii verified:", checks)
    for n in range(2, 9, 2):
        feasible = []
        for m in range(1, 9):
            minimum_radius = min(radius(format(x, f"0{m}b"), n) for x in range(1 << m))
            if minimum_radius < n // 2:
                feasible.append(m)
        expected = next(m for m in range(2, n + 3, 2) if n % m)
        assert min(feasible) == expected
        print("dimension", n, "feasible circumferences through 8:", feasible)


if __name__ == "__main__":
    main()
