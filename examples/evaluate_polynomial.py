"""Construct a nonzero evaluation in the exterior tower of any rational complex polynomial.

Each JSON list entry is {"word": ["X", ...], "real": q, "imag": r}. The empty
word denotes the unit. Components default to zero; use integers or rational
strings. Like words combine before choosing a tower stage. The output encodes
the substitution and the exact squared Euclidean norm in each homogeneous
degree. Multiply each square root by exp(g(raw_degree)) and sum for the norm
in the weighted Banach completion. See paper/pi-maximal-ideals.pdf, Section 5.
"""

import argparse
import json
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from exact_json import format_rational


def rational(value):
    if type(value) is not int and not isinstance(value, str):
        raise ValueError("coefficients must be integers or rational strings")
    try:
        if isinstance(value, str) and "/" in value:
            numerator, denominator = value.split("/")
            return Fraction(Decimal(numerator.strip())) / Fraction(Decimal(denominator.strip()))
        return Fraction(Decimal(value))
    except (ValueError, InvalidOperation, OverflowError, ZeroDivisionError) as err:
        raise ValueError(f"invalid rational coefficient {value!r}") from err


def evaluate(terms):
    if not isinstance(terms, list):
        raise TypeError("the polynomial must be a list of terms")
    coefficients = {}
    for term in terms:
        if not isinstance(term, dict) or set(term) - {"word", "real", "imag"}:
            raise ValueError("each term must use word, real and imag fields")
        word = term.get("word")
        if not isinstance(word, list) or any(not isinstance(x, str) or not x for x in word):
            raise ValueError("word must be a list of nonempty variable names")
        if "real" not in term and "imag" not in term:
            raise ValueError("a term needs at least one coefficient component")
        word = tuple(word)
        a, b = coefficients.get(word, (0, 0))
        coefficients[word] = a + rational(term.get("real", 0)), b + rational(term.get("imag", 0))
    coefficients = {w: c for w, c in coefficients.items() if c != (0, 0)}
    if not coefficients:
        return {"zero_polynomial": True, "homogeneous_norms": []}

    names = sorted({x for word in coefficients for x in word})
    degree = max(map(len, coefficients))
    # Fix the admissible first multiplier m1=128. The first raw packet has
    # width 1024. Stage-one vectors are normalized wedges of k distinct
    # packets from an alphabet of k^2; the next packet length exceeds L1.
    k = 1 << 512
    if len(names) <= 2 and degree <= 1024:
        width = 1
        assignment = {"stage": 0, "bits": {x: i for i, x in enumerate(names)}}
    else:
        width = k * 1024
        if len(names) > k*k-k+1 or degree > width:
            raise ValueError("input exceeds the proved range of this two-stage construction")
        assignment = {
            "stage": 1,
            "common_packet_indices_inclusive": ["0", str(k - 2)],
            "additional_packet_index": {x: str(k - 1 + i) for i, x in enumerate(names)},
            "basis": "normalized alternating tensor of the listed 1024-bit packets, in ascending order",
        }
    square_sums = defaultdict(Fraction)
    for word, (a, b) in coefficients.items():
        square_sums[len(word)] += a*a + b*b
    return {
        "zero_polynomial": False,
        "first_multiplier": 128,
        "substitution": assignment,
        "distinct_monomials": len(coefficients),
        "homogeneous_norms": [
            {"word_degree": n, "raw_degree": str(n*width), "squared_unweighted_norm": format_rational(norm)}
            for n, norm in sorted(square_sums.items())
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="UTF-8 JSON file, or - for standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        certificate = evaluate(json.loads(raw, parse_int=lambda token: int(Decimal(token))))
    except (OSError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(certificate, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
