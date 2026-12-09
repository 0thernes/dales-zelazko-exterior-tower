"""End-to-end controls for the coefficient and stage certificates."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

from examples.evaluate_polynomial import evaluate

ROOT = Path(__file__).resolve().parents[1]


class PolynomialEvaluations(unittest.TestCase):
    def test_cancellation_and_constants(self):
        terms = [{"word": ["Y"], "real": "2/3"}, {"word": ["Y"], "real": "-2/3"}]
        self.assertTrue(evaluate(terms)["zero_polynomial"])
        result = evaluate(terms + [{"word": [], "imag": "-3/2"}])
        self.assertEqual(result["substitution"]["bits"], {})
        self.assertEqual(result["homogeneous_norms"][0]["squared_unweighted_norm"], "9/4")

    def test_large_exact_output(self):
        value = "1" + "0" * 5000
        certificate = evaluate([{"word": ["X"], "real": value}])
        self.assertEqual(certificate["homogeneous_norms"][0]["squared_unweighted_norm"], "1" + "0" * 10000)

    def test_length_and_alphabet_boundaries(self):
        for degree, expected_stage in ((1024, 0), (1025, 1)):
            cert = evaluate([{"word": ["A"] * degree, "real": 1}])
            self.assertEqual(cert["substitution"]["stage"], expected_stage)
        cert = evaluate([{"word": [s], "real": 1} for s in "ABC"])
        labels = cert["substitution"]["additional_packet_index"]
        self.assertEqual(len(set(labels.values())), 3)
        end = int(cert["substitution"]["common_packet_indices_inclusive"][1])
        self.assertEqual(sorted(map(int, labels.values())), list(range(end + 1, end + 4)))
        self.assertEqual(cert["homogeneous_norms"][0]["raw_degree"], str(1 << 522))

    def test_complex_commutator_cli(self):
        terms = [{"word": list(w), "real": r} for w, r in
                 (("XYXY", 1), ("XYYX", -1), ("YXXY", -1), ("YXYX", 1))]
        terms.append({"word": list("XYXY"), "imag": 1})
        cmd = [sys.executable, "-B", str(ROOT / "examples/evaluate_polynomial.py"), "-"]
        result = subprocess.run(cmd, input=json.dumps(terms), capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)["homogeneous_norms"],
                         [{"word_degree": 4, "raw_degree": "4", "squared_unweighted_norm": "5"}])
        invalid = subprocess.run(cmd, input='[{"word":["A"],"real":"1/0"}]', capture_output=True, text=True, check=False)
        self.assertEqual(invalid.returncode, 2)
