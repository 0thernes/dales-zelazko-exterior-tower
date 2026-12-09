"""Compare exact singlet projection formulas with the Gram calculation and saved maxima."""

import json
from fractions import Fraction
from operator import index
from pathlib import Path

if __package__:
    from .verify import window_cycle
else:
    from verify import window_cycle

ROOT = Path(__file__).resolve().parents[1]


def projection(length, word):
    length = index(length)
    word = index(word)
    if length < 1 or word < 0 or word.bit_length() > length:
        raise ValueError("Expected a positive length and a binary word fitting that length.")
    if length <= 2:
        return Fraction(1)
    bits = format(word, f"0{length}b")
    first, second = (
        all(bits[i] != bits[i + 1] for i in range(offset, length - 1, 2))
        for offset in (0, 1)
    )
    k = length // 2
    if length % 2:
        h = Fraction(1, 2**k)
        if first and second:
            return 2 * h / (1 + h)
        return h / (1 - h**2) if first or second else Fraction(0)

    h = Fraction(1, 2 ** (k - 1))
    if first and second:
        return h + h / 2 * (1 - h) / (1 + h)
    if first:
        return (h / 2) / (1 - h**2)
    if second:
        if bits[0] != bits[-1]:
            return h + (h / 2) * h**2 / (1 - h**2)
        return h
    return Fraction(0)


def maximum(length):
    length = index(length)
    if length < 1:
        raise ValueError("Expected a positive length.")
    k = length // 2
    if length % 2:
        return Fraction(2, 2**k + 1)
    power = 2 ** (k - 1)
    return Fraction(3 * power + 1, 2**k * (power + 1))


def main():
    diagonal, census = window_cycle()
    archive = json.loads((ROOT / "evidence" / "finite-models.json").read_bytes())
    if census != archive["window_census_n_rank_max_diagonal"]:
        raise ValueError("Computed Gram census differs from the archive.")
    lengths = [n for n, _, _ in census]
    if lengths != list(range(1, 13)):
        raise ValueError("The census must cover the specified lengths 1 through 12.")
    count = 0
    for n, _, archived_max in census:
        if maximum(n) != Fraction(archived_max):
            raise ValueError(f"Incorrect archived maximum for length {n}.")
        for word in range(2**n):
            value = projection(n, word)
            if value != diagonal[n, word]:
                raise ValueError(f"Incorrect projection for length {n}, word {word}.")
            count += 1
    print(f"Closed forms agree on {count} word coordinates and {len(census)} maxima.")


if __name__ == "__main__":
    main()
