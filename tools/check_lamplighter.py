"""Exact finite lamplighter convolution, Fourier rows and exterior-window controls."""

import itertools
import json
from collections import defaultdict
from math import gcd
from operator import index


def product_coefficients(word, m):
    """Numerators over 2**len(word) for a binary word on a positive-length lamp cycle."""
    m = index(m)
    if m <= 0:
        raise ValueError("lamp cycle length must be positive")
    coefficients = {(0, 0): 1}
    for letter in word:
        letter = index(letter)
        if letter not in (0, 1):
            raise ValueError("a lamp word must have binary letters")
        next_coefficients = defaultdict(int)
        for (mask, position), value in coefficients.items():
            step = (position + 1) % m
            next_coefficients[mask, step] += value
            next_coefficients[mask ^ (1 << position), step] += (-1) ** letter * value
        coefficients = {g: v for g, v in next_coefficients.items() if v}
    return coefficients


def check_fourier():
    products = rows = wrapped = zero = 0
    for m in range(1, 6):
        characters = list(itertools.product(range(2), repeat=m))
        for n in range(m + 3):
            for word in itertools.product(range(2), repeat=n):
                coefficients = product_coefficients(word, m)
                products += 1
                wrapped += n > m
                zero += not coefficients
                # Distinct shifts can induce the same row on periodic characters.
                # Check the shift in the group basis separately.
                if any(shift != n % m for _, shift in coefficients):
                    raise ValueError(("group shift", m, word))
                for char in characters:
                    mask = sum(bit << i for i, bit in enumerate(char))
                    row = defaultdict(int)
                    for (lamps, shift), num in coefficients.items():
                        phase = (-1) ** bin(mask & lamps).count("1")
                        row[char[shift:] + char[:shift]] += phase * num
                    actual = {column: v for column, v in row.items() if v}
                    # Follow the character one cyclic step per letter. The
                    # cylinder kills the row at the first inconsistent sign.
                    column = char
                    for letter in word:
                        if column[0] != letter:
                            expected = {}
                            break
                        column = column[1:] + column[:1]
                    else:
                        expected = {column: 2**n}
                    if actual != expected:
                        raise ValueError(
                            ("Fourier row", m, word, char, actual, expected)
                        )
                    rows += 1
    return {
        "word_products": products,
        "character_rows": rows,
        "words_longer_than_cycle": wrapped,
        "zero_products": zero,
    }


def block_slices(width, order):
    """Enumerate actual word supports of all normalized wedge basis vectors."""
    length = width * order
    slices = defaultdict(set)
    packets = list(itertools.product(range(2), repeat=width))
    for slots in itertools.permutations(packets, order):
        word = sum(slots, ())
        for left in range(length):
            for right in range(left + 1, length + 1):
                slices[left, right].add(word[left:right])
    return slices


def has_aligned_window(word, length, slices):
    for offset in range(length):
        pos = offset
        i = 0
        while i < len(word):
            take = min(length - pos, len(word) - i)
            if word[i : i + take] not in slices[pos, pos + take]:
                break
            i += take
            pos = 0
        else:
            return True
    return False


def check_periodic_indices():
    results = []
    for width, order in [(1, 2), (2, 3), (3, 4)]:
        length = width * order
        slices = block_slices(width, order)
        for m in range(1, width + 1):
            # If n >= 2L, every window contains a complete length-L block.
            # The period has at most m distinct packet labels, fewer than order.
            first_zero = None
            for n in range(1, 2 * length + 1):
                count = 0
                for cycle in itertools.product(range(2), repeat=m):
                    word = (cycle * ((n + m - 1) // m))[:n]
                    count += has_aligned_window(word, length, slices)
                if count == 0:
                    first_zero = n
                    break
            predicted = 2 * width * (1 + m // gcd(m, width)) - 1
            if first_zero != predicted:
                raise ValueError(
                    ("first zero length", width, order, m, first_zero, predicted)
                )
            results.append([width, order, m, first_zero])
    return results


def main():
    print(
        json.dumps(
            {
                "scope": "finite cyclic lamps and single-stage exterior windows",
                "fourier": check_fourier(),
                "width_order_lamps_first_zero": check_periodic_indices(),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
