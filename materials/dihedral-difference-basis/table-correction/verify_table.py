"""Compare the reproduced minima with page 48, Table 2, and check the witnesses."""
from pathlib import Path

PUBLISHED = (
    2, 3, 4, 4, 5, 5, 6, 6, 7, 7,
    8, 7, 8, 8, 8, 9, 9, 9, 10, 9,
    10, 10, 11, 10, 11, 11, 12, 11, 12, 12,
    12, 12, 13, 13, 12, 13, 14, 14, 14, 14,
)


def main():
    table = Path(__file__).with_name("table_witnesses.txt").read_text().splitlines()
    if len(table) != len(PUBLISHED):
        raise ValueError("expected forty rows")
    for n, (row, published) in enumerate(zip(table, PUBLISHED), 1):
        modulus, size, a, b = row.split()
        if int(modulus) != n:
            raise ValueError(f"unexpected modulus {modulus} at row {n}")
        points = [(int(x), f) for f, part in enumerate((a, b)) for x in part.split(",")]
        actual = {((i - (-1)**(f+g)*j) % n, (f+g) % 2)
                  for i, f in points for j, g in points}
        expected = {(i, f) for i in range(n) for f in (0, 1)}
        if len(set(points)) != int(size) or actual != expected:
            raise ValueError(f"invalid witness at n={n}")
        if published != int(size):
            print(f"Group order {2*n}: Table 2 lists {published}; computed minimum {size}.")
    print("Checked forty group-law witnesses.")


if __name__ == "__main__":
    main()
