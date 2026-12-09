"""Boundary and end-to-end controls for the constructive block coupling."""

import random
import unittest
from itertools import combinations

from tools.check_block_repair import repair_labels, sample_tower_window
from tools.check_marginals import exterior_level, support


class BlockRepair(unittest.TestCase):
    def test_sparse_labels_beyond_machine_word_size(self):
        alphabet = 10**100
        proposed = (0, alphabet - 1, 0, 2, 2, 0)
        repaired = repair_labels(proposed, alphabet, lambda size: size - 1)
        self.assertEqual(len(set(repaired)), len(proposed))
        self.assertTrue(all(0 <= value < alphabet for value in repaired))
        self.assertEqual(repaired[:2], proposed[:2])
        self.assertEqual(repaired[3], 2)
        self.assertEqual(sum(a != b for a, b in zip(proposed, repaired)), 3)

    def test_boundaries(self):
        for proposed, alphabet in [((), 1), ((0, 1), 1), ((-1,), 2), ((2,), 2),
                                   ((0.5, 0.5), 3), ((False,), 2), ((0,), 2.5)]:
            with self.subTest(proposed=proposed, alphabet=alphabet), self.assertRaises(ValueError):
                repair_labels(proposed, alphabet, self.fail)
        for rank in (-1, 2, 0.5, False):
            with self.subTest(rank=rank), self.assertRaises(ValueError):
                repair_labels((0, 0), 3, lambda size, rank=rank: rank)
        self.assertEqual(repair_labels((2, 1, 0), 3, self.fail), (2, 1, 0))
        with self.assertRaises(ValueError):
            sample_tower_window(0, random.Random(0))

    def test_sampled_windows_obey_exterior_support_at_the_recorded_phase(self):
        # First-stage labels are unordered pairs of distinct two-bit packets.
        word_to_label = {}
        for label in combinations(range(4), 2):
            a, b = label
            word_to_label[(a << 2) | b] = label
            word_to_label[(b << 2) | a] = label
        lower, width = exterior_level([{0: 1}, {1: 1}], 1, 2, 2)
        upper, _ = exterior_level(lower, width, 2, 2)
        valid = set(support(upper))
        window_length = 80
        disagreements = [False, False]
        phases = set()
        for seed in range(64):
            result = sample_tower_window(window_length, random.Random(seed))
            phase = result["top_phase"]
            phases.add(phase)
            original, first, second = result["coupled_bit_windows"]
            self.assertEqual([len(x) for x in (original, first, second)], [window_length] * 3)
            for offset in range((-phase) % 4, window_length - 3, 4):
                self.assertIn(int(first[offset:offset + 4], 2), word_to_label)
            for offset in range((-phase) % 16, window_length - 15, 16):
                self.assertIn(int(second[offset:offset + 16], 2), valid)
            disagreements[0] |= original != first
            disagreements[1] |= first != second
        self.assertEqual(phases, set(range(16)))
        self.assertEqual(disagreements, [True, True])
