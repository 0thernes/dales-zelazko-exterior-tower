"""Independent controls for the rational Jensen certificate."""

import sys
import unittest
from fractions import Fraction
from math import factorial
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_jensen_limit as jensen


class JensenCertificate(unittest.TestCase):
    def test_outward_fixed_point_on_both_sides_of_zero(self):
        for places in (0, 1, 2, 4):
            step = Fraction(1, 10**places)
            for numerator in range(-33, 34):
                value = Fraction(numerator, 8)
                with self.subTest(places=places, value=value):
                    lo = jensen.decimal_endpoint(value, places, upward=False)
                    hi = jensen.decimal_endpoint(value, places, upward=True)
                    self.assertLessEqual(Fraction(lo), value)
                    self.assertLessEqual(value, Fraction(hi))
                    self.assertLess(value - Fraction(lo), step)
                    self.assertLess(Fraction(hi) - value, step)
                    for text in (lo, hi):
                        self.assertEqual(len(text.partition(".")[2]), places)
        with self.assertRaises(ValueError):
            jensen.decimal_endpoint(Fraction(1, 8), -1, upward=True)

    def test_moments_by_eulerian_ascent_recurrence(self):
        # A(m,k) counts permutations of m symbols with k ascents. Inserting
        # the new largest symbol gives this positive recurrence. The central
        # density numerator equals A(2n-1,n-1) by Euler's explicit formula.
        previous = [1]
        for m in range(1, 64):
            row = [(k + 1) * (previous[k] if k < len(previous) else 0)
                   + ((m - k) * previous[k - 1] if k else 0)
                   for k in range(m)]
            if m % 2:
                n = (m + 1) // 2
                self.assertEqual(jensen.sinc_moment(n), Fraction(row[n - 1], 2 * factorial(m)))
            previous = row

    def test_publication_guard_rejects_a_displaced_or_overwide_interval(self):
        for lo, hi in (("0.75", "0.76"), ("0.77565367", "0.77566073"),
                       ("0.77565368", "0.77566074")):
            with self.subTest(lo=lo, hi=hi), patch.object(
                jensen, "enclosure", return_value=(Fraction(lo), Fraction(hi))
            ), self.assertRaisesRegex(ArithmeticError, "published Jensen interval"):
                jensen.main()


if __name__ == "__main__":
    unittest.main()
