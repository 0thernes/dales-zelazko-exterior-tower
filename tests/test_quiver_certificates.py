"""Regressions for exact quiver outputs, witness validation and module entry points."""

import json
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import check_local_grading as grading
from tools import check_quiver_growth as growth


class QuiverCertificates(unittest.TestCase):
    def test_vertex_indices_are_valid_before_indexing(self):
        for u, v, j in [(-1, -1, 0), (1, 1, 0), (0, 0, 0.5), (0, 0, False)]:
            cert = {"free_loops": [[(u, v, j)], [(u, v, 1)]]}
            inject = patch.object(growth, "graph_certificate", return_value=cert)
            with self.subTest(edge=(u, v, j)), inject, self.assertRaisesRegex(AssertionError, "invalid loop"):
                growth.check([[2]])

    def test_certificate_requires_positive_integral_weight_on_every_arrow(self):
        a, b = (0, 1, 0), (0, 1, 1)
        for invalid in ({a: -1, b: -2}, {a: 0, b: 2}, {a: 1, b: 1.5},
                        {a: True, b: 2}, {a: 1}, {a: 1, b: 2, (1, 1, 0): 4}):
            inject = patch.object(grading, "separating_weights", return_value=invalid)
            with self.subTest(weights=invalid), inject, self.assertRaisesRegex(ArithmeticError, "positive integer weight"):
                grading.check([[0, 2], [0, 0]])

    @unittest.skipUnless(hasattr(sys, "get_int_max_str_digits"), "interpreter has no integer digit guard")
    def test_large_computed_counts_and_polynomial_strings_survive_input_guard(self):
        # Both entries fit the 640-digit guard. Their products and high powers do not.
        a = 10**400
        command = [sys.executable, "-B", "-X", "int_max_str_digits=640", "-m",
                   "tools.check_quiver_growth", "--matrix"]
        result = subprocess.check_output(command + [json.dumps([[a, 0], [0, a+1]])], cwd=ROOT)
        record = json.loads(result, parse_int=str)
        self.assertEqual(record["denominator_ascending"][-1], str(Decimal(a*(a+1))))
        self.assertEqual(record["path_counts"][-1], str(Decimal(a**7 + (a+1)**7)))
        too_wide = subprocess.run(command + ["[[1" + "0"*650 + "]]"], cwd=ROOT, capture_output=True, check=False)
        self.assertEqual(too_wide.returncode, 2)

    def test_module_entry_points_run_from_an_unmodified_search_path(self):
        args = [sys.executable, "-E", "-B", "-m"]
        packets = subprocess.check_output(args + ["tools.check_free_packets"], cwd=ROOT)
        self.assertIn(b"1296", packets)
        graph = subprocess.check_output(args + ["tools.check_local_grading", "--matrix", "[[2]]"], cwd=ROOT)
        self.assertEqual(json.loads(graph)["shortest_length_collision"], 1)
        code = "from tools import check_spin_spectrum, check_moonlab_singlet, singlet_check"
        subprocess.run([sys.executable, "-E", "-B", "-c", code], cwd=ROOT, check=True)


if __name__ == "__main__":
    unittest.main()
