"""Exercise the Gram verifier on exact integers and in optimized Python."""

import subprocess
import sys
import unittest
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_affine_gram import determinant, log_bounds


class GramVerifier(unittest.TestCase):
    def test_large_integer_determinant(self):
        n = 2**54
        value = determinant([[n + 1, n], [n, n - 1]])
        self.assertIsInstance(value, Fraction)
        self.assertEqual(value, -1)
        large = 10**35
        rows = [[large, large - 1], [large + 1, large]]
        self.assertEqual(determinant(rows), 1)
        self.assertEqual(determinant(rows[::-1]), -1)
        with self.assertRaises(ValueError):
            determinant([[2, 4]])

    def test_integer_log_argument(self):
        lower, upper = log_bounds(2, 40)
        self.assertIsInstance(lower, Fraction)
        self.assertIsInstance(upper, Fraction)
        self.assertTrue(Fraction(69, 100) < lower < upper < Fraction(7, 10))
        with localcontext() as context:
            context.prec = 100
            reference = Decimal(2).ln()
            self.assertLess(Decimal(lower.numerator) / lower.denominator, reference)
            self.assertGreater(Decimal(upper.numerator) / upper.denominator, reference)
        self.assertEqual(log_bounds(Fraction(1, 2), 40), (-upper, -lower))
        for value, terms in [(0, 1), (-2, 1), (2, 0)]:
            with self.assertRaises(ValueError):
                log_bounds(value, terms)

    def test_optimized_import_rejects_incorrect_gram(self):
        probe = ("import check_affine_gram as gram; "
                 "gram.determinant = lambda matrix: 0; gram.check_trial(4)")
        run = subprocess.run([sys.executable, "-B", "-O", "-c", probe],
                             cwd=ROOT / "tools", check=False, capture_output=True, text=True)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("trial Gram determinant differs", run.stderr)


if __name__ == "__main__":
    unittest.main()
