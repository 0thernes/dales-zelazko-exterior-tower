"""Couple independent exterior packet labels to an ordered sample without replacement."""

import argparse
import json
import random
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import product
from math import perm

if __package__:
    from .check_marginals import exterior_level, support
else:
    from check_marginals import exterior_level, support


def repair_labels(proposed, alphabet_size, randrange):
    """Preserve first occurrences and uniformly fill repeated slots from unused labels."""
    if type(alphabet_size) is not int or not 1 <= len(proposed) <= alphabet_size:
        raise ValueError("require 1 <= number of slots <= alphabet size")
    seen = set()
    repeated = []
    for position, label in enumerate(proposed):
        if type(label) is not int or not 0 <= label < alphabet_size:
            raise ValueError("packet label outside the alphabet")
        if label in seen:
            repeated.append(position)
        seen.add(label)
    if not repeated:
        return tuple(proposed)
    # The r-th missing label is r plus the number of these offsets <= r.
    offsets = [label - index for index, label in enumerate(sorted(seen))]
    remaining = alphabet_size - len(seen)
    swaps = {}
    repaired = list(proposed)
    for position in repeated:
        pick = randrange(remaining)
        if type(pick) is not int or not 0 <= pick < remaining:
            raise ValueError("random rank outside the remaining labels")
        rank = swaps.get(pick, pick)
        last = remaining - 1
        swaps[pick] = swaps.get(last, last)
        remaining = last
        repaired[position] = rank + bisect_right(offsets, rank)
    return tuple(repaired)


def expected_cost(alphabet_size, slots):
    if not 1 <= slots <= alphabet_size:
        raise ValueError("require 1 <= slots <= alphabet size")
    missing = Fraction(alphabet_size - 1, alphabet_size) ** slots
    return 1 - Fraction(alphabet_size, slots) * (1 - missing)


def all_repairs(proposed, alphabet_size):
    """Enumerate all uniform rank tapes for the actual sampler, with no random trials."""
    repeated = len(proposed) - len(set(proposed))
    remaining = alphabet_size - len(set(proposed))
    for tape in product(*(range(remaining - j) for j in range(repeated))):
        choices = iter(tape)

        def draw(bound, choices=choices):
            value = next(choices)
            if not 0 <= value < bound:
                raise AssertionError("sampler and tape disagree on the draw range")
            return value

        output = repair_labels(proposed, alphabet_size, draw)
        if next(choices, None) is not None:
            raise AssertionError("unused random choice")
        yield output


def check_labels(alphabet_size, slots):
    histogram = Counter()
    total_cost = Fraction()
    for proposed in product(range(alphabet_size), repeat=slots):
        used = len(set(proposed))
        changes = slots - used
        weight = Fraction(1, alphabet_size ** slots * perm(alphabet_size - used, changes))
        for repaired in all_repairs(proposed, alphabet_size):
            if len(set(repaired)) != slots or any(x not in range(alphabet_size) for x in repaired):
                raise AssertionError("output is outside the ordered injections")
            mismatches = sum(a != b for a, b in zip(proposed, repaired))
            if mismatches != changes:
                raise AssertionError("the repair exceeded the pathwise minimum")
            histogram[repaired] += weight
            total_cost += mismatches * weight / slots
    count = perm(alphabet_size, slots)
    if len(histogram) != count or set(histogram.values()) != {Fraction(1, count)}:
        raise AssertionError("nonuniform output law")
    if total_cost != expected_cost(alphabet_size, slots):
        raise AssertionError("incorrect transport cost")
    return total_cost


def check_word_coupling(basis, width, predicted_bit_cost):
    """Push both sides of the k=2 coupling through the signed exterior word supports."""
    packet_width = 2 * width
    packets = [
        tuple((a << width) | b for a, b in product(left, right))
        for left, right in product(basis, repeat=2)
    ]
    alphabet_size = len(packets)
    realizations = len(packets[0])
    if any(len(words) != realizations for words in packets):
        raise AssertionError("packet supports have unequal sizes")
    output_counts = Counter()
    different_bits = 0
    bit_counts = tuple(bin(value).count("1") for value in range(1 << packet_width))
    for left, right in product(range(alphabet_size), repeat=2):
        for new_left, new_right in all_repairs((left, right), alphabet_size):
            if new_left != left:
                raise AssertionError("the first occurrence moved")
            # A collision adds K-1 choices of label and s fresh word choices.
            weight = 1 if right != new_right else (alphabet_size - 1) * realizations
            for a, b in product(packets[left], packets[right]):
                replacements = packets[new_right] if right != new_right else (b,)
                for c in replacements:
                    output_counts[(a << packet_width) | c] += weight
                    different_bits += weight * bit_counts[b ^ c]
    upper, upper_width = exterior_level(basis, width, 2, 2)
    if output_counts.keys() != set(support(upper)) or len(set(output_counts.values())) != 1:
        raise AssertionError("repaired word distribution disagrees with signed exterior expansion")
    cost = Fraction(different_bits, sum(output_counts.values()) * upper_width)
    if cost != predicted_bit_cost:
        raise AssertionError(f"bit mismatch {cost} differs from {predicted_bit_cost}")
    return upper, upper_width, len(output_counts)


def sample_tower_window(window_length, rng):
    """Sample the first three coupled word processes of the r=k=2 exterior tower."""
    if window_length < 1:
        raise ValueError("window length must be positive")
    top_width = 16
    phase = rng.randrange(top_width)
    top_blocks = (phase + window_length + top_width - 1) // top_width
    basis = [{0: 1}, {1: 1}]
    lower_width = 1
    words = [rng.randrange(2) for _ in range(top_blocks * top_width)]
    levels = []

    def record_window():
        bits = "".join(format(word, f"0{lower_width}b") for word in words)
        levels.append(bits[phase:phase + window_length])

    record_window()
    for stage in (1, 2):
        label_of = {word: label for label, vector in enumerate(basis) for word in vector}
        choices = [tuple(vector) for vector in basis]
        alphabet = len(basis)
        upper_words = []
        for start in range(0, len(words), 4):
            a, b, c, d = words[start:start + 4]
            old_labels = (label_of[a] * alphabet + label_of[b],
                          label_of[c] * alphabet + label_of[d])
            _, new_label = repair_labels(old_labels, alphabet ** 2, rng.randrange)
            if new_label != old_labels[1]:
                left, right = divmod(new_label, alphabet)
                c, d = rng.choice(choices[left]), rng.choice(choices[right])
            upper_words.append((((a << lower_width | b) << lower_width | c) << lower_width) | d)
        if stage == 1:
            basis, _ = exterior_level(basis, lower_width, 2, 2)
        lower_width *= 4
        words = upper_words
        record_window()
    return {"top_phase": phase, "coupled_bit_windows": levels}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--window", type=int, metavar="LENGTH", help="sample a coupled binary window through two scaled stages")
    mode.add_argument("--sample", type=int, nargs=2, metavar=("ALPHABET", "SLOTS"))
    parser.add_argument("--seed", type=int, help="repeat a pseudorandom sample")
    args = parser.parse_args()
    if args.window is not None:
        if args.window < 1:
            parser.error("window length must be positive")
        print(json.dumps(sample_tower_window(args.window, random.Random(args.seed))))
        return
    if args.sample:
        alphabet, slots = args.sample
        if not 1 <= slots <= alphabet:
            parser.error("require 1 <= SLOTS <= ALPHABET")
        rng = random.Random(args.seed)
        proposed = tuple(rng.randrange(alphabet) for _ in range(slots))
        repaired = repair_labels(proposed, alphabet, rng.randrange)
        print(json.dumps({"proposed": proposed, "repaired": repaired, "changed_slots":
                          [i for i in range(slots) if proposed[i] != repaired[i]]}))
        return
    if args.seed is not None:
        parser.error("--seed requires --sample or --window")
    for alphabet, slots in ((1, 1), (3, 2), (4, 3), (4, 4), (5, 4)):
        print(f"K={alphabet}, k={slots}: minimum mean fraction edited = {check_labels(alphabet, slots)}")
    basis = [{0: 1}, {1: 1}]
    width = 1
    for cost in (Fraction(1, 12), Fraction(53, 7560)):
        basis, width, count = check_word_coupling(basis, width, cost)
        print(f"{count} equiprobable exterior words of length {width}; mean bit mismatch = {cost}")


if __name__ == "__main__":
    main()
