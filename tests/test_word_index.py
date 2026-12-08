"""Check periodic support by explicit packet-label matching at every alignment."""

import itertools
import json
import os
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from word_index import maximal_periodic_length, primitive_period, word_index


def distinct_labels(slot_candidates):
    assigned = {}

    def augment(slot, visited):
        for label in slot_candidates[slot]:
            if label in visited:
                continue
            visited.add(label)
            if label not in assigned or augment(assigned[label], visited):
                assigned[label] = slot
                return True
        return False

    return all(augment(slot, set()) for slot in slot_candidates)


def has_window(word, d, width, order):
    """An exterior coordinate survives iff its touched slots admit distinct labels."""
    labels = list(itertools.product(range(d), repeat=width))
    for offset in range(order * width):
        constraints = {}
        for i, letter in enumerate(word, start=offset):
            block, inside = divmod(i, order * width)
            slot, digit = divmod(inside, width)
            slots = constraints.setdefault(block, {})
            slots.setdefault(slot, []).append((digit, letter))
        for slots in constraints.values():
            candidates = {
                slot: [label for label in labels if all(label[j] == c for j, c in fixed)]
                for slot, fixed in slots.items()
            }
            if not distinct_labels(candidates):
                break
        else:
            return True
    return False


class WordIndexChecks(unittest.TestCase):
    def test_documented_binary_word_examples(self):
        command = [sys.executable, "-B", str(ROOT / "src" / "word_index.py")]
        for word, period, index in (("0", 1, 4095), ("01", 2, 2048)):
            with self.subTest(word=word):
                run = subprocess.run([*command, word, "--multiplier", "128"],
                                     capture_output=True, text=True, check=True)
                result = json.loads(run.stdout)
                self.assertEqual(result["primitive_period"], period)
                self.assertEqual(result["maximum_periodic_length"], 4094)
                self.assertEqual(result["nilpotence_index"], index)
        invalid = subprocess.run([*command, "02", "--multiplier", "128"], check=False,
                                 capture_output=True, text=True)
        self.assertEqual(invalid.returncode, 2)
        self.assertIn("only binary words occur in the manuscript's tower", invalid.stderr)

    def test_large_index_cli_keeps_input_limit_and_exact_result(self):
        # The multiplier fits within the configured input conversion bound;
        # the computed index requires more decimal digits.
        arg = "9" * 640
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "src" / "word_index.py"), "0", "--multiplier", arg],
            env={**os.environ, "PYTHONINTMAXSTRDIGITS": "640"},
            cwd=ROOT.parent, capture_output=True, text=True, check=True,
        )
        decoded = json.loads(result.stdout, parse_int=lambda text: int(Decimal(text)))
        self.assertEqual(decoded["nilpotence_index"], 32 * int(Decimal(arg)) - 1)

    def test_bounded_label_matcher(self):
        for d, width, order in [(2, 1, 2), (2, 2, 3), (2, 3, 4), (2, 4, 5),
                                (3, 2, 3), (3, 3, 4)]:
            for p in range(1, width + 1):
                for base in itertools.product(range(d), repeat=p):
                    if any(base[n:] + base[:n] == base for n in range(1, p)):
                        continue
                    length = maximal_periodic_length(p, width)
                    for extra in (0, 1):
                        sample = [base[i % p] for i in range(length + extra)]
                        with self.subTest(d=d, width=width, base=base, length=len(sample)):
                            self.assertEqual(has_window(sample, d, width, order), extra == 0)

    def test_tower_indices(self):
        for word, index in [("0", 4095), ("1", 4095), ("01", 2048), ("001", 2731),
                            ("0101", 1024), ("0"*4095, 1)]:
            self.assertEqual(word_index(word, 128)["nilpotence_index"], index)
        self.assertEqual(primitive_period("00010"), 5)
        for word, mult in [("", 128), ("020", 128), ("0", 127), ("0"*1024+"1", 128)]:
            with self.assertRaises(ValueError):
                word_index(word, mult)


if __name__ == "__main__":
    unittest.main()
