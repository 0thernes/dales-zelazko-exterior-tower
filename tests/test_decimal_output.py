"""End-to-end checks for exact outputs wider than Python's decimal guard."""

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from exact_json import format_record


class DecimalOutput(unittest.TestCase):
    def test_large_cli_results(self):
        for cmd in (["tower_radius.py", "--bits", "15000"],
                    ["dimer_window.py", "--alphabet", "3", "--length", "10000"]):
            with self.subTest(calculator=cmd[0]):
                run = subprocess.run([sys.executable, "-B", str(ROOT / "src" / cmd[0]), *cmd[1:]],
                                     capture_output=True, text=True, check=True)
                value = json.loads(run.stdout, parse_int=str)
                numbers = (value["interval_numerators"] if cmd[0] == "tower_radius.py"
                           else list(value.values()))
                self.assertGreater(max(map(len, numbers)), 4300)

    def test_formatter_preserves_interpreter_limit(self):
        if not hasattr(sys, "get_int_max_str_digits"):
            self.skipTest("interpreter has no decimal conversion guard")
        previous = sys.get_int_max_str_digits()
        try:
            sys.set_int_max_str_digits(640)
            result = json.loads(format_record({"exact": 10**900}), parse_int=str)
            self.assertEqual(result["exact"], "1" + "0" * 900)
            self.assertEqual(sys.get_int_max_str_digits(), 640)
            with self.assertRaises(TypeError):
                format_record({"invalid": object()})
            self.assertEqual(sys.get_int_max_str_digits(), 640)
        finally:
            sys.set_int_max_str_digits(previous)

    def test_index_expands_past_input_precision(self):
        digits = "9" * 4300
        run = subprocess.run([sys.executable, "-B", str(ROOT / "src/word_index.py"),
                              "0", "--multiplier", digits], check=True, text=True,
                              capture_output=True, env={**os.environ, "PYTHONINTMAXSTRDIGITS": "4300"})
        value = json.loads(run.stdout, parse_int=str)
        self.assertEqual(value["first_multiplier"], digits)
        # The exact answer for a single letter is 32 * (10^4300 - 1) - 1.
        self.assertEqual(value["nilpotence_index"], "31" + "9" * 4298 + "67")
