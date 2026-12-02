"""Two finite nonexistence searches and the order-135 quotient multiplicities."""

from itertools import product


def exclude_length(moduli, target):
    elements = list(product(*(range(m) for m in moduli)))
    index = {x: i for i, x in enumerate(elements)}
    candidates = [x for x in elements[1:] if x <= tuple(-v % m for v, m in zip(x, moduli))]

    # Translating a set of elements permutes its membership bits. Group bits
    # whose destinations have the same displacement to apply the map in bulk.
    translations = []
    for candidate in candidates:
        blocks = {}
        for i, x in enumerate(elements):
            y = tuple((v + c) % m for v, c, m in zip(x, candidate, moduli))
            displacement = index[y] - i
            blocks[displacement] = blocks.get(displacement, 0) | (1 << i)
        translations.append(tuple(blocks.items()))

    counts = [0] * (target + 1)

    def extend(start, chosen, sums):
        counts[chosen] += 1
        if chosen == target:
            raise ValueError(f"found a dissociated sequence of length {target} in {moduli}")
        last = len(candidates) - (target - chosen)
        for j in range(start, last + 1):
            translated = 0
            for displacement, mask in translations[j]:
                chunk = sums & mask
                if displacement < 0:
                    translated |= chunk >> (-displacement)
                else:
                    translated |= chunk << displacement
            if not (translated & sums):
                extend(j + 1, chosen + 1, sums | translated)

    extend(0, 0, 1)
    return counts


def order_135():
    columns = [(1, 0), (0, 1), (1, 1)] * 2 + [(1, 2)]
    table = [[0] * 3 for _ in range(3)]
    for bits in product((0, 1), repeat=7):
        x, y = (sum(bit * col[j] for bit, col in zip(bits, columns)) % 3 for j in range(2))
        table[x][y] += 1
    if table != [[14, 16, 14], [12, 14, 14], [14, 14, 16]]:
        raise ValueError(table)
    return table


if __name__ == "__main__":
    for moduli in [(5, 15), (3, 3, 9)]:
        print(f"{moduli}, valid nodes by depth through length six: {exclude_length(moduli, 6)}")
    print(f"Order 135, numbers of subsets in the nine quotient fibres: {order_135()}")
