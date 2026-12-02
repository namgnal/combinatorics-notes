"""Verify whole sequences by testing the signed sums of two disjoint halves."""

import json
from pathlib import Path


def signed_sums(terms, moduli):
    origin = (0,) * len(moduli)
    sums = {origin}
    for term in terms:
        # A fresh nonempty signed zero sum appears exactly if ±term is in sums.
        assert term not in sums
        next_sums = set(sums)
        for point in sums:
            for sign in (-1, 1):
                next_sums.add(tuple((a + sign*b) % n for a, b, n in zip(point, term, moduli)))
        sums = next_sums
    return sums


def verify(blocks):
    r = sum(block["ternary_rank"] for block in blocks)
    s = sum(block["quinary_rank"] for block in blocks)
    moduli = (3,)*r + (5,)*s
    terms = []
    a, b = 0, r
    for block in blocks:
        u, v = block["ternary_rank"], block["quinary_rank"]
        for row in block["terms"]:
            term = [0] * (r+s)
            term[a:a+u], term[b:b+v] = row[:u], row[u:]
            terms.append(tuple(term))
        a += u
        b += v
    split = len(terms)//2
    left = signed_sums(terms[:split], moduli)
    right = signed_sums(terms[split:], moduli)
    # Both sums are closed under negation; internal relations were ruled out above.
    assert left & right == {(0,)*len(moduli)}
    print(f"Verified full signed sequence of length {len(terms)} in C3^{r} x C5^{s}.")


if __name__ == "__main__":
    a, b, c, five = json.loads(Path(__file__).with_name("rank-blocks.json").read_text())
    verify([c, five])
    verify([a, b, five])
    verify([c, five, five, five, five])
