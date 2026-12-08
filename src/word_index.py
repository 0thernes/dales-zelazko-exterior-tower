"""Exact nilpotence index of a short-period binary word in the exterior tower."""

import argparse
from math import gcd

if __package__:
    from .exact_json import format_record
else:
    from exact_json import format_record


def primitive_period(word):
    """First nontrivial rotation that fixes a nonempty finite word."""
    if not word:
        raise ValueError("a word must contain at least one letter")
    return (word + word).find(word, 1)


def maximal_periodic_length(period, width):
    if not 1 <= period <= width:
        raise ValueError("this formula requires the primitive period to be at most the packet width")
    packet_period = period // gcd(period, width)
    return 2 * (packet_period + 1) * width - 2


def word_index(word, multiplier):
    if multiplier < 128:
        raise ValueError("the manuscript requires m_1 >= 128")
    if any(letter not in "01" for letter in word):
        raise ValueError("only binary words occur in the manuscript's tower")
    period = primitive_period(word)
    width = 8 * multiplier
    longest = maximal_periodic_length(period, width)
    return {
        "word": word,
        "first_multiplier": multiplier,
        "first_packet_width": width,
        "primitive_period": period,
        "maximum_periodic_length": longest,
        "nilpotence_index": longest // len(word) + 1,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("word", help="a nonempty binary word")
    parser.add_argument("--multiplier", type=int, default=128)
    args = parser.parse_args()
    try:
        result = word_index(args.word, args.multiplier)
    except ValueError as error:
        parser.error(str(error))
    print(format_record(result))


if __name__ == "__main__":
    main()
