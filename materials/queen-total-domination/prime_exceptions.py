"""Finite witnesses for the primes left by the fixed character-label test."""
EVEN_SEEDS_17 = ((3, 5), (6, 7))

ODD_TEMPLATE = {
    13: ((15, 20), (3, 4), (16, 24)),
    37: ((39, 68), (53, 26), (32, 62)),
    61: ((63, 116), (77, 74), (8, 34)),
    73: ((5, 58), (25, 144), (52, 126)),
    97: ((5, 82), (43, 162), (28, 130)),
    109: ((115, 176), (37, 138), (110, 100)),
    193: ((5, 178), (25, 118), (318, 202)),
    241: ((7, 220), (49, 94), (248, 398)),
    277: ((5, 534), (71, 270), (402, 476)),
    337: ((347, 644), (437, 374), (100, 422)),
    349: ((351, 692), (365, 650), (16, 570)),
    421: ((423, 836), (437, 794), (16, 634)),
    433: ((5, 846), (625, 196), (94, 624)),
    541: ((543, 1076), (557, 1034), (32, 506)),
    577: ((5, 562), (25, 502), (240, 868)),
}


def orbit(m,r,c):
    r=min(r%m,-r%m)
    c=min(c%m,-c%m)
    return [(r,c),(c,m-r),(m-r,m-c),(m-c,r)]


if __name__=='__main__':
    from prime_patterns import check

    check(17, [point for r,c in EVEN_SEEDS_17 for point in orbit(17,r,c)])
    for p,seeds in ODD_TEMPLATE.items():
        m=2*p
        sixth={pow(x,6,p) for x in range(1,p)}
        holes=[(p,p)]
        for u in sixth:
            if u>p-u: continue
            multiplier=u if u%2 else p+u
            for r,c in seeds:
                holes.extend(orbit(m,r*multiplier,c*multiplier))
        check(m,holes)
    print("Direct geometry verified for the one even-order and fifteen odd-order exceptions.")
