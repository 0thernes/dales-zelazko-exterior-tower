"""Domain, sign and orientation controls for the finite-stage calculations."""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_moonlab_singlet as moon
import check_spin_spectrum as spin
from check_affine_endpoint import fourier
from check_five_dimensional import PRIME, rank
from check_lamplighter import product_coefficients


class StageDomains(unittest.TestCase):
    def test_modular_rank_accepts_noncanonical_representatives(self):
        def row(x, y):
            return (x, y) + (0,) * 23

        self.assertEqual(rank([row(PRIME, -PRIME)]), 0)
        self.assertEqual(rank([row(PRIME, 1), row(2 * PRIME, 2), row(-1, PRIME)]), 2)

    def test_fourier_degree_boundary(self):
        z = (3, 4, 5)
        self.assertEqual(fourier(0, z), ([(1, 0)], 1, z))
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            fourier(-1, z)
        with self.assertRaises(TypeError):
            fourier(1.5, z)

    def test_lamp_cycle_and_letters(self):
        self.assertEqual(product_coefficients((), 1), {(0, 0): 1})
        for m in (0, -1):
            with self.subTest(m=m), self.assertRaisesRegex(ValueError, "positive"):
                product_coefficients((), m)
        for bad in (-1, 2):
            # Even when the first two letters cancel at m=1, check the entire word.
            with self.subTest(letter=bad), self.assertRaisesRegex(ValueError, "binary"):
                product_coefficients(iter([0, 1, bad]), 1)
        for letters, cycle in (([0.0], 1), ([], 1.5)):
            with self.subTest(letters=letters, cycle=cycle), self.assertRaises(TypeError):
                product_coefficients(letters, cycle)

    def test_native_bit_order_has_an_asymmetric_control(self):
        def reflected(library, numpy, length, pairs, free, label):
            self.assertEqual((length, pairs, label), (3, [], 1))
            return [int(word == 1 << (2 - free[0])) for word in range(8)]

        error = self.assertRaisesRegex(ValueError, "qubit 0 must prepare basis index 1")
        with patch.object(moon, "native_column", side_effect=reflected), error:
            moon.check_qubit_order(None, None, 1e-12)

    def test_quarter_turn_detects_reversed_word_or_label_density(self):
        basis, length = spin.exterior_level([{0: 1}, {1: 1}], 1, 2, 3)
        values = spin.centered_cylinder_rows(spin.support(basis), length)
        spectra = spin.cylinder_spectra(basis, length, length, values)
        spin.check_quarter_turn_densities(basis, length, values, spectra)
        for index in range(len(spectra)):
            perturbed = spectra.copy()
            real, imag = spectra[index]
            perturbed[index] = real, {lag: -value for lag, value in imag.items()}
            with self.subTest(index=index), self.assertRaisesRegex(ValueError, "wrong Fourier orientation"):
                spin.check_quarter_turn_densities(basis, length, values, perturbed)


if __name__ == "__main__":
    unittest.main()
