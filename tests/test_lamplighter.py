"""Exact checks of wrapped lamp products and finite exterior cutoffs."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_lamplighter import (
    check_fourier,
    check_periodic_indices,
    product_coefficients,
)


class LamplighterChecks(unittest.TestCase):
    def test_wrapped_lamps(self):
        self.assertEqual(product_coefficients((0, 1), 1), {})
        self.assertEqual(product_coefficients((1, 1), 1), {(0, 0): 2, (1, 0): -2})
        self.assertEqual(
            product_coefficients((0, 1), 2),
            {(0, 0): 1, (1, 0): 1, (2, 0): -1, (3, 0): -1},
        )

    def test_exhaustive_fourier_rows(self):
        report = check_fourier()
        words = [2 ** (m + 3) - 1 for m in range(1, 6)]
        self.assertEqual(report["word_products"], sum(words))
        self.assertEqual(
            report["character_rows"], sum(w * 2**m for m, w in enumerate(words, 1))
        )
        self.assertGreater(report["zero_products"], 0)

    def test_periodic_placement(self):
        self.assertEqual(
            check_periodic_indices(),
            [
                [1, 2, 1, 3],
                [2, 3, 1, 7],
                [2, 3, 2, 7],
                [3, 4, 1, 11],
                [3, 4, 2, 17],
                [3, 4, 3, 11],
            ],
        )


if __name__ == "__main__":
    unittest.main()
