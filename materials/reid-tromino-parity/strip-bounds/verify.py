"""Build and verify the width-22 entropy certificate with Python and a C++17 compiler."""
import argparse
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


def direct_transitions(width, p=None, q=None):
    """Enumerate individual geometric tiles and boundary fragments from the first empty cell."""
    full = (1 << width) - 1
    result = {}
    for incoming in range(1 << width):
        outputs = Counter()

        def fill(current, next_column, weight_difference):
            if current == full:
                coefficient = 1
                if p is not None:
                    coefficient = p**(2+weight_difference) * q**(2-weight_difference)
                outputs[next_column] += coefficient
                return
            bit = (full ^ current) & -(full ^ current)
            if p is not None and bit in (1, 1 << (width-1)):
                fill(current | bit, next_column, weight_difference + 1)
                if not bit & next_column:
                    fill(current | bit, next_column | bit, weight_difference - 1)
            for neighbor in (bit >> 1, bit << 1):
                if not neighbor or neighbor > full:
                    continue
                pair = bit | neighbor
                # One cell in the present column and two in the next one.
                if not next_column & pair:
                    fill(current | bit, next_column | pair, weight_difference)
                # Two in the present column and one in the next one.
                if not current & neighbor:
                    for tip in (bit, neighbor):
                        if not next_column & tip:
                            fill(current | pair, next_column | tip, weight_difference)

        fill(incoming, 0, 0)
        result.update({(incoming, out): value for out, value in outputs.items()})
    return result


def run(binary, *args):
    return subprocess.check_output([binary, *map(str, args)], text=True)


def check_geometry(binary):
    for width in range(2, 8):
        for weights in ((), (1, 1), (2, 3), (13, 20)):
            mode = "cut-matrix" if weights else "closed-matrix"
            entries = {}
            for line in run(binary, mode, width, *weights).splitlines():
                initial, final, val = map(int, line.split())
                entries[initial, final] = val
            expected = direct_transitions(width, *weights)
            if entries != expected:
                raise ValueError(f"Geometric transition mismatch at width {width}, {weights}")
    print("Geometric enumeration agrees in every matrix entry at widths 2 through 7.", flush=True)


def exponential_bounds(x, degree=100):
    """Positive Taylor series with a geometric majorant for the remaining terms."""
    term = total = Fraction(1)
    for j in range(1, degree+1):
        term *= x/j
        total += term
    first_omitted = term*x/(degree+1)
    return total, total + first_omitted/(1-x/(degree+2))


def full_run(binary):
    # Lower uses the raw printed coordinate fraction to expose exact reproduction.
    numerator, denominator, shift = map(int, run(binary, "lower", 22, 24).split())
    if (numerator, denominator, shift) != (4456079583, 4267151850, 24):
        raise ValueError("Unexpected lower certificate")
    print(f"Lower ratio: 2^{shift} * {numerator} / {denominator}", flush=True)
    maximum, scale = map(int, run(binary, "upper", 22, 20, 13, 20).split())
    if (maximum, scale) != (58162192, 67600):
        raise ValueError("Unexpected upper certificate")
    print(f"Upper ratio: {maximum} / {scale}", flush=True)
    lower_display = Fraction("0.25270")
    upper_display = Fraction("0.30716")
    if not (exponential_bounds(66*lower_display)[1] < Fraction(numerator << shift, denominator)
            and Fraction(maximum, scale) < exponential_bounds(22*upper_display)[0]):
        raise ValueError("Rounded endpoints fail outward rational Taylor bounds")
    with localcontext() as context:
        context.prec = 35
        lower = (Decimal(numerator << shift) / denominator).ln() / 66
        upper = (Decimal(maximum) / scale).ln() / 22
    print(f"Entropy endpoints (numerical display): {lower} and {upper}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--geometry-only", action="store_true",
                        help="Check the small-width transition matrices only")
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        binary = Path(tmp) / "strip-entropy"
        source = Path(__file__).with_name("strip_entropy.cpp")
        subprocess.run(["c++", "-O3", "-std=c++17", "-Wall", "-Wextra", str(source), "-o", str(binary)],
                       check=True)
        check_geometry(binary)
        if not args.geometry_only:
            full_run(binary)
