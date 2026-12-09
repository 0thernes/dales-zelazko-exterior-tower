"""Regression checks for signed Haar modes, shared digit limits, and CLI encoding."""

import json
import os
import subprocess
import sys
import textwrap
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

from check_affine_endpoint import haar_square
from check_jensen_limit import decimal_endpoint

import decimal_output


class AuditRegressions(unittest.TestCase):
    def test_quiver_model_rejects_invalid_vertices_and_truncations(self):
        from tools.check_quiver_realization import Shape, model

        for parents, heads, isolated, extra, degree in [
            ((), (-1, -1), 0, (), 2), ((), (1, 1), 1, (), 2),
            ((), (0,), 0, (), 2), ((), (0, 0, 0), 0, (), 2),
            ((1,), (0, 0), 0, (), 2), ((False,), (0, 0), 0, (), 2),
            ((), (0, 0), -1, (), 2), ((), (0, 0), 0, ((0, 0.5),), 2),
            ((), (0, 0), 0, (), 0), ((), (0, 0), 0, (), True),
        ]:
            shape = Shape("invalid shape", parents, heads, isolated, extra)
            with self.subTest(shape=shape, degree=degree), self.assertRaises(ValueError):
                model(shape, degree)

    def test_grading_package_entry_point(self):
        from tools.check_local_grading import check

        result = check([[10**900]])
        self.assertEqual(result["shortest_length_collision"], 1)
        self.assertIsNone(result["positive_arrow_weights"])
        for entry_point in (["-m", "tools.check_local_grading"], ["tools/check_local_grading.py"]):
            result = subprocess.run([sys.executable, "-B", *entry_point, "--matrix", "[[2]]"],
                                    cwd=ROOT, capture_output=True, check=True)
            self.assertIn(b'"shortest_length_collision": 1', result.stdout)

    def test_path_basis_accepts_single_pass_arrow_iterables(self):
        from tools.check_quiver_identities import basis_paths

        edges = [(1, 2), (0, 1)]
        paths = basis_paths(3, iter(edges), 2)
        self.assertEqual(len(paths), 6)
        self.assertIn((0, 2, (1, 0)), paths)
        self.assertEqual(paths, basis_paths(3, edges, 2))

    def test_growth_cli_outputs_arbitrary_precision_counts(self):
        # The input is within a 640-digit parsing limit. Its powers exceed it.
        loops = "1" + "0" * 600
        proc = subprocess.run(
            [sys.executable, "-B", "tools/check_quiver_growth.py", "--matrix", "[[" + loops + "]]"],
            cwd=ROOT, capture_output=True, check=True,
            env={**os.environ, "PYTHONINTMAXSTRDIGITS": "640"},
        )
        result = json.loads(proc.stdout, parse_int=str)
        self.assertEqual(result["path_counts"][-1], "1" + "0" * 3000)
        self.assertEqual(result["denominator_ascending"], ["1", "-" + loops])

    def test_signed_rational_outward_rounding(self):
        for q in range(1, 13):
            for p in range(-25, 26):
                value = Fraction(p, q)
                for places in (0, 1, 2):
                    lower = Fraction(decimal_endpoint(value, places, upward=False))
                    upper = Fraction(decimal_endpoint(value, places, upward=True))
                    self.assertLessEqual(lower, value)
                    self.assertLessEqual(value, upper)
                    self.assertLessEqual(upper - lower, Fraction(1, 10**places))
        self.assertEqual(decimal_endpoint(Fraction(-1, 3), 2, upward=False), "-0.34")
        self.assertEqual(decimal_endpoint(Fraction(-1, 3), 2, upward=True), "-0.33")
        with self.assertRaises(ValueError):
            decimal_endpoint(Fraction(1, 2), -1, upward=False)

    def test_haar_square_combines_signed_frequencies_before_squaring(self):
        frequencies = [3, -3, 0]
        # The Fourier inputs have interleaved real (cosine) and imaginary (sine) parts.
        cases = [
            ("cosine sum", {0: 1, 2: 1}, 1),
            ("cosine difference", {0: 1, 2: -1}, 0),
            ("sine sum", {1: 1, 3: 1}, 0),
            ("sine difference", {1: 1, 3: -1}, 1),
            ("constant and zero sine", {4: 2, 5: 1}, Fraction(4, 5)),
        ]
        for label, row, expected in cases:
            with self.subTest(label=label):
                norm_squared = sum(value * value for value in row.values())
                self.assertEqual(haar_square([(row, norm_squared)], frequencies), expected)

    @unittest.skipUnless(hasattr(sys, "get_int_max_str_digits"), "no decimal conversion limit")
    def test_overlapping_integer_scopes_restore_the_original_limit(self):
        previous = sys.get_int_max_str_digits()
        self.addCleanup(sys.set_int_max_str_digits, previous)
        sys.set_int_max_str_digits(640)
        owner = threading.get_ident()
        competing = threading.Event()
        first_exited = threading.Event()
        lock = getattr(decimal_output, "_limit_lock", threading.RLock())

        class ObservedLock:
            def __enter__(self):
                if threading.get_ident() != owner:
                    competing.set()
                return lock.__enter__()

            def __exit__(self, *exc):
                return lock.__exit__(*exc)

        def write_large_integer():
            value = 10**1600
            with decimal_output.computed_integer_output([value]):
                # Also signal entry if the implementation bypasses the lock.
                competing.set()
                if not first_exited.wait(10):
                    raise AssertionError("first digit-limit scope did not finish")
                return str(value)

        guard = patch.object(decimal_output, "_limit_lock", ObservedLock(), create=True)
        with guard, ThreadPoolExecutor(max_workers=1) as pool:
            try:
                with decimal_output.computed_integer_output([10**900]):
                    result = pool.submit(write_large_integer)
                    self.assertTrue(competing.wait(10), "worker never attempted its scope")
            finally:
                first_exited.set()
            self.assertEqual(result.result(timeout=10), "1" + "0" * 1600)
        self.assertEqual(sys.get_int_max_str_digits(), 640)

    def test_nanoda_cli_writes_unicode_as_utf8_on_a_redirected_stream(self):
        script = ROOT / "tools" / "check_nanoda.py"
        probe = textwrap.dedent(
            """
            import codecs
            import runpy
            import sys

            if codecs.lookup(sys.stdout.encoding).name != "cp1252":
                raise RuntimeError("probe did not start on a cp1252 pipe")
            script = sys.argv[1]
            sys.argv = [script, "--help"]
            try:
                runpy.run_path(script, run_name="__main__")
            except SystemExit as exc:
                if exc.code != 0:
                    raise
            else:
                raise RuntimeError("the CLI did not take its help exit")
            sys.stdout.write("\\u2200 x \\u2208 \\u2115")
            """
        )
        result = subprocess.run(
            [sys.executable, "-B", "-c", probe, str(script)],
            capture_output=True,
            check=False,
            env={**os.environ, "PYTHONIOENCODING": "cp1252:strict"},
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", errors="replace"))
        self.assertIn(b"--negative-control", result.stdout)
        self.assertTrue(result.stdout.endswith("∀ x ∈ ℕ".encode()))


if __name__ == "__main__":
    unittest.main()
