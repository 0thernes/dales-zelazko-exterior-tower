"""Boundary signs and alignments of the scaled second-stage matrix witness."""

import sys
import unittest
from itertools import permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_second_stage import WEDGES, check, wedge_views, word_views


def column_evaluation(bits):
    # Act on each basis column with the rightmost letter first.
    result = [0] * 9
    for column in range(3):
        row, coefficient = column, 1
        for bit in reversed(bits):
            if bit == "0":
                coefficient *= row + 1
            else:
                row = (row + 1) % 3
        result[3 * row + column] = coefficient
    return result


class SecondStage(unittest.TestCase):
    def test_raw_signed_bit_contractions(self):
        labels = WEDGES[-1]
        words = [f"{j:04b}" for j in labels]
        expected = [[0] * 9 for _ in range(3)]
        for order in permutations(range(4)):
            # The parity is (-1)^(4 - number of cycles).
            unseen = set(range(4))
            cycles = 0
            while unseen:
                i = min(unseen)
                cycles += 1
                while i in unseen:
                    unseen.remove(i)
                    i = order[i]
            sign = (-1) ** (4 - cycles)
            w = "".join(words[i] for i in order)
            terms = (
                w,
                w[1:] if w[0] == "1" else None,
                w[:-1] if w[-1] == "1" else None,
            )
            for total, bits in zip(expected, terms):
                if bits is not None:
                    for i, value in enumerate(column_evaluation(bits)):
                        total[i] += sign * value
        actual = wedge_views([word_views(w) for w in words])
        self.assertEqual(actual, tuple(tuple(m) for m in expected))

    def test_sharp_scaled_boundary(self):
        ranks, (_, _, boundary) = check()
        self.assertEqual(ranks, (9, 8, 9, 18, 18))
        self.assertEqual(boundary[0], 385)
        length = 4 * 4 * 2 * 6
        for n, missing in ((382, [1]), (383, [])):
            no_complete_block = [
                offset
                for offset in range(length)
                if not any(
                    offset <= start and start + length <= offset + n
                    for start in (0, length, 2 * length)
                )
            ]
            self.assertEqual(no_complete_block, missing)


if __name__ == "__main__":
    unittest.main()
