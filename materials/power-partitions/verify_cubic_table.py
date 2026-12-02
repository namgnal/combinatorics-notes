"""Compare the published rows with independent integer generating-function counts."""

from heapq import heappop, heappush
from pathlib import Path


def cubic_counts(limit):
    # x F'(x)/F(x) has coefficient sum_{j^3 | t} j^3 at positive t.
    divisors = [0] * (limit + 1)
    base = 1
    while base**3 <= limit:
        cube = base**3
        for multiple in range(cube, limit + 1, cube):
            divisors[multiple] += cube
        base += 1
    counts = [1]
    for n in range(1, limit + 1):
        numerator = sum(divisors[i] * counts[n - i] for i in range(1, n + 1))
        value, remainder = divmod(numerator, n)
        assert remainder == 0
        counts.append(value)
    return counts


def read_table():
    entries = {}
    for line in Path(__file__).with_name("CUBES.md").read_text().splitlines():
        fields = [part.strip() for part in line.strip("|").split("|")]
        if len(fields) != 3 or not fields[0].isdigit():
            continue
        m = int(fields[0])
        for sign, column in zip((-1, 0), fields[1:]):
            if column != "—":
                for entry in column.split(","):
                    pair = m, int(entry)
                    assert pair not in entries and pair[0] <= pair[1]
                    entries[pair] = sign
    return entries


def residue_minima():
    distances = [0] + [float("inf")] * 7
    queue = [(0, 0)]
    while queue:
        weight, residue = heappop(queue)
        if weight != distances[residue]:
            continue
        for part in (27, 125):
            new_weight = weight + part
            target = new_weight % 8
            if new_weight < distances[target]:
                distances[target] = new_weight
                heappush(queue, (new_weight, target))
    return distances


if __name__ == "__main__":
    bound = 200
    counts = cubic_counts(2 * bound)
    table = read_table()
    residues = residue_minima()
    assert list(table.values()).count(-1) == 16 and list(table.values()).count(0) == 37
    assert residues == [0, 81, 162, 27, 108, 125, 54, 135]
    assert all(8 <= m <= n <= bound for m, n in table)
    for m in range(1, bound + 1):
        for n in range(m, bound + 1):
            diff = counts[m] * counts[n] - counts[m + n]
            actual = (diff > 0) - (diff < 0)
            if m < 8:
                predicted = -int(any(t >= residues[t % 8] for t in range(n + 1, n + m + 1)))
            else:
                predicted = table.get((m, n), 1)
            assert predicted == actual, (m, n, predicted, actual)
    print("Verified 20,100 cubic pairs, all 53 table exceptions and all eight residue minima.")
