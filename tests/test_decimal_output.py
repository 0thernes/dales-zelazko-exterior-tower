"""End-to-end checks for exact outputs wider than Python's decimal guard."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from decimal_output import computed_integer_output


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

    def test_restores_limit_after_error(self):
        if not hasattr(sys, "get_int_max_str_digits"):
            self.skipTest("interpreter has no decimal conversion guard")
        previous = sys.get_int_max_str_digits()
        try:
            sys.set_int_max_str_digits(640)
            with self.assertRaises(ArithmeticError), computed_integer_output([10**900]):
                self.assertEqual(len(str(10**900)), 901)
                raise ArithmeticError("simulated formatting failure")
            self.assertEqual(sys.get_int_max_str_digits(), 640)
        finally:
            sys.set_int_max_str_digits(previous)
