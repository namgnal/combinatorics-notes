"""Verify full modular queen transversals at side 12 and dimensions 3, 4, 5."""
from itertools import combinations, product
from pathlib import Path


def verify(dimension, words):
    board = [tuple(int(a, 12) for a in word) for word in words.split()]
    expected = set(product(range(4), repeat=dimension))
    residues = {tuple(x % 4 for x in point) for point in board}
    if len(board) != 4 ** dimension or residues != expected:
        raise ValueError("The witness does not meet every residue class exactly once")

    # Two points attack if all nonzero coordinate displacements equal ±t.
    for x, y in combinations(board, 2):
        distances = {(min((a-b) % 12, (b-a) % 12)) for a, b in zip(x, y) if a != b}
        if len(distances) < 2:
            raise ValueError(f"Attack between {x} and {y}")
    pairs = len(board) * (len(board) - 1) // 2
    print(f"Side 12, dimension {dimension}: {len(board)} queens, {pairs} pairs checked")


if __name__ == "__main__":
    sections = Path(__file__).with_name("side12_words.txt").read_text().splitlines()
    if len(sections) != 3:
        raise ValueError("Three dimension sections are required")
    for dimension, words in enumerate(sections, start=3):
        verify(dimension, words)
