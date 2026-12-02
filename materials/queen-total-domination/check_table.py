"""Replay witnesses and compare the overlapping optima from the two searches."""
import argparse
import re
from pathlib import Path
from construct import check


def results(path):
    rows = {}
    for line in path.read_text().splitlines():
        m = re.match(r'^(\d+)[ ,](\d+)[ ,](\d+)[ ,]', line)
        if m is None:
            raise ValueError(f"invalid record in {path}")
        n,h,total = map(int,m.groups())
        holes = [tuple(map(int,p)) for p in re.findall(r'\((\d+),\s*(\d+)\)',line)]
        assert n not in rows and len(set(holes))==len(holes)==h
        assert all(0 <= v < n for point in holes for v in point)
        assert total == n*n-h
        check(n,holes)
        rows[n] = h
    return rows


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('python_result',type=Path)
    p.add_argument('cpp_result',type=Path)
    args=p.parse_args()
    python=results(args.python_result)
    cpp=results(args.cpp_result)
    overlap=sorted(python.keys() & cpp.keys())
    assert overlap and all(python[n]==cpp[n] for n in overlap)
    known={2:1,3:1,4:2,5:2,6:2,7:2,8:2}
    for table in (python,cpp):
        assert all(table[n]==h for n,h in known.items())
    print(f"All witness sets replayed, independently optimized counts agree at n={overlap}.")
