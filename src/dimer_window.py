"""Exact projector-diagonal census of all windows of a uniform two-site block."""

import argparse
from collections import Counter
from decimal import Decimal
from fractions import Fraction as F
from operator import index

if __package__:
    from .exact_json import format_record
else:
    from exact_json import format_record


def diagonal_census(d, n):
    """Map each squared coordinate projection to its exact multiplicity."""
    d, n = index(d), index(n)
    if d < 2 or n < 1:
        raise ValueError("the alphabet must have at least two letters and length must be positive")
    if n <= 2:
        return {F(1): d**n}
    counts = Counter()
    if n % 2:
        x = d ** (n // 2)
        counts[F(2, x + 1)] += d
        counts[F(x, x*x - 1)] += 2*d*(x - 1)
        counts[F(0)] += d**n - 2*d*x + d
    else:
        x = d ** (n // 2 - 1)
        counts[F((d + 1)*x + d - 1, d*x*(x + 1))] += d
        counts[F(1, x) + F(1, d*x*(x*x - 1))] += d*(x - 1)
        counts[F(x, d*(x*x - 1))] += d*(x - 1)
        counts[F(1, x)] += d*(d - 1)*x
        counts[F(0)] += d**n - d*(d + 1)*x + d
    return {value: count for value, count in counts.items() if count}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alphabet", type=int, default=2)
    parser.add_argument("--length", type=int, default=12)
    args = parser.parse_args()
    try:
        counts = diagonal_census(args.alphabet, args.length)
    except ValueError as error:
        parser.error(str(error))
    # Decimal(int) gives the full decimal expansion of our computed integers,
    # including when Python's configurable int-to-string limit is in effect.
    entries = {}
    for value, count in sorted(counts.items()):
        label = str(Decimal(value.numerator))
        if value.denominator != 1:
            label += "/" + str(Decimal(value.denominator))
        entries[label] = count
    print(format_record(entries))


if __name__ == "__main__":
    main()
