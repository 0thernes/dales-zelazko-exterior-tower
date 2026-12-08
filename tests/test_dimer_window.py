"""Recover finite window spaces directly by contraction of signed block powers."""

import itertools
import json
import math
import subprocess
import sys
import unittest
from collections import Counter
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from verify import orthogonalize

from dimer_window import diagonal_census


def contraction_census(permutation, signs, n):
    d = len(permutation)
    rows = []
    for offset in range(2):
        pairs = (offset + n + 1) // 2
        contexts = {}
        for indices in itertools.product(range(d), repeat=pairs):
            word = tuple(c for a in indices for c in (a, permutation[a]))
            context = word[:offset], word[offset + n:]
            index = 0
            for letter in word[offset:offset + n]:
                index = d * index + letter
            row = contexts.setdefault(context, {})
            row[index] = row.get(index, 0) + math.prod(signs[a] for a in indices)
        rows.extend(contexts.values())
    diagonals = Counter()
    for row, norm in orthogonalize(rows):
        for i, value in row.items():
            diagonals[i] += F(value * value, norm)
    counts = Counter(diagonals.values())
    counts[F(0)] += d**n - len(diagonals)
    return {v: c for v, c in counts.items() if c}


class DimerChecks(unittest.TestCase):
    def test_census_requires_discrete_dimensions(self):
        for d, n in [(2.5, 1), (2, 1.5)]:
            with self.subTest(d=d, n=n), self.assertRaises(TypeError):
                diagonal_census(d, n)

    def test_large_census_cli_preserves_rationals_and_counts(self):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "src" / "dimer_window.py"), "--length", "15000"],
            cwd=ROOT.parent, capture_output=True, text=True, check=True,
        )
        counts = json.loads(result.stdout, parse_int=lambda text: int(Decimal(text)))
        exact = {}
        for label, count in counts.items():
            numerator, _, denominator = label.partition("/")
            exact[F(int(Decimal(numerator)), int(Decimal(denominator or "1")))] = count
        self.assertEqual(exact, diagonal_census(2, 15000))

    def test_direct_contractions(self):
        for d, limit in [(2, 12), (3, 8), (4, 6), (5, 5)]:
            for permutation in [list(range(d)), list(range(1, d)) + [0]]:
                signs = [(-1)**i for i in range(d)]
                for n in range(1, limit + 1):
                    with self.subTest(d=d, n=n, permutation=permutation):
                        self.assertEqual(diagonal_census(d, n), contraction_census(permutation, signs, n))

    def test_large_lengths_and_trace(self):
        for d in (2, 3, 7, 35):
            for n in (1, 2, 3, 4, 101, 102, 1001, 1002):
                values = diagonal_census(d, n)
                rank = d**n if n <= 2 else (2*d if n % 2 else d*d + 1)
                self.assertEqual(sum(values.values()), d**n)
                self.assertEqual(sum(v * count for v, count in values.items()), rank)
        for d, n in [(1, 2), (2, 0)]:
            with self.assertRaises(ValueError):
                diagonal_census(d, n)


if __name__ == "__main__":
    unittest.main()
