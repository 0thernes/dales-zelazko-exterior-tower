"""Exact rational arithmetic at the affine Gram verifier boundary."""

import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_affine_gram import determinant, log_bounds


class AffineArithmetic(unittest.TestCase):
    def test_nearly_singular_integer_matrix(self):
        n = 10**35
        rows = [[n, n - 1], [n + 1, n]]
        self.assertEqual(determinant(rows), 1)
        self.assertEqual(determinant(rows[::-1]), -1)
        with self.assertRaises(ValueError):
            determinant([[1, 0]])

    def test_rational_log_enclosures(self):
        lo, hi = log_bounds(2)
        self.assertIsInstance(lo, Fraction)
        self.assertIsInstance(hi, Fraction)
        self.assertTrue(Fraction(69, 100) < lo < hi < Fraction(7, 10))
        self.assertEqual(log_bounds(Fraction(1, 2)), (-hi, -lo))
        for value, terms in [(0, 1), (-2, 1), (2, 0)]:
            with self.assertRaises(ValueError):
                log_bounds(value, terms)


if __name__ == "__main__":
    unittest.main()
