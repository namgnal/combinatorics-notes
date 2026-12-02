"""All finite checks in the power-partition threshold proof (unbounded parts)."""


def powers(exponent, upper, omitted=()):
    parts = []
    base = 1
    while base ** exponent <= upper:
        part = base ** exponent
        if part not in omitted:
            parts.append(part)
        base += 1
    return parts


def partitions(parts, upper):
    values = [0] * (upper + 1)
    values[0] = 1
    for part in parts:
        for weight in range(part, upper + 1):
            values[weight] += values[weight - part]
    return values


def check_range(values, pairs, description):
    pairs = list(pairs)
    margins = [(values[m] * values[n] - values[m+n], m, n) for m, n in pairs]
    margin, m, n = min(margins)
    if margin <= 0:
        raise ValueError((description, m, n, margin))
    print(f"{description}: {len(pairs)} pairs, minimum margin {margin} at ({m},{n})")
    return margin


if __name__ == "__main__":
    square = partitions(powers(2, 64), 64)
    short_square = partitions(powers(2, 64, (16,)), 64)
    cubic = partitions(powers(3, 64), 64)
    for m in range(8, 12):
        check_range(short_square, ((m, n) for n in range(m, m+4)),
                    f"Squares without 16, m={m}")
        check_range(square, ((m, n) for n in range(m, m+16)),
                    f"All squares, m={m}")
    check_range(cubic, ((m, n) for m in range(24, 32) for n in range(m, 32)),
                "All cubes, initial region")
    assert square[7] == 2 and square[14] == 6
    assert cubic[23] == 3 and cubic[46] == 9
