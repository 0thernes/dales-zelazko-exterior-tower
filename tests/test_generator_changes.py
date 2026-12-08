"""Exact finite controls for the generator-change paper. Run with unittest."""

import itertools
import math
import unittest
from collections import Counter
from fractions import Fraction


def packets(weights, width):
    return [sum(group) for group in itertools.product(weights, repeat=width)]


def exterior_histogram(values, slots):
    """Degree in t records how many distinct labels were used, even at equal weight."""
    counts = [Counter({0: 1})] + [Counter() for _ in range(slots)]
    for weight in values:
        for degree in range(slots, 0, -1):
            for subtotal, multiplicity in counts[degree - 1].items():
                counts[degree][subtotal + weight] += multiplicity
    return counts[slots]


def wedge_basis():
    """Unnormalized exterior basis of wedge^2((C^2)^{tensor 2})."""
    return [{4 * a + b: 1, 4 * b + a: -1} for a, b in itertools.combinations(range(4), 2)]


def tensor_action(vector, matrix):
    image = {}
    for output in range(16):
        coefficient = 0
        for source, value in vector.items():
            entry = math.prod(matrix[output >> i & 1][source >> i & 1] for i in range(4))
            coefficient += value * entry
        if coefficient:
            image[output] = coefficient
    return image


def projection(vector, basis):
    result = {}
    for row in basis:
        pair = sum(value * vector.get(index, 0) for index, value in row.items())
        if pair:
            for index, sign in row.items():
                result[index] = sign * Fraction(pair, 2)
    return result


class GeneratorChanges(unittest.TestCase):
    def test_distinct_packet_populations(self):
        # Include repeated weights on different labels and asymmetric label multiplicities.
        for weights, width in [([0, 1], 2), ([0, 1], 3), ([0, 1, 1, 2], 2)]:
            values = packets(weights, width)
            n = len(values)
            population_mean = Fraction(sum(values), n)
            variance = sum((x - population_mean) ** 2 for x in values) / n
            for slots in range(1, min(5, n) + 1):
                with self.subTest(weights=weights, width=width, slots=slots):
                    counts = exterior_histogram(values, slots)
                    direct = Counter(sum(group) for group in itertools.combinations(values, slots))
                    self.assertEqual(counts, direct)
                    self.assertEqual(sum(counts.values()), math.comb(n, slots))
                    mean = slots * population_mean
                    observed = sum((x - mean) ** 2 * freq for x, freq in counts.items())
                    self.assertEqual(observed / math.comb(n, slots),
                                     variance * slots * Fraction(n - slots, n - 1))
                    for base in (Fraction(1, 3), Fraction(1), Fraction(2)):
                        without = sum(base**x * freq for x, freq in counts.items()) / math.comb(n, slots)
                        with_replacement = (sum(base**x for x in values) / n) ** slots
                        self.assertLessEqual(without, with_replacement)
                        if slots > 1 and base != 1:
                            self.assertLess(without, with_replacement)

    def test_projection_commutes_on_every_coordinate(self):
        basis = wedge_basis()
        matrices = [
            ((0, 0), (0, 0)),
            ((0, 1), (1, 0)),
            ((1, 3), (0, 1)),
            ((2, 4), (1, 2)),
            ((2, -1), (3, 1)),
            ((Fraction(1, 2), 0), (0, Fraction(2))),
        ]
        for matrix in matrices:
            for word in range(16):
                with self.subTest(matrix=matrix, word=word):
                    coordinate = {word: 1}
                    left = tensor_action(projection(coordinate, basis), matrix)
                    right = projection(tensor_action(coordinate, matrix), basis)
                    self.assertEqual(left, right)
                    if matrix[0][0] * matrix[1][1] == matrix[0][1] * matrix[1][0]:
                        self.assertEqual(left, {})

    def test_exact_sector_extremes(self):
        basis = wedge_basis()
        counts = [bin(next(iter(row))).count("1") for row in basis]
        self.assertEqual(sorted(counts), [1, 1, 2, 2, 3, 3])
        for small, large in [(1, 4), (2, 8), (Fraction(1, 3), 3)]:
            factor = [small**(4 - weight) * large**weight for weight in counts]
            self.assertEqual(max(factor), (small * large)**2 * Fraction(large, small))
            self.assertEqual(min(factor), (small * large)**2 * Fraction(small, large))


if __name__ == "__main__":
    unittest.main()
