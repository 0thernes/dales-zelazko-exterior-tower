"""Boundary cases for the exact word-projection oracles."""

import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from singlet_check import maximum, projection
from verify import orthogonalize


class ProjectionDomains(unittest.TestCase):
    def test_explicit_sparse_zeros_do_not_enlarge_the_span(self):
        self.assertEqual(orthogonalize([{}, {0: 0}, {2: 0, 5: 0}]), [])
        rows = [{0: 0}, {2: -3, 5: 0}, {2: 6}, {5: 1}]
        self.assertEqual(orthogonalize(rows), [({2: -3}, 9), ({5: 1}, 1)])

    def test_only_words_of_the_given_length_are_accepted(self):
        for length, word in [(0, 0), (-1, 0), (1, 2), (1, 50), (2, -1), (8, 511)]:
            with self.subTest(length=length, word=word), self.assertRaises(ValueError):
                projection(length, word)
        for length in [-1, 0]:
            with self.assertRaises(ValueError):
                maximum(length)
        self.assertEqual(projection(1, 1), Fraction(1))
        self.assertEqual(maximum(1), Fraction(1))
        for length, word in [(1.5, 0), (2, 1.5)]:
            with self.assertRaises(TypeError):
                projection(length, word)
