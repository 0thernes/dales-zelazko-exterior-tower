"""Finite controls for the affine representation and the product-vector bound."""

import itertools
import math
import unittest


class MatrixImages(unittest.TestCase):
    def test_truncated_word_shifts(self):
        for depth in range(1, 7):
            nodes = [w for n in range(depth + 1) for w in itertools.product((0, 1), repeat=n)]
            # Compose the two actual partial maps, including their truncated boundary.
            letters = [{w: (i,) + w for w in nodes if len(w) < depth} for i in (0, 1)]
            current = [{w: w for w in nodes}]
            for length in range(depth + 2):
                expected_domain = {w for w in nodes if len(w) + length <= depth}
                seen = set()
                for partial in current:
                    self.assertEqual(set(partial), expected_domain)
                    image = set(partial.values())
                    self.assertEqual(len(image), len(partial))
                    self.assertTrue(image.isdisjoint(seen))
                    seen.update(image)
                self.assertEqual(seen, {w for w in nodes if len(w) >= length})
                current = [{w: letter[v] for w, v in partial.items() if v in letter}
                           for partial in current for letter in letters]

    def test_affine_words_and_fixed_points(self):
        for m in range(2, 12):
            modulus = (1 << m) - 1
            n = m - 1
            decoded = set()
            for word in itertools.product((0, 1), repeat=n):
                position = 0
                for digit in reversed(word):
                    position = (2 * position + digit) % modulus
                self.assertEqual(position, sum(digit << i for i, digit in enumerate(word)))
                decoded.add(position)
            self.assertEqual(len(decoded), 2**n)
            # Compare the fixed points of affine permutations to the congruence formula.
            for exponent in (-2, -1, 0, 1, 2):
                slope = pow(2, exponent, modulus)
                for translation in range(4):
                    count = sum((slope * a + translation) % modulus == a for a in range(modulus))
                    divisor = math.gcd(slope - 1, modulus)
                    self.assertEqual(count, divisor if translation % divisor == 0 else 0)

    def test_antisymmetrized_product_norm(self):
        vectors = [(1, 0), (0, 1), (1, 1), (1, 1j), (2j, -1)]
        saw_strict = False
        saw_equality = False
        for x, y in itertools.product(vectors, repeat=2):
            diagonal = sum(abs(a) ** 2 for a in x) * sum(abs(b) ** 2 for b in y)
            inner = sum(a.conjugate() * b for a, b in zip(x, y))
            # Twice the squared norm of the projection onto the alternating line.
            wedge = x[0] * y[1] - x[1] * y[0]
            magnitude = (wedge * wedge.conjugate()).real
            gram = diagonal - (inner * inner.conjugate()).real
            self.assertEqual(magnitude, gram)
            self.assertLessEqual(magnitude, diagonal)
            saw_strict |= magnitude < diagonal
            saw_equality |= magnitude == diagonal
        self.assertTrue(saw_strict and saw_equality)


if __name__ == "__main__":
    unittest.main()
