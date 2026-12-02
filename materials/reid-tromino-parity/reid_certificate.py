"""Verify exact transfer-vector certificates for Conjecture B of Reid (2008).

A Python integer represents an F2 vector indexed by row-occupancy masks.
There are 2**width coordinates. Bit operations parallelize independent
coordinates; the block shifts never approximate or hash any state.
"""
from argparse import ArgumentParser
from functools import cache, reduce
from operator import xor

# Exponents of a monic P with P(M_width)e_empty = 0 over F2.
RELATIONS = {
    10: (5, 11),
    12: (4, 8),
    20: (10, 16, 40, 58, 64, 76, 82, 88, 94, 100),
    24: (34, 40, 42, 52, 58, 60, 64, 72, 78, 80, 82, 84, 92, 94, 96, 98, 100, 106, 108, 112),
}


def selector(width, column, length, pattern):
    """Packed ones for profiles whose chosen block equals the given pattern."""
    run = 1 << column
    mask = ((1 << run) - 1) << (pattern * run)
    period = run << length
    while period < 1 << width:
        mask |= mask << period
        period *= 2
    return mask


class Transfer:
    def __init__(self, width):
        self.width = width
        self.occupied = [selector(width, j, 1, 1) for j in range(width)]
        self.pairs = [[selector(width, j, 2, p) for p in (0, 1, 2)]
                      for j in range(width - 1)]

    def __call__(self, v):
        # A row transition parses the two-row strip left to right. An incoming
        # occupied cell can be skipped. An L tile consumes two columns with
        # one of four input/output pairs. A full 2 x 3 block has two fillings
        # and contributes zero modulo two. See Reid (2008), Fig. 4.1.
        current, after_next = v, 0
        for col in range(self.width):
            shift = 1 << col
            next_column = after_next ^ ((current & self.occupied[col]) >> shift)
            if col + 1 < self.width:
                empty, left, right = self.pairs[col]
                blank = current & empty
                after_next = ((blank << shift) ^ (blank << (2 * shift))
                              ^ ((current & left) << (2 * shift))
                              ^ ((current & right) << shift))
            current = next_column
        return current


def project_initial(width, m, exponents, reverse):
    """Verify the full-vector identity and retain only interface coordinates."""
    transfer = Transfer(width)
    v = 1
    residual = 0
    projected = []
    size = 1 << m
    low = (1 << size) - 1
    for n in range(exponents[-1] + 1):
        if n in exponents:
            residual ^= v
        if n < exponents[-1]:
            interface = v & low
            if reverse:
                # The two sets of squares on the gluing row are complements.
                interface = int(format(interface, f'0{size}b')[::-1], 2)
            projected.append(interface)
            v = transfer(v)
    if residual:
        raise ValueError(f'width {width} polynomial identity failed')
    return projected


def extend(vectors, exponents, last):
    degree = exponents[-1]
    while len(vectors) <= last:
        shift = len(vectors) - degree
        vectors.append(reduce(xor, (vectors[shift + i] for i in exponents[:-1]), 0))


def direct_count(m, n):
    """Exact cover of the whole shape, independent of row profiles."""
    cells = {(r, c) for r in range(2*n)
             for c in range(m if r < n else 2*m)}
    cells_to_bit = {cell: 1 << i for i, cell in enumerate(sorted(cells))}
    by_cell = [[] for _ in cells]
    for r in range(2*n-1):
        for c in range(2*m-1):
            square = [(r, c), (r+1, c), (r, c+1), (r+1, c+1)]
            for omit in range(4):
                tile = square[:omit] + square[omit+1:]
                if all(cell in cells for cell in tile):
                    mask = sum(cells_to_bit[cell] for cell in tile)
                    for cell in tile:
                        by_cell[cells_to_bit[cell].bit_length()-1].append(mask)

    @cache
    def count(unfilled):
        if not unfilled:
            return 1
        pos = (unfilled & -unfilled).bit_length() - 1
        return sum(count(unfilled ^ tile) for tile in by_cell[pos]
                   if (unfilled & tile) == tile)
    return count((1 << len(cells)) - 1)


def check_controls():
    for (m,n), known in { (1,1):1, (2,2):1, (2,3):8,
                          (3,3):4, (4,3):72, (4,4):409 }.items():
        a = b = 1
        narrow, wide = Transfer(m), Transfer(2*m)
        for _ in range(n-1):
            a = narrow(a)
        for _ in range(n):
            b = wide(b)
        size = 1 << m
        parity = sum((a >> i) & (b >> (size-1-i)) & 1 for i in range(size)) % 2
        if direct_count(m,n) != known or parity != known % 2:
            raise ValueError(f'exact-cover or parity control failed for {(m,n)}')
    print('Six published positive and even/odd controls passed by exact cover and gluing.')


def check(m):
    narrow, wide = RELATIONS[m], RELATIONS[2*m]
    length = narrow[-1] * wide[-1]
    first = project_initial(m, m, narrow, False)
    second = project_initial(2*m, m, wide, True)
    extend(first, narrow, length - 1)
    extend(second, wide, length)
    odd = [n for n in range(1, length + 1)
           if (first[n-1] & second[n]).bit_count() % 2]
    if odd:
        raise ValueError(f'odd tilings at {odd}')
    print(f'm={m}: width {m} and {2*m} full-vector identities hold; '
          f'all {length} consecutive parities vanish. T({m},n) is even for every n >= 1.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('widths', nargs='*', type=int, default=[10, 12])
    widths = parser.parse_args().widths
    check_controls()
    for m in widths:
        check(m)
